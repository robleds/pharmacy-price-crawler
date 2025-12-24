# -*- coding: utf-8 -*-
import scrapy


class UltrafarmaSpider(scrapy.Spider):
    name = 'ultrafarma'
    # allowed_domains = ['https://www.onofre.com.br/']
    start_urls = ['https://www.ultrafarma.com.br/']

    def parse(self, response):
        links = response.xpath('//ul[@class="menu-pai"]/li/a/@href').extract()
        for link in links:
            yield scrapy.Request(url=link, callback=self.parse_item_menu)

    def parse_item_menu(self, response):
        xpath = '//div[@class="conj_prod_categorias"]/div/a[@class="nome_produtos_vitrine"]/@href'
        links = response.xpath(xpath).extract()
        for link in links:
            yield scrapy.Request(url=link, callback=self.parse_product)

        current_link = int(response.xpath('//ul[@class="paginacao"]/li/a[@class="ativo"]/text()').extract_first())
        next_link = response.xpath('//ul[@class="paginacao"]/li/a[contains(text(),"' + str(current_link + 1) + '")]/@href').extract_first()
        if next_link is not None:
            yield scrapy.Request(url=next_link, callback=self.parse_item_menu)

    def parse_product(self, response):
        title = response.xpath('//h1[@class="div_nomes_produtos"]/text()').extract_first()

        code = response.xpath('string(//div[contains(text(), "Código do produto:")]/text())').extract_first()
        code = code.replace('Código do produto:', '').strip()

        ms_record = response.xpath('string(//div[contains(text(), "Registro MS:")]/text())').extract_first()
        ms_record = ms_record.replace('Registro MS:', '').strip()

        xpath = '//li[@class="div-det-info"]/*/text()'
        description = response.xpath(xpath).extract()
        description = ' '.join([x.strip() for x in description])
        description = description.replace("\n", "")
        description = description.replace("\r", "")
        description = description.replace("\t", "")
        description = description.replace("\xa0", "")
        description = description.replace("Ler mais", "")
        description = description.strip()

        url_image = response.xpath('string(//img[@id="imagem-grande"]/@src)').extract_first()

        price = response.xpath('string(//div[@class="preco-de-deta"]/text())').extract_first()
        price = price.replace('R$', '').strip()
        price = price.replace('.', '').replace(',', '.')
        price = float(price) if price else 0.0
        price_promo = response.xpath('string(//div[@class="preco-por-deta"]/text())').extract_first()
        price_promo = price_promo.replace('R$', '').strip()
        price_promo = price_promo.replace('.', '').replace(',', '.')
        price_promo = float(price_promo)

        if price == 0.0:
            price = price_promo
            price_promo = 0.0

        yield {
            "title": title,
            "code": code,
            "ms_record": ms_record,
            "url_product": response.url,
            "description": description,
            "home_site": 'https://www.ultrafarma.com.br/',
            "url_image": url_image,
            # "category": category,
            "price": price,
            "price_promo": price_promo
        }
