

from mongo_manager import ObjetoMongoAbstract
from pyproj import Transformer, Proj

from mongo.entity.static_markers.dash_marker import DashMarker

utm_proj = Proj(proj="utm", zone=30, datum="WGS84")
lat_lon_proj = Proj(proj="latlong", datum="WGS84")


class EVRechargePoint(ObjetoMongoAbstract, DashMarker):
    ICON_ID = 'ev_recharge_point'
    TRANSFORMER = Transformer.from_proj(utm_proj, lat_lon_proj)

    @staticmethod
    def dash_transform(list_objeto) -> list[dict]:
        list_objeto: list[EVRechargePoint]
        return [
            {
                "icon_id": f"{marker.ICON_ID}",
                "icon_image": marker.ICON_ID,
                "lat": marker.lat,
                "lon": marker.lng,
                "nombre": marker.nombre,
                "tipo_recarga": marker.tipo_recarga,
                "max_recharge": marker.max_recharge,
                "max_vehiculos": marker.max_vehiculos,
                "visible": marker.visible,
                "alpha": marker.alpha,
                "tooltip": marker.tooltip
            }
            for marker in list_objeto
        ]

    @property
    def transform_lon_lat(self):
        return self.TRANSFORMER.transform(self.geometry['coordinates'][0], self.geometry['coordinates'][1])

    @property
    def lat(self):
        return self.transform_lon_lat[1]

    @property
    def lng(self):
        return self.transform_lon_lat[0]

    @property
    def tooltip(self) -> str:
        return f'EV Recharge Point\n{self.nombre}\nType: {self.tipo_recarga}\nCapacity: {self.max_vehiculos}'

    def __init__(self, identificador=None, geometry=None, properties: dict = None, _id=None, **kwargs):
        super().__init__(_id, **kwargs)
        if properties is None:
            properties = {}
        self.identificador = identificador
        self.geometry = geometry
        self.properties = properties

    @property
    def nombre(self) -> str:
        return self.properties.get("NOMBRE", "NULL")

    @property
    def max_vehiculos(self) -> str:
        return self.properties.get("INFOESP", [{}])[0].get('Plazas_de_vehiculo_disponibles_para_recarga', 'NULL')

    @property
    def max_recharge(self) -> str:
        return self.properties.get("INFOESP", [{}])[0].get('Numero_de_puntos_de_recarga', 'NULL')

    @property
    def tipo_recarga(self) -> str:
        return self.properties.get("INFOESP", [{}])[0].get('Tipologia_de_carga', 'NULL')
