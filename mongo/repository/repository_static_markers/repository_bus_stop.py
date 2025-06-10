import os
from mongo_manager import RepositoryBase
from mongo.entity.static_markers.bus import BusStop
from utils.utils_files import load_tiles_area


class RepositorioBusStops(RepositoryBase[BusStop]):

    def __init__(self):
        super().__init__(os.getenv('COLLECTION_BUS_STOPS'), BusStop)

    def find_all_by_area(self, area, limit: int = 0, skip: int = 0):
        tiles = load_tiles_area(area)
        return self.find_many(filter_dict={
                "geometry.location_geo":
                    {'$geoWithin': {
                        '$geometry': {
                            'type': "MultiPolygon",
                            'coordinates': [[[tile['corners_0'], tile['corners_1'],
                                            tile['corners_2'], tile['corners_3'],
                                            tile['corners_0']]] for tile in tiles]
                        }}}
        }, skip=skip, limit=limit)

# def add_geometry_geo():
#     repo = RepositorioBusStops()
#     st = repo.find_all(limit=-1)
#     for x in st:
#         x.geometry['location_geo'] = {'coordinates': [x.posicion[1],
#                                                       x.posicion[0]], 'type': 'Point'}
#     repo.replace_many_by_id(st)
#
#
# if __name__ == '__main__':
#     add_geometry_geo()
#     # print(1)
