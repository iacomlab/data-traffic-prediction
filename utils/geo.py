
import numpy as np
import utm


def compute_buffer_rectangle(lat1, lon1, lat2, lon2, buffer_m=50):
    # Convertimos a UTM
    x1, y1, zone_number, zone_letter = utm.from_latlon(lat1, lon1)
    x2, y2, *_ = utm.from_latlon(lat2, lon2)

    # Vector del segmento (enlace)
    dx, dy = x2 - x1, y2 - y1
    length = np.hypot(dx, dy)

    if length == 0:
        return None  # evitar división por cero

    # Vector perpendicular unitario
    ux, uy = -dy / length, dx / length

    # Desplazamientos laterales
    offset_x = ux * buffer_m
    offset_y = uy * buffer_m

    # Cuatro esquinas del rectángulo (en UTM)
    p1 = (x1 + offset_x, y1 + offset_y)
    p2 = (x1 - offset_x, y1 - offset_y)
    p3 = (x2 - offset_x, y2 - offset_y)
    p4 = (x2 + offset_x, y2 + offset_y)

    # Convertir a (lon, lat) para Mongo
    rect_coords = [
        utm.to_latlon(px, py, zone_number, zone_letter)[::-1]  # [::-1] → (lon, lat)
        for (px, py) in [p1, p2, p3, p4]
    ]

    return rect_coords
