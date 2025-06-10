from mongo_manager import ObjetoMongoAbstract

from mongo.entity.static_markers.dash_marker import DashMarker


class BusStop(ObjetoMongoAbstract, DashMarker):
    ICON_ID = 'bus_stop'

    @staticmethod
    def dash_transform(list_objeto) -> list[dict]:
        list_objeto: list[BusStop]
        return [
            {
                "icon_id": f"{marker.ICON_ID}",
                "icon_image": marker.ICON_ID,
                "lat": marker.lat,
                "lon": marker.lng,
                'codigo': marker.codigo_parada,
                'nombre': marker.nombre_parada,
                'lineas': list(marker.lineas.keys()),
                "visible": marker.visible,
                "alpha": marker.alpha,
                "tooltip": marker.tooltip
            }
            for i, marker in enumerate(list_objeto)
        ]

    def __init__(self, codigo_parada: int, nombre_parada: str,
                 lineas: dict[list[int]] = None, posicion: list = None,
                 geometry: dict = None,
                 _id=None, **kwargs):
        super().__init__(_id, **kwargs)
        if lineas is None:
            lineas = {}
        if posicion is None:
            posicion = []
        if geometry is None:
            geometry = {}
        self.codigo_parada = codigo_parada
        self.nombre_parada = nombre_parada
        self.lineas = lineas
        self.posicion = posicion
        self.geometry = geometry

    @property
    def lat(self) -> float:
        return self.posicion[0]

    @property
    def lng(self) -> float:
        return self.posicion[1]

    @property
    def tooltip(self) -> str:
        return f"Bus stop\n{self.nombre_parada}({self.codigo_parada})\nBus lines: {list(self.lineas.keys())}"


class BusLine(ObjetoMongoAbstract):

    def __init__(self, nombre_linea, identificador_popular_linea,
                 codigo_linea, paradas, circular, _id=None):
        super().__init__(_id=_id)
        self.name = nombre_linea
        self.identificador_popular_linea = identificador_popular_linea
        self.codigo_linea = codigo_linea
        self.circular = circular
        self.paradas = paradas

    def __str__(self):
        return f'{self.name}: {self.codigo_linea} '
