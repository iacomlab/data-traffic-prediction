import os
import json

import osmnx as ox

BASE_RUTE = os.sep.join(os.path.dirname(__file__).split(os.sep)[:-1])
BASE_RUTE_ZONAS = f'{BASE_RUTE}{os.sep}zonas'


def load_graph_area(area):
    return ox.load_graphml(os.sep.join([BASE_RUTE_ZONAS, area, f'{area}.graphml']))


def load_tiles_area(area):
    return json.load(open(os.sep.join([BASE_RUTE_ZONAS, area, f"{area}_tiles.json"]),
                          encoding='utf8', mode='r'))['tiles']


def resolve_rute_assets():
    return os.sep.join([BASE_RUTE, "assets"]) + os.sep
