"""Registro único de cifras del TF.

Es la única forma de que un número entre al artículo, al README o al guion: el notebook lo
registra aquí y el texto lo cita con su ancla ``<!-- CIFRA: clave = valor -->``.
``scripts/check_cifras.py`` verifica que coincidan.
"""
import json
import math
import pathlib

RUTA = pathlib.Path(__file__).resolve().parents[1] / "reports" / "cifras.json"


def registrar(clave: str, valor, decimales: int | None = None) -> None:
    """Escribe o actualiza una cifra en ``reports/cifras.json``.

    ``decimales`` redondea floats (por ejemplo, porcentajes a 1 decimal). Los tipos de numpy
    se convierten a tipos nativos para que el JSON sea legible.
    """
    if hasattr(valor, "item"):  # numpy escalar -> int/float nativo
        valor = valor.item()
    if isinstance(valor, float) and not math.isfinite(valor):
        raise ValueError(f"{clave}: valor no finito ({valor})")
    if decimales is not None:
        valor = round(valor, decimales)
    datos = json.loads(RUTA.read_text(encoding="utf-8")) if RUTA.exists() else {}
    datos[clave] = valor
    RUTA.parent.mkdir(exist_ok=True)
    RUTA.write_text(
        json.dumps(datos, indent=1, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )
