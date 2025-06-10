import os
from mongo_manager import RepositoryBase
from mongo.entity.static_markers.metro_stop import MetroStop
from utils.utils_files import load_tiles_area


class RepositoryMetroStop(RepositoryBase[MetroStop]):

    def __init__(self, connection_collection=None):
        super().__init__(os.getenv('COLLECTION_METRO_STOPS'), MetroStop, connection_collection=connection_collection)

    def find_all_by_area(self, area, limit: int = 0, skip: int = 0):
        tiles = load_tiles_area(area)
        return self.find_many(filter_dict={
            "entradas_geo": {
                '$elemMatch': {
                    '$geoWithin': {
                        '$geometry': {
                            'type': "MultiPolygon",
                            'coordinates': [[[tile['corners_0'], tile['corners_1'],
                                              tile['corners_2'], tile['corners_3'],
                                              tile['corners_0']]] for tile in tiles]
                            }
                        }
                    }
            }
        }, skip=skip, limit=limit)
