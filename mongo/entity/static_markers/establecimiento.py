import re

from mongo_manager import ObjetoMongoAbstract

from mongo.entity.static_markers.dash_marker import DashMarker


def es_arabe(cadena):
    # Verificamos si hay caracteres árabes en la cadena usando un rango Unicode
    return re.search(r'[\u0600-\u06FF]', cadena) is not None


meaningless_tags = ['route', 'point_of_interest', 'establishment',
                    'political', 'locality', 'sublocality', 'sublocality_level_1']


def boolean_not_none(c):
    return c is not None and c


agrupacion_tipos = {
    'night_club': 'OCIO_NOCTURNO',
    'restaurant': 'RESTAURACION',
    'cafe': 'RESTAURACION',
    'bar': 'RESTAURACION',
    'lodging': 'ALOJAMIENTO',
    'park': 'LUGAR_TURISTICO',
    'museum': 'LUGAR_TURISTICO',
    'church': 'LUGAR_TURISTICO',
    'tourist_attraction': 'LUGAR_TURISTICO',
    'art_gallery': 'LUGAR_TURISTICO',
    'cinema': 'LUGAR_ACTIVIDAD',
    'theatre': 'LUGAR_ACTIVIDAD',
    'theater': 'LUGAR_ACTIVIDAD',
    'store': 'TIENDA',
    'health': 'SALUD',
    'hospital': 'SALUD',
    'school': 'EDUCACION',
    "secondary_school": 'EDUCACION',
    "university": 'EDUCACION',
    "primary_school": 'EDUCACION'
}


def check_if_disco(place):
    place = place.__dict__
    if not (boolean_not_none(place.get('serves_breakfast')) or
            boolean_not_none(place.get('serves_lunch')) or
            boolean_not_none(place.get('serves_brunch')) or
            boolean_not_none(place.get('serves_dinner'))):
        max_close = 0
        for z in place.get("opening_hours", {}).get("periods", {}):
            close = z['close']['time']
            if close[0] == '0':
                close = '1' + close
            if max_close < int(close):
                max_close = int(close)
        if max_close > 10050:
            min_open = 1000000000
            for z in place.get("opening_hours", {}).get("periods", {}):
                openo = z['open']['time']
                if min_open > int(openo):
                    min_open = int(openo)
            if 200 >= min_open or 2000 < min_open:
                return 'OCIO_NOCTURNO'
        return 'RESTAURACION'


aditional_consult = {
    'bar': check_if_disco
}

prioridades_tipos = {
    'OCIO_NOCTURNO': 100,
    'RESTAURACION': 90,
    'SALUD': 80,
    'EDUCACION': 75,
    'LUGAR_ACTIVIDAD': 70,
    'LUGAR_TURISTICO': 60,
    'ALOJAMIENTO': 40,
    'TIENDA': 30,
    'OTROS': 0
}


class GoogleEstablishment(ObjetoMongoAbstract, DashMarker):
    ICON_ID = 'establecimientos'

    @staticmethod
    def dash_transform(list_objeto: list) -> list[dict]:
        list_objeto: list[GoogleEstablishment]
        return [
            {
                "icon_id": f"{marker.ICON_ID}",
                "icon_image": marker.ICON_ID,
                "lat": marker.lat,
                "lon": marker.lng,
                "visible": marker.visible,
                "alpha": marker.alpha,
                "tooltip": marker.tooltip
            }
            for i, marker in enumerate(list_objeto)
        ]

    def __init__(self, name: str, geometry: dict,
                 vicinity: str = None,
                 user_ratings_total: int = 0, types: list = None, _id=None, **kwargs):
        super().__init__(_id=_id, **kwargs)
        if types is None:
            types = []
        self.name = name
        self.geometry = geometry
        self.vicinity = vicinity  # Localizacion
        self.user_ratings_total = user_ratings_total
        self.types = types

    @property
    def lat(self):
        return self.geometry.get('location', {}).get('lat', None)

    @property
    def lng(self):
        return self.geometry.get('location', {}).get('lng', None)

    @property
    def agrupacion_tipos(self):
        return set([
            agrupacion_tipos.get(x, 'OTROS')
            if x not in aditional_consult else aditional_consult[x](self)
            for x in self.types
        ])

    @property
    def real_type(self):
        return max(self.agrupacion_tipos,
                   key=lambda x: prioridades_tipos.get(x))

    @property
    def tooltip(self) -> str:
        return f"Establishment\n{self.normalized_name}\nVicinity: {self.vicinity}\nTypes: {self.real_types}"

    @property
    def real_types(self):
        return list(filter(lambda x: x not in meaningless_tags, self.types))

    @property
    def is_establishment(self):
        return self.user_ratings_total > 5 and len(self.real_types) > 0

    @property
    def normalized_name(self):
        palabras = self.name.split()
        resultado = []
        arabe = False
        for palabra in palabras:
            if es_arabe(palabra):
                # Agregar marcas de RTL para las palabras en árabe
                resultado.append(f"\u200F{palabra}\u200E")
                arabe = True
            else:
                resultado.append(palabra)
        return (('\u200E' if arabe else '') + ' '.join(resultado).replace(';', '')).encode('utf-8').decode()

    def __str__(self):
        return f'{self.normalized_name} ({self.real_type}): {self.user_ratings_total}'

    def __repr__(self):
        return f'{self.normalized_name} ({self.real_type}): {self.user_ratings_total}'
