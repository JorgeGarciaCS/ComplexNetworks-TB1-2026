"""Configuración común del TF: área de estudio, rutas de datos, CRS y semilla.

Los notebooks se ejecutan con el directorio de trabajo en ``notebooks/``; las rutas se
resuelven desde la raíz del repo para que funcionen igual desde cualquier lugar.
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[1]
DATA = RAIZ / "data"
IMG = RAIZ / "docs" / "img"

RANDOM_SEED = 42
CRS_METRICO = "EPSG:32718"  # UTM 18S, Lima
NETWORK_TYPE = "drive"

# Clave corta (para cifras y atributos) -> consulta a Nominatim
DISTRITOS = {
    "miraflores": "Miraflores, Provincia de Lima, Lima, Peru",
    "san_isidro": "San Isidro, Provincia de Lima, Lima, Peru",
    "surquillo": "Surquillo, Provincia de Lima, Lima, Peru",
    "barranco": "Barranco, Provincia de Lima, Lima, Peru",
}

# Atractores de viajes (capa complementaria de POI)
TAGS_POI = {
    "amenity": ["hospital", "clinic", "school", "university"],
    "shop": ["mall", "supermarket"],
}

PREFIJO = "lima4_drive"
# Datos crudos que produce 01 (entran en data/MANIFEST.sha256)
GRAFO_CRUDO = DATA / f"{PREFIJO}.graphml"
GRAFO_CRUDO_GPKG = DATA / f"{PREFIJO}.gpkg"
DISTRITOS_GPKG = DATA / "lima4_distritos.gpkg"
POIS_GPKG = DATA / "lima4_pois.gpkg"
METADATA = DATA / "metadata_descarga.json"
# Derivados (se regeneran en cada corrida)
GRAFO_PROJ = DATA / f"{PREFIJO}_proj.graphml"
GRAFO_POI = DATA / f"{PREFIJO}_poi.graphml"
GRAFO_CENTRALIDADES = DATA / f"{PREFIJO}_centralities.graphml"
CACHE_OSM = DATA / "cache"
