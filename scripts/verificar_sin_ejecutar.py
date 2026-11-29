"""Verificación para el juez sin ejecutar notebooks (solo biblioteca estándar).

    python scripts/verificar_sin_ejecutar.py

Comprueba que:
1. cada notebook NN_*.ipynb fue ejecutado completo y en orden (todas las celdas de código
   con execution_count consecutivo desde 1) y no tiene salidas de error;
2. los hashes de data/MANIFEST.sha256 coinciden con los archivos de data/.

No reemplaza la corrida completa (`ejecutar_todo.py`), que un humano hace antes de entregar.
"""
import hashlib
import json
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[1]


def revisar_notebooks() -> list[str]:
    errores = []
    for nb in sorted((RAIZ / "notebooks").glob("[0-9][0-9]_*.ipynb")):
        celdas = [c for c in json.loads(nb.read_text(encoding="utf-8"))["cells"]
                  if c["cell_type"] == "code" and "".join(c["source"]).strip()]
        cuentas = [c.get("execution_count") for c in celdas]
        if cuentas != list(range(1, len(celdas) + 1)):
            errores.append(f"{nb.name}: no se ejecutó completo y en orden (execution_count={cuentas})")
        for i, c in enumerate(celdas, 1):
            for o in c.get("outputs", []):
                if o.get("output_type") == "error":
                    errores.append(f"{nb.name}: celda de código {i} terminó con {o.get('ename')}")
        print(f"{nb.name}: {len(celdas)} celdas de código ejecutadas")
    return errores


def revisar_manifest() -> list[str]:
    ruta = RAIZ / "data" / "MANIFEST.sha256"
    if not ruta.exists():
        return ["data/MANIFEST.sha256 no existe"]
    errores = []
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        if not linea.strip():
            continue
        h, nombre = linea.split(maxsplit=1)
        archivo = RAIZ / "data" / nombre.strip().lstrip("*")
        if not archivo.exists():
            errores.append(f"MANIFEST: falta data/{archivo.name}")
        elif hashlib.sha256(archivo.read_bytes()).hexdigest() != h:
            errores.append(f"MANIFEST: el hash de data/{archivo.name} no coincide")
        else:
            print(f"MANIFEST: data/{archivo.name} OK")
    return errores


def main() -> int:
    errores = revisar_notebooks() + revisar_manifest()
    for e in errores:
        print(f"ERROR {e}")
    print("OK" if not errores else f"{len(errores)} errores")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
