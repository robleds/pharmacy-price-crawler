from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import sessionmaker
from sqlalchemy import (Column, String, Integer, Sequence, DateTime, Float,
                        UniqueConstraint)

from minera_farmacias.core.engine import get_database_engine
print("Chegou no model")


@as_declarative()
class Model(object):
    id = Column(Integer, Sequence('id_seq'), primary_key=True)

    @declared_attr
    def __tablename__(cls):
        return "%s" % (cls.__name__.lower())

    @classmethod
    def create(cls, **kwargs):
        # cls.save()
        return cls(**kwargs)

    def save(self, *args, **kwargs):
        try:
            spider = kwargs['spider'].name
        except:
            spider = None
        engine = get_database_engine(spider=spider)
        Session = sessionmaker(bind=engine)
        session = Session()

        session.add(self)
        session.commit()


class Produto(Model):
    codigo = Column(String(200), name='codproduto', nullable=False, unique=True)
    data = Column(DateTime, name='timestamp')
    categoria = Column(String(200), name='categoria')
    registro = Column(String(200), name='registroms', nullable=True)
    url = Column(String(200), name='urlproduto')
    titulo = Column(String(200), name='titulo')
    descricao = Column(String(1000), name='descricao')
    imagem = Column(String(200), name='urlimagem')
    origem = Column(String(200), name='siteorigem')

    __table_args__ = (
        UniqueConstraint('registroms', 'siteorigem'),
    )


class Historico(Model):
    codigo = Column(String(200), name='codproduto', nullable=False)
    data = Column(DateTime, name='timestamp')
    preco = Column(Float, name='preco')
    preco_especial = Column(Float, name='precoespecial')