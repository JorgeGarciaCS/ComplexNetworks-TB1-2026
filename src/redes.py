"""Funciones de red reutilizadas por 04 (métricas), 07 (modelo nulo) y 08 (cortes).

Las distancias más cortas se calculan con ``scipy.sparse.csgraph.dijkstra`` (en C), mucho más
rápido que networkx para todos los pares o muchos orígenes. Los resultados son exactos para
los orígenes dados; con ``fuentes=None`` se usan todos los nodos (cálculo exacto).
"""
import numpy as np
import networkx as nx
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components, dijkstra

ARTERIALES = {"motorway", "motorway_link", "trunk", "trunk_link",
              "primary", "primary_link", "secondary", "secondary_link"}


def es_arterial(highway) -> bool:
    """True si algún tipo de la etiqueta ``highway`` (texto o lista) es arterial (D11)."""
    tipos = highway if isinstance(highway, list) else [highway]
    return any(t in ARTERIALES for t in tipos)


def a_csr(G, peso="length", aristas=None):
    """Matriz dispersa de pesos (mínimo entre aristas paralelas) y lista de nodos.

    ``aristas`` permite pasar un subconjunto de aristas ``(u, v, peso)`` ya calculado (cortes).
    """
    nodos = list(G.nodes)
    idx = {n: i for i, n in enumerate(nodos)}
    if aristas is None:
        aristas = [(u, v, float(d[peso])) for u, v, d in G.edges(data=True)]
    mejor = {}
    for u, v, w in aristas:
        clave = (idx[u], idx[v])
        if clave not in mejor or w < mejor[clave]:
            mejor[clave] = w
    filas, cols = zip(*mejor) if mejor else ((), ())
    m = csr_matrix((list(mejor.values()), (filas, cols)), shape=(len(nodos), len(nodos)))
    return m, nodos


def coordenadas(G, nodos):
    return np.array([[G.nodes[n]["x"], G.nodes[n]["y"]] for n in nodos], dtype=float)


def resumen_red(m, xy, fuentes=None, dirigido=True, bloque=500):
    """Eficiencia global, eficiencia relativa, circuity de rutas y diámetro observados.

    Recorre los orígenes por bloques para no guardar la matriz completa de distancias.
    - eficiencia (Latora y Marchiori): media de 1/d_ij sobre los pares i != j; un par sin
      ruta aporta 0. Con distancias en metros, sus unidades son 1/m;
    - eficiencia ideal: lo mismo con la distancia euclidiana (red de líneas rectas);
    - eficiencia relativa = eficiencia / eficiencia ideal (adimensional, entre 0 y 1);
    - circuity de rutas: media de d_red / d_euclidiana sobre los pares con ruta;
    - diámetro: máxima distancia finita observada (exacto si ``fuentes`` es None, es decir,
      si se usan todos los nodos como origen).
    """
    fuentes = np.arange(m.shape[0]) if fuentes is None else np.asarray(fuentes)
    s_inv = s_inv_euc = s_circ = s_d = 0.0
    n_pares = n_finitos = 0
    diametro = 0.0
    for i in range(0, len(fuentes), bloque):
        f = fuentes[i:i + bloque]
        d = dijkstra(m, directed=dirigido, indices=f)
        euc = np.sqrt(((xy[f][:, None, :] - xy[None, :, :]) ** 2).sum(axis=2))
        mascara = euc > 0                       # excluye i == j (y nodos superpuestos)
        finito = np.isfinite(d) & mascara
        s_inv += (1.0 / d[finito]).sum()
        s_inv_euc += (1.0 / euc[mascara]).sum()
        s_circ += (d[finito] / euc[finito]).sum()
        s_d += d[finito].sum()
        n_pares += int(mascara.sum())
        n_finitos += int(finito.sum())
        if finito.any():
            diametro = max(diametro, float(d[finito].max()))
    return {
        "eficiencia": s_inv / n_pares,
        "eficiencia_ideal": s_inv_euc / n_pares,
        "eficiencia_relativa": s_inv / s_inv_euc,
        "circuity_rutas": s_circ / n_finitos,
        "diametro": diametro,
        "distancia_media": s_d / n_finitos,
        "pares_sin_ruta_pct": 100 * (1 - n_finitos / n_pares),
    }


def fraccion_scc_gigante(m, n_original):
    """Tamaño del mayor componente fuertemente conexo, como fracción de ``n_original``."""
    _, etiquetas = connected_components(m, directed=True, connection="strong")
    return float(np.bincount(etiquetas).max() / n_original)


def a_simple_no_dirigido(G, peso="length"):
    """Grafo simple no dirigido (mínimo peso entre aristas paralelas o de sentido opuesto)."""
    H = nx.Graph()
    H.add_nodes_from(G.nodes(data=True))
    for u, v, d in G.edges(data=True):
        if u == v:
            continue
        w = float(d[peso])
        if not H.has_edge(u, v) or w < H[u][v][peso]:
            H.add_edge(u, v, **{peso: w})
    return H
