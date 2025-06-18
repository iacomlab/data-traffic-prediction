import math


class TileUtility:
    def __init__(self, zoom=14, x1=7988, y1=6393, x2=7988, y2=6392):
        self.zoom = zoom
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

    def tile_to_latlon(self, x, y):
        n = 2.0 ** self.zoom
        lon_deg = x / n * 360.0 - 180.0
        lat_deg = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / n))))
        return lat_deg, lon_deg

    def calcular_centro(self):
        # Convertir las coordenadas de las tiles a latitud y longitud
        lat1, lon1 = self.tile_to_latlon(self.x1, self.y1)
        lat2, lon2 = self.tile_to_latlon(self.x2, self.y2)

        # Calcular el centro promedio entre las dos coordenadas
        lat_centro = (lat1 + lat2) / 2
        lon_centro = (lon1 + lon2) / 2

        return lat_centro, lon_centro


if __name__ == "__main__":
    # Crear una instancia de TileUtility con valores personalizados
    tile_util = TileUtility(zoom=14, x1=7988, y1=6393, x2=7988, y2=6392)

    # Calcular el centro entre las tiles proporcionadas
    lat_centro, lon_centro = tile_util.calcular_centro()
