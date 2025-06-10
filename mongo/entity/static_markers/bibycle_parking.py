from mongo_manager import ObjetoMongoAbstract
from pyproj import Transformer, Proj

from mongo.entity.static_markers.dash_marker import DashMarker

utm_proj = Proj(proj="utm", zone=30, datum="WGS84")
lat_lon_proj = Proj(proj="latlong", datum="WGS84")


class BicycleParking(ObjetoMongoAbstract, DashMarker):
    ICON_ID = 'bicycle_parking'
    TRANSFORMER = Transformer.from_proj(utm_proj, lat_lon_proj)

    @staticmethod
    def dash_transform(list_objeto) -> list[dict]:
        list_objeto: list[BicycleParking]
        return [
            {
                "icon_id": f"{marker.ICON_ID}",
                "icon_image": marker.ICON_ID,
                "lat": marker.lat,
                "lon": marker.lng,
                "nombre": marker.nombre,
                "descripcion": marker.descripcion,
                "plazas": marker.plazas,
                "visible": marker.visible,
                "alpha": marker.alpha,
                "tooltip": marker.tooltip
            }
            for marker in list_objeto
        ]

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
    def descripcion(self) -> str:
        return self.properties.get("DESCRIPCION", "NULL")

    @property
    def plazas(self) -> str:
        return self.properties.get("NROPLAZAS", "NULL")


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
        return f'Bicycle Parking\n{self.nombre}\nSpots: {self.plazas}'

