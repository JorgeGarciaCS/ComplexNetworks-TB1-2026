"""Ejecuta los notebooks NN_*.ipynb en orden y falla en cuanto uno falle.

    python scripts/ejecutar_todo.py             # 01 -> último (descarga de Overpass)
    python scripts/ejecutar_todo.py --desde 02  # parte del .graphml guardado en data/

Cada notebook se ejecuta con el directorio de trabajo en notebooks/ y se guarda con sus
salidas (son la evidencia). Al final se escribe data/MANIFEST.sha256 con el hash de los
grafos, que el anexo del artículo debe citar.
"""
import argparse
import hashlib
import pathlib
import sys
import time

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

RAIZ = pathlib.Path(__file__).resolve().parents[1]
NOTEBOOKS = RAIZ / "notebooks"
DATA = RAIZ / "data"


def escribir_manifest() -> None:
    """Hash de los datos crudos que produce 01 (el "hash del grafo utilizado" del Anexo 8).

    Los .graphml derivados no entran: se regeneran en cada corrida.
    """
    sys.path.insert(0, str(RAIZ))
    from src.config import DISTRITOS_GPKG, GRAFO_CRUDO, GRAFO_CRUDO_GPKG, POIS_GPKG

    lineas = []
    for ruta in (GRAFO_CRUDO, GRAFO_CRUDO_GPKG, DISTRITOS_GPKG, POIS_GPKG):
        h = hashlib.sha256(ruta.read_bytes()).hexdigest()
        lineas.append(f"{h}  {ruta.name}")
    (DATA / "MANIFEST.sha256").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(f"data/MANIFEST.sha256: {len(lineas)} archivos")


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--desde", default="01", help="prefijo NN del primer notebook a ejecutar")
    args = p.parse_args()

    cuadernos = sorted(n for n in NOTEBOOKS.glob("[0-9][0-9]_*.ipynb") if n.name[:2] >= args.desde)
    if not cuadernos:
        print(f"No hay notebooks desde {args.desde}")
        return 1
    for nb_path in cuadernos:
        inicio = time.time()
        print(f"-> {nb_path.name} ...", flush=True)
        nb = nbformat.read(nb_path, as_version=4)
        cliente = NotebookClient(
            nb, timeout=None, kernel_name="python3",
            resources={"metadata": {"path": str(NOTEBOOKS)}},
        )
        try:
            cliente.execute()
        except CellExecutionError as e:
            nbformat.write(nb, nb_path)  # guarda hasta la celda que falló, para depurar
            print(f"FALLÓ {nb_path.name}:\n{e}")
            return 1
        nbformat.write(nb, nb_path)
        print(f"   OK en {time.time() - inicio:.0f} s")
    escribir_manifest()
    print(f"Todo OK: {len(cuadernos)} notebooks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
