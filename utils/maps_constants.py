from dotenv import load_dotenv
import os

load_dotenv()
MAPBOX_ACCESS_TOKEN = os.getenv('MAPBOX_ACCESS_TOKEN')

SET_UP = {
    "OSMNX_QUERY": 'Málaga, Spain',

    "TILE_LAYER_URL": '',
    "TILE_LAYER_ATTRIBUTION": '',
    "TILE_LAYER_SUBDOMAINS": '',
    # Mapa Blanco 2D
    # "TILE_LAYER_URL": '//c.basemaps.cartocdn.com/light_all/{z}/{x}/{y}.png',
    # "TILE_LAYER_SUBDOMAINS": 'abcd',

    # "TILE_LAYER_URL": '//api.mapbox.com/styles/v1/mapbox/streets-v11/tiles/{z}/{x}/{y}?access_token=' + MAPBOX_ACCESS_TOKEN,
    # "TILE_LAYER_ATTRIBUTION": 'Map tiles by <a href="https://www.mapbox.com/about/maps/">© Mapbox</a><a href="https://www.openstreetmap.org/about/">© OpenStreetMap</a>',

    # "TILE_LAYER_URL": '//tiles.stadiamaps.com/tiles/stamen_toner/{z}/{x}/{y}.png',
    # "TILE_LAYER_ATTRIBUTION": 'Map tiles by <a href="http://stamen.com">Stamen Design</a>, under <a href="http://creativecommons.org/licenses/by/3.0">CC BY 3.0</a>. Data by <a href="http://openstreetmap.org">OpenStreetMap</a>, under <a href="http://www.openstreetmap.org/copyright">ODbL</a>.',


    "MAP_CENTER": [36.7157, -4.4222],
    "MAP_ZOOM": 15,
    "MAP_STYLE": {'width': '100%', 'height': '65vh'},
    "TILE_LAYER_OPACITY": 60,
}

HIGHWAY_TYPES = ['secondary', 'motorway', 'motorway_link', 'primary', 'tertiary', 'residential', 'primary_link', 'tertiary_link', 'secondary_link', 'unclassified', 'living_street']