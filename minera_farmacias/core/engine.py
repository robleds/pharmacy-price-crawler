import os
from minera_farmacias.settings import DATABASES
from minera_farmacias.core.exceptions import ImproperlyConfigured


if "default" not in DATABASES.keys():
    raise ImproperlyConfigured("Could not load default database.\n"
                            "Check your project settings")
else:
    args = []
    kwargs = {}
    db = DATABASES["default"]
    if db["ENGINE"]:
        args.append(db["ENGINE"])
    else: 
        raise ImproperlyConfigured(
            "Database configuration must have engine properly configured")

    try:
        if db["NAME"]:
            kwargs['database'] = db["NAME"]
        if db["USER"]:
            kwargs['username'] = db["USER"]
        if db["PASSWORD"]:
            kwargs['password'] = db["PASSWORD"]
        if db["HOST"]:
            kwargs['host'] = db["HOST"]
        if db["PORT"]:
            kwargs['port'] = db["PORT"]
    except:
        pass

    # try:
    #     kwargs['database'] = pider.name
    # except:
    #     pass

# URL = 'sqlite://crawlers.sqlite3'
#from sqlalchemy.engine.url import URL
#db_config = URL(*args, **kwargs)
# print("########################")
# print("db_config:", db_config)
# print("########################")
from scrapy import spiderloader
from scrapy.utils import project

settings = project.get_project_settings()
spider_loader = spiderloader.SpiderLoader.from_settings(settings)
spiders = spider_loader.list()

def get_database_engine(spider=None):
    from sqlalchemy.engine.url import URL
    if spider not in spiders:
        db_config = URL(*args, **kwargs)
    else:
        kwargs['database'] = str(spider) + '.sqlite3'
        db_config = URL(*args, **kwargs)

    from sqlalchemy import create_engine
    return create_engine(db_config)