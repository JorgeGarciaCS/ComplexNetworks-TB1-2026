"""Verifica las anclas <!-- CIFRA: clave = valor --> contra reports/cifras.json.

Solo usa la biblioteca estándar, así que corre en CI sin instalar osmnx.

    python scripts/check_cifras.py               # falla (exit 1) si alguna ancla no coincide
    python scripts/check_cifras.py --autoprueba  # comprueba que el propio verificador funciona
"""
import json
import pathlib
import re
import sys
import tempfile

RAIZ = pathlib.Path(__file__).resolve().parents[1]
PATRONES = ["docs/articulo/[0-9]*.md", "docs/guion*.md", "README.md"]
ANCLA = re.compile(r"<!--\s*CIFRA:\s*([\w.\-]+)\s*=\s*(.*?)\s*-->")


def coincide(texto: str, valor) -> bool:
    """Compara numéricamente si ambos son números; si no, como texto."""
    try:
        return float(texto) == float(valor)
    except (TypeError, ValueError):
        return texto == str(valor)


def verificar(raiz: pathlib.Path, cifras: dict) -> tuple[list[str], set[str]]:
    errores, citadas = [], set()
    archivos = sorted({p for patron in PATRONES for p in raiz.glob(patron)})
    for archivo in archivos:
        rel = archivo.relative_to(raiz).as_posix()
        for n, linea in enumerate(archivo.read_text(encoding="utf-8").splitlines(), 1):
            for clave, texto in ANCLA.findall(linea):
                citadas.add(clave)
                if clave not in cifras:
                    errores.append(f"{rel}:{n}: '{clave}' no existe en reports/cifras.json")
                elif not coincide(texto, cifras[clave]):
                    errores.append(
                        f"{rel}:{n}: '{clave}' = {texto} en el texto, "
                        f"pero {cifras[clave]} en reports/cifras.json"
                    )
    return errores, citadas


def cargar(raiz: pathlib.Path) -> dict:
    ruta = raiz / "reports" / "cifras.json"
    return json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else {}


def autoprueba() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        raiz = pathlib.Path(tmp)
        (raiz / "docs" / "articulo").mkdir(parents=True)
        (raiz / "reports").mkdir()
        (raiz / "reports" / "cifras.json").write_text(
            json.dumps({"red.nodos": 7412, "pct.sin_maxspeed": 18.0, "huerfana": 1})
        )
        md = raiz / "docs" / "articulo" / "01-prueba.md"
        md.write_text(
            "Nodos 7 412 <!-- CIFRA: red.nodos = 7412 -->, "
            "faltan 18.0 % <!-- CIFRA: pct.sin_maxspeed = 18.0 -->.\n",
            encoding="utf-8",
        )
        errores, citadas = verificar(raiz, cargar(raiz))
        assert errores == [] and citadas == {"red.nodos", "pct.sin_maxspeed"}, errores
        md.write_text(
            "Nodos <!-- CIFRA: red.nodos = 2500 -->, <!-- CIFRA: no.existe = 1 -->\n",
            encoding="utf-8",
        )
        errores, _ = verificar(raiz, cargar(raiz))
        assert len(errores) == 2, errores
        assert "2500" in errores[0] and "no existe" in errores[1], errores
    print("autoprueba OK: detecta valores distintos y claves inexistentes")
    return 0


def main() -> int:
    if "--autoprueba" in sys.argv:
        return autoprueba()
    cifras = cargar(RAIZ)
    errores, citadas = verificar(RAIZ, cifras)
    for clave in sorted(set(cifras) - citadas):
        print(f"aviso: '{clave}' está en cifras.json pero ningún documento la cita")
    for e in errores:
        print(f"ERROR {e}")
    print(f"{len(citadas)} claves citadas, {len(cifras)} registradas, {len(errores)} errores")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
