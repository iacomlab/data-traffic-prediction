from .repository.repository_static_markers.repository_incidente import RepositorioIncidencia
from .repository.repository_static_markers.repository_establecimiento import RepositorioEstablecimiento
from .repository.repository_static_markers.repository_bus_stop import RepositorioBusStops
from .repository.repository_static_markers.repository_defibrillator import RepositoryDefibrillator
from .repository.repository_static_markers.repository_ev_recharge_point import RepositoryEvRechargePoint
from .repository.repository_static_markers.repository_taxi_stop import RepositoryTaxiStop
from .repository.repository_static_markers.repository_metro_stop import RepositoryMetroStop
from .repository.repository_static_markers.repository_bicycle_parking import RepositoryBicycleParking

from .entity.graph import Graph
from .repository.repository_graph import RepositorioGraph
from .repository.repository_graph_soho import RepositorioGraphSoho

from dotenv import load_dotenv
import os
from mongo_manager import MongoManager

load_dotenv()

if os.getenv('MACHINE') == 'Fran':
    MONGO_URI = os.getenv("MONGO_URI")
    DATABASE_STEP = os.getenv("MONGO_DB")
    db = MongoManager(authenticated=False, db=DATABASE_STEP, bd_online=True, url_online=MONGO_URI)
elif os.getenv('MACHINE') == 'Juan':
    db = MongoManager(username=os.getenv('MONGO_USERNAME'),
                      password=os.getenv('MONGO_PASSWORD'),
                      auth_source=os.getenv('MONGO_AUTH_SOURCE'),
                      db=os.getenv('MONGO_DB'),
                      port_local=int(os.getenv('MONGO_PORT')))
else:
    MONGO_URI = os.getenv("MONGO_URI")
    DATABASE_STEP = os.getenv("MONGO_DB")
    db = MongoManager(authenticated=False, db=DATABASE_STEP, bd_online=True, url_online=MONGO_URI)