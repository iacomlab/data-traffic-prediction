import os

from mongo_manager import RepositoryBase

from mongo.entity.static_markers.ev_recharge_point import EVRechargePoint
from utils.utils_files import load_tiles_area


class RepositoryEvRechargePoint(RepositoryBase[EVRechargePoint]):

    def __init__(self, connection_collection=None):
        super().__init__(os.getenv('COLLECTION_EV_RECHARGE'), EVRechargePoint,
                         connection_collection=connection_collection)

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