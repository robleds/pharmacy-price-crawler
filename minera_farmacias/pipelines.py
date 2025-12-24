# -*- coding: utf-8 -*-

# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://doc.scrapy.org/en/latest/topics/item-pipeline.html
import datetime
from minera_farmacias.core.models import Produto, Historico


class MineraFarmaciasPipeline(object):
    def process_item(self, item, spider):
        return item

class GeneralPipeline(object):
    def __init__(self):
        self.timestamp = datetime.datetime.now(datetime.timezone.utc)

    def process_item(self, item, spider):
        print("Chegou no pipeline")
        defaults = [
            'code', 'category', 'ms_record', 'url_product', 'title',
            'description', 'home_site', 'url_image', 'price', 'price_promo'
            ]

        for key in defaults:
            try:
                item[key] = item[key]
            except:
                item[key] = None

        p = Produto(codigo=item['code'],
                    data=self.timestamp,
                    categoria=item['category'],
                    registro=item['ms_record'],
                    url=item['url_product'],
                    titulo=item['title'],
                    descricao=item['description'],
                    origem=item['home_site'],
                    imagem=item['url_image'], )

        h = Historico(codigo=item['code'],
                      data=self.timestamp,
                      preco=item['price'],
                      preco_especial=item['price_promo'], )

        try:
            p.save(spider=spider)
        except Exception as e:
            spider.log(str(e))
            spider.log('Produto já existe no banco de dados.')

        h.save(spider=spider)

        return item