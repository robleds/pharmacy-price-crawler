# Exemplos de como criar spider agora
# Criar banco default: python3 manage.py migrate
# Criar todos os bancos: python3 manage.py migrate all
# Criar banco por spider: python3 manage.py migrate onofre

import sys
from scrapy import spiderloader
from scrapy.utils import project

command = sys.argv[1]
try:
    extend = sys.argv[2]
except:
    extend = ""

if command == "migrate":
    from minera_farmacias.core.models import *
    from minera_farmacias.core.engine import get_database_engine

    settings = project.get_project_settings()
    spider_loader = spiderloader.SpiderLoader.from_settings(settings)
    spiders = spider_loader.list()

    if extend == "all":
        for name in spiders:
            engine = get_database_engine(spider=name)
            Produto.metadata.create_all(engine)
            Historico.metadata.create_all(engine)

    elif extend in spiders:
        engine = get_database_engine(extend)
        Produto.metadata.create_all(engine)
        Historico.metadata.create_all(engine)

    else:
        engine = get_database_engine()
        Produto.metadata.create_all(engine)
        Historico.metadata.create_all(engine)