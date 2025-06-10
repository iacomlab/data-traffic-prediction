import os
from mongo_manager import RepositoryBase

from mongo.entity.static_markers.establecimiento import GoogleEstablishment, meaningless_tags
from utils.utils_files import load_tiles_area


class RepositorioEstablecimiento(RepositoryBase[GoogleEstablishment]):

    def __init__(self):
        super().__init__(os.getenv('COLLECTION_ESTABLECIMIENTOS'), GoogleEstablishment)

    def find_all_not_meaningless(self, skip: int = 0, limit: int = 1000, sort=None):
        return self.find_many(filter_dict={'types': {'$elemMatch': {'$nin': meaningless_tags}}}, skip=skip, limit=limit,
                              sort=sort)

    def find_all_by_area(self, area, limit: int = 0, skip: int = 0, sort=None):
        tiles = load_tiles_area(area)
        return self.find_many(filter_dict={
            "geometry.location_geo":
                {'$geoWithin':
                    {'$geometry': {
                        'type': "MultiPolygon",
                        'coordinates': [[[tile['corners_0'], tile['corners_1'],
                                          tile['corners_2'], tile['corners_3'],
                                          tile['corners_0']]] for tile in tiles]}
                    }},
            'types': {'$elemMatch': {'$nin': meaningless_tags}},
            'user_ratings_total': {'$gt': 10},
        }, skip=skip, limit=limit, sort={'user_ratings_total': -1})


# {"geometry.location_geo":{'$geoWithin': {'$box': [tiles[0]['corners_1'], tiles[0]['corners_3']]}}}

def add_geometry_geo():
    repo = RepositorioEstablecimiento()
    st = repo.find_all(limit=-1)
    for x in st:
        x.geometry['location_geo'] = {'coordinates': [x.geometry['location']['lng'],
                                                      x.geometry['location']['lat']], 'type': 'Point'}


if __name__ == '__main__':
    repo = RepositorioEstablecimiento()
    st = repo.find_all_by_area('soho')
    print(len(st))
