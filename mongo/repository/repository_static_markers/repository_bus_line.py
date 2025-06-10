import os
from mongo_manager import RepositoryBase
from mongo.entity.static_markers.bus import BusLine


class RepositorioBus(RepositoryBase[BusLine]):

    def __init__(self):
        super().__init__(os.getenv('COLLECTION_BUS_STOPS'), BusLine)

    def find_distinct_paradas(self, **kwargs):

        pipeline = [
            {
                '$project': {
                    'paradas': {'$concatArrays': ['$paradas.ida', '$paradas.vuelta']}
                }
            },
            {
                '$unwind': '$paradas'
            },
            {
                '$group': {
                    '_id': '$paradas._id',
                    'codigo_parada': {'$first': '$paradas.codigo_parada'},
                    'nombre_parada': {'$first': '$paradas.nombre_parada'},
                    'posicion': {'$first': '$paradas.posicion'},
                    'lineas': {'$first': '$paradas.lineas'}
                }
            }
        ]

        # Realizamos la consulta con el filtro y la agregación
        result = list(self.collection.aggregate(pipeline))

        return result