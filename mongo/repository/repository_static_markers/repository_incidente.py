import os
from mongo_manager import RepositoryBase
from mongo.entity.static_markers.incidente import Incidencia
from datetime import datetime

from utils.utils_files import load_tiles_area


class RepositorioIncidencia(RepositoryBase[Incidencia]):
    def __init__(self):
        super().__init__(os.getenv('COLLECTION_INCIDENTS'), Incidencia)

    def find_incidentes_actuales(self, **kwargs):
        fecha_actual = datetime.now()
        #fecha_actual_str = fecha_actual.strftime("%d/%m/%Y %H:%M")

        # Crear el filtro para buscar incidencias cuyo campo 'hasta' sea mayor a la fecha actual
        filter_dict = {
            'hasta': {'$gt': fecha_actual}
        }

        # Obtener las incidencias filtradas
        result = self.find_many(filter_dict=filter_dict, **kwargs)

        return result

    def find_all_by_area(self, area, limit: int = 0, skip: int = 0):
        tiles = load_tiles_area(area)
        fecha_actual = datetime.now()
        return self.find_many(filter_dict={
            "geometry.location_geo":
                {'$geoWithin': {
                    '$geometry': {
                        'type': "MultiPolygon",
                        'coordinates': [[[tile['corners_0'], tile['corners_1'],
                                          tile['corners_2'], tile['corners_3'],
                                          tile['corners_0']]] for tile in tiles]
                    }}},
            'hasta': {'$gt': fecha_actual}
        }, skip=skip, limit=limit)

