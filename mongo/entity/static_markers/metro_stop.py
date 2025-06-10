from mongo_manager import ObjetoMongoAbstract

from mongo.entity.static_markers.dash_marker import DashMarker


class MetroStop(ObjetoMongoAbstract, DashMarker):
    ICON_ID = 'metro_stop'

    @staticmethod
    def dash_transform(list_objeto) -> list[dict]:
        list_objeto: list[MetroStop]
        return [
            {
                "icon_id": f"{x.ICON_ID}",
                "icon_image": x.ICON_ID,
                "lat": marker[0],
                "lon": marker[1],
                'nombre': x.nombre_parada,
                'lineas': x.lineas,
                "visible": x.visible,
                "alpha": x.alpha,
                "tooltip": x.tooltip
            }
            for x in list_objeto for marker in x.entradas_metro
        ]

    @property
    def tooltip(self) -> str:
        return f'Metro Station\n{self.nombre_parada}'

    @property
    def lat(self) -> [float]:
        return [x[0] for x in self.entradas_metro]

    @property
    def lng(self) -> [float]:
        return [x[1] for x in self.entradas_metro]

    def __init__(self, nombre_parada, entradas_metro=None, entradas_geo: list = None, lineas=None, _id=None, **kwargs):
        super().__init__(_id, **kwargs)
        if lineas is None:
            lineas = []
        if entradas_geo is None:
            entradas_geo = []
        self.nombre_parada = nombre_parada
        self.lineas = lineas
        self.entradas_metro = entradas_metro
        self.entradas_geo = entradas_geo

    def __repr__(self):
        return f'Parada Metro - {self.nombre_parada}'
