import logging
from importlib.metadata import PackageNotFoundError, version

logger = logging.getLogger(__name__)
logger.addHandler(logging.NullHandler())

from biokb_ipni.db import models
from biokb_ipni.db.manager import DbManager, get_session, import_data
from biokb_ipni.rdf.neo4j_importer import Neo4jImporter, import_neo4j
from biokb_ipni.rdf.turtle import TurtleCreator, create_turtles

try:
    __version__ = version("biokb_ipni")
except PackageNotFoundError:
    # Package is not installed (e.g., during local development)
    __version__ = "unknown"

__all__ = [
    "DbManager",
    "import_data",
    "get_session",
    "Neo4jImporter",
    "import_neo4j",
    "TurtleCreator",
    "create_turtles",
    "models",
]
