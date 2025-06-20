from mongo_manager import ObjetoMongoAbstract
from pyproj import Transformer, Proj

from mongo.entity.static_markers.dash_marker import DashMarker

utm_proj = Proj(proj="utm", zone=30, datum="WGS84")
lat_lon_proj = Proj(proj="latlong", datum="WGS84")


class Incidencia(ObjetoMongoAbstract, DashMarker):

    ICON_ID = 'incident'
    TRANSFORMER = Transformer.from_proj(utm_proj, lat_lon_proj)

    @staticmethod
    def dash_transform(list_objeto) -> list[dict]:
        list_objeto: list[Incidencia]
        return [
            {
                "icon_id": f"{marker.ICON_ID}",
                "icon_image": marker.ICON_ID,
                'tipocorte': marker.tipocorte,
                'descripcion': marker.descripcion,
                'direccion': marker.direccion,
                'desde': marker.desde,
                'hasta': marker.hasta,
                'tipoafectacion': marker.tipoafectacion,
                "lat": marker.lat,
                "lon": marker.lng,
                "visible": marker.visible,
                "alpha": marker.alpha,
                "tooltip": marker.tooltip
            }
            for i, marker in enumerate(list_objeto)
        ]

    @property
    def tooltip(self) -> str:
        return f"Incident\n{self.tipocorte}\nFrom {self.desde} to {self.hasta}\nDescription: {self.descripcion}"

    def __init__(self, identificador,
                 geometry, hashcode,
                 descripcion, tipocorte, tipoafectacion, direccion, desde, hasta,
                 _id=None, **kwargs):
        super().__init__(_id=_id, **kwargs)
        self.identificador = identificador
        self.geometry = geometry
        self.hashcode = hashcode
        self.descripcion = descripcion
        self.tipocorte = tipocorte
        self.tipoafectacion = tipoafectacion
        self.direccion = direccion
        self.desde = desde
        self.hasta = hasta

    @property
    def transform_lon_lat(self):
        return self.TRANSFORMER.transform(self.geometry['coordinates'][0], self.geometry['coordinates'][1])

    @property
    def lat(self):
        return self.transform_lon_lat[1]

    @property
    def lng(self):
        return self.transform_lon_lat[0]

    def __str__(self):
        return f'{self.identificador}: {self.hashcode}'

    @staticmethod
    def active_in_radius_of_link(link_coord, fecha_link, incidentes:list, max_dist_metros:float):
        # Calcula punto medio del enlace
        mid_x = (link_coord[0] + link_coord[0]) / 2
        mid_y = (link_coord[1] + link_coord[1]) / 2
        link_midpoint = (mid_x, mid_y)

        for inc in incidentes:
            if inc["desde"] <= fecha_link <= inc["hasta"]:
                inc_coord = inc["coordinates"][:2]  # coordenadas UTM
                dist = ((link_midpoint[0] - inc_coord[0]) ** 2 + (link_midpoint[1] - inc_coord[1]) ** 2) ** 0.5
                if dist <= max_dist_metros:
                    return True
        return False