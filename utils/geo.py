from pyproj import Transformer
from shapely.geometry import Point

from mongo import db

SEARCH_RADIUS_M = 100

WGS84 = "EPSG:4326"
ETRS89_UTM30 = "EPSG:25830" # Málaga UTM-30N
to_utm = Transformer.from_crs(WGS84, ETRS89_UTM30, always_xy=True)
to_wgs = Transformer.from_crs(ETRS89_UTM30, WGS84, always_xy=True)

def project(lon, lat):
    """↦ coordenadas proyectadas en metros (x, y)."""
    return to_utm.transform(lon, lat)

def geod_buffer(point_wgs84, radius_m=SEARCH_RADIUS_M):
    """Buffer geodésico ≈ círculo en metros alrededor de un punto."""
    x, y = project(*point_wgs84)
    return Point(x, y).buffer(radius_m)

def get_nested_value(d, path):
    """Extrae un valor de un diccionario usando una ruta como 'a.b.0.c'."""
    for key in path:
        if isinstance(d, list):
            d = d[int(key)]
        else:
            d = d.get(key, {})
    return d

def count_near(polygon, collection_name, coord_path_str):
    coord_path = coord_path_str.split(".")
    collection = db[collection_name]
    count = 0
    for doc in collection.find():
        coords = get_nested_value(doc, coord_path)
        if not coords or not isinstance(coords, list):
            continue
        try:
            point = Point(coords)
            if polygon.contains(point):
                count += 1
        except Exception:
            continue
    return count