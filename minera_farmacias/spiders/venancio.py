# # -*- coding: utf-8 -*-
# import json

# import scrapy
# import re


# class VenancioSpider(scrapy.Spider):
#     name = 'venancio'
#     # allowed_domains = ['https://www.drogariavenancio.com.br/']
#     start_urls = ['https://www.drogariavenancio.com.br']
#     contador = 1

#     def parse(self, response):
#         menu = response.xpath('//ul[@class="menu__list menu__list--level-1"]/li')

#         for item in menu:
#             href_menu = item.xpath('./a/@href').extract_first()
#             yield scrapy.Request(url=response.urljoin(href_menu), callback=self.parse_item_menu)
#             break

#     def parse_category(self, response):
#         xpath = '//button[@class="sr_loadMore"]'
#         url = response.url + '?pg={}'.format(self.contador)
#         print('#################')
#         print(url)
#         print('#################')
#         if response.xpath(xpath).extract_first():
#             self.contador += 1
#             yield scrapy.Request(url=url, callback=self.parse_category)
#         else:
#             yield scrapy.Request(url=???, callback=self.parse_product)

#     def parse_product(self, response):
#         title = response.xpath('//h1[@class="div_nomes_produtos"]/text()').extract_first()

#         code = response.xpath('string(//div[contains(text(), "Código do produto:")]/text())').extract_first()
#         code = code.replace('Código do produto:', '').strip()

#         ms_record = response.xpath('//ul[@class="details-bar js-details-content"]/li//div[contains(text(), "Registro MS:")]/text()').extract_first()
#         ms_record = ms_record.replace('Registro MS:', '').strip()

#         xpath = '//li[@class="div-det-info"]/*/text()'
#         description = response.xpath(xpath).extract()
#         description = ' '.join([x.strip() for x in description])
#         description = description.replace("\n", "")
#         description = description.replace("\r", "")
#         description = description.replace("\t", "")
#         description = description.replace("\xa0", "")
#         description = description.replace("Ler mais", "")
#         description = description.strip()

#         url_image = response.xpath('string(//img[@id="imagem-grande"]/@src)').extract_first()

#         price = response.xpath('string(//div[@class="preco-de-deta"]/text())').extract_first()
#         price = price.replace('R$', '').strip()
#         price = price.replace('.', '').replace(',', '.')
#         price = float(price) if price else 0.0
#         price_promo = response.xpath('string(//div[@class="preco-por-deta"]/text())').extract_first()
#         price_promo = price_promo.replace('R$', '').strip()
#         price_promo = price_promo.replace('.', '').replace(',', '.')
#         price_promo = float(price_promo)

#         if price == 0.0:
#             price = price_promo
#             price_promo = 0.0

#         yield {
#             "title": title,
#             "code": code,
#             "ms_record": ms_record,
#             "url_product": response.url,
#             "description": description,
#             "home_site": 'https://www.drogariavenancio.com.br',
#             "url_image": url_image,
#             # "category": category,
#             "price": price,
#             "price_promo": price_promo
#         }
# # -------------------------------

#     def parse_item_menu(self, response):
#         next_page = next(iter(re.findall(r'(?<=\.load\(\')(.*)(?=\')', response.text)))
#         _next = {'next': next_page, 'contador': 2}
#         yield scrapy.Request(url=f'{response.urljoin(next_page)}1', meta=_next, callback=self.parser_products)

#     def parser_products(self, response):
#         links = response.xpath('//div[@class="shelf-product__image"]/a/@href').extract()
#         for link in links:
#             link = link.replace("https://www.drogariavenancio.com.br", "")
#             api = f'https://www.drogariavenancio.com.br/api/catalog_system/pub/products/search/{link}'
#             yield scrapy.Request(url=api, callback=self.final_parse)
#         next_link = f'{response.urljoin(response.meta.get("next"))}{response.meta.get("contador")}'
#         contador = int(response.meta.get("contador")) + 1
#         _next = {'next': response.meta.get("next"), 'contador': contador}
#         if links:
#             yield scrapy.Request(url=next_link, meta=_next, callback=self.parser_products)

#     def final_parse(self, response):
#         jsonresponse = json.loads(response.body_as_unicode())[0]
#         title = jsonresponse.get('productName')
#         code = jsonresponse.get('productId')
#         ms_record = jsonresponse.get('Registro Anvisa')[0] if jsonresponse.get('Registro Anvisa') else None
#         url_product = jsonresponse.get('link')

#         description = jsonresponse.get('Indicações')[0] if jsonresponse.get('Indicações') else None
#         description = description.replace('\n', '')
#         description = description.replace('\r', '')
#         description = description.replace('\t', '')

#         url_image = jsonresponse.get('items')[0] if jsonresponse.get('items') else None
#         url_image = url_image.get('images')[0] if url_image.get('images') else None
#         url_image = url_image.get('imageUrl') if url_image else None

#         price = jsonresponse.get('items')[0] if jsonresponse.get('items') else None
#         price = price.get('sellers')[0] if price.get('sellers') else None
#         price = price.get('commertialOffer') if url_image else None

#         price_promo = price.get('Price')
#         price = price.get('ListPrice')

#         if price == price_promo:
#             price_promo = 0.0

#         yield {
#             "title": title,
#             "code": code,
#             "ms_record": ms_record,
#             "url_product": url_product,
#             "description": description,
#             "home_site": 'https://www.drogariavenancio.com.br/',
#             "url_image": url_image,
#             # "category": category,
#             "price": price,
#             "price_promo": price_promo
#         }
