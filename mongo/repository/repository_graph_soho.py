import os
from mongo_manager import RepositoryBase
from mongo.entity.graph import Graph


class RepositorioGraphSoho(RepositoryBase[Graph]):
    def __init__(self):
        super().__init__(os.getenv('COLLECTION_GRAPHS_SOHO'), Graph)

    def obtener_fechas_disponibles(self):
        fechas = self.collection.distinct("datetime")
        return sorted(fechas)

    def obtener_grafos_por_periodo(self, fecha_inicio, fecha_fin):
        return self.find_many({
            "datetime": {"$gte": fecha_inicio, "$lte": fecha_fin}
        }, sort={"datetime":1})
