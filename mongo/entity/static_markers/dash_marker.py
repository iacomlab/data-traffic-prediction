from abc import ABC, abstractmethod


class DashMarker(ABC):
    ICON_IMAGE = None
    ICON_ID = None

    @staticmethod
    @abstractmethod
    def dash_transform(list_objeto) -> list[dict]:
        pass

    @property
    def visible(self) -> bool:
        return True

    @property
    def alpha(self) -> float:
        return 1.0

    @property
    @abstractmethod
    def tooltip(self) -> str:
        pass

    @property
    @abstractmethod
    def lat(self) -> float:
        pass

    @property
    @abstractmethod
    def lng(self) -> float:
        pass


class Tiles(DashMarker):
    #ICON_IMAGE = open(f'{resolve_rute_assets()}default_marker.svg', "r+").read()
    ICON_ID = 'tiles'

    @staticmethod
    def dash_transform(list_objeto) -> list[dict]:
        list_objeto: list[Tiles]
        return [
            {
                "icon_id": f"{marker.ICON_ID}_{i}",
                "icon_image": marker.ICON_IMAGE,
                "lat": marker.lat,
                "lon": marker.lng,
                "visible": marker.visible,
                "alpha": marker.alpha,
                "tooltip": marker.tooltip
            }
            for i, marker in enumerate(list_objeto)
        ]

    def __init__(self, identificador_tile, zoom, lat: float, lng: float):
        self.indentificador_tile = identificador_tile
        self.zoom = zoom
        self.__lat = lat
        self.__lng = lng

    @property
    def lat(self) -> float:
        return self.__lat

    @property
    def lng(self) -> float:
        return self.__lng

    @property
    def tooltip(self) -> str:
        return f'Tile {self.indentificador_tile} (Zoom {self.zoom})- [{self.lng:.4f}, {self.lat:.4f}]'
