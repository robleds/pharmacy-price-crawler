# -*- coding: utf-8 -*-
import scrapy


class FarmadeliverySpider(scrapy.Spider):
    name = 'farmadelivery'
    #Changed, old version: allowed_domains = ['https://www.farmadelivery.com.br/']
    allowed_domains = ['www.farmadelivery.com.br']
    start_urls = ['https://www.farmadelivery.com.br/']

    destart_urls = ['https://www.farmadelivery.com.br/']

    def parse(self, response):
        links = response.xpath('//ul[@id="nav"]/li/a/@href').extract()
        for link in links:
            yield scrapy.Request(url=link, callback=self.parse_category)

    def parse_category(self, response):
        links_products = response.xpath('//div[@class="category-products"]/ul/li/a/@href').extract()
        for link in links_products:
            yield scrapy.Request(url=link, callback=self.parse_product)

        #Changed, old version: if response.xpath('//a[@class="next i-next"]/@href').extract_first():
            #Changed, old version: next_link = response.xpath('//a[@class="next i-next"]/@href').extract_first()
        next_link = response.xpath('//div[@class="toolbar-bottom"]//a[@class="next i-next"]/@href').extract_first()
        if next_link is not None:
            yield scrapy.Request(url=next_link, callback=self.parse_category)

    def parse_product(self, response):
        title = response.xpath('//title/text()').extract_first()
        code = response.xpath(
            '//*[@id="product-attribute-specs-table"]/tbody/tr[@class="sku"]/td/text()').extract_first()

        ms_record = response.xpath(
            '//*[@id="product-attribute-specs-table"]/tbody/tr[@class="nr_ministerio_da_saude"]/td/text()'
        ).extract_first()

        url_product = response.url
        description = ''.join(response.xpath('//div[@class="std"]/text()').extract()).replace('\n', '')
        home_site = "https://www.farmadelivery.com.br"
        url_image = response.xpath(
            #Changed, old version: '//*[@id="product_addtocart_form"]//div[contains(@class, "img")]//img/@src').extract_first()
            '//*[@id="product_addtocart_form"]//div[contains(@class, "img")]//div[@class="container-productimage"]//img/@src').extract_first()
        category = ' / '.join(response.xpath('//div[@class="breadcrumbs"]//li[contains(@class, "category")]/a/text()').extract())

        #Changed, old version: if: response.xpath('//div[@class="price-box"]/p[@class="old-price"]//span[contains(@id, "old-price")]/text()'):
        try:
            #Changed, old version: price = float(response.xpath('//div[@class="price-box"]/p[@class="old-price"]//span[contains(@id, "old-price")]/text()').extract_first().replace("R$", '').replace("\n", '').replace(",", "."))
            path = '//div[@class="box-comprar"]//div[@class="price-box"]/p[@class="old-price"]//span[contains(@id, "old-price")]/text()'
            price = float(response.xpath(path).extract_first().replace("R$", '').replace("\n", '').replace(",", "."))
            #Changed, old version: price_promo = float(response.xpath('//div[@class="price-box"]/p[@class="special-price"]//span[contains(@id, "product-price")]/text()').extract_first().replace("R$", '').replace("\n", '').replace(",", "."))
            path = '//div[@class="box-comprar"]//div[@class="price-box"]/p[@class="special-price"]//span[contains(@id, "product-price")]/text()'
            price_promo = float(response.xpath(path).extract_first().replace("R$", '').replace("\n", '').replace(",", "."))
        #Changed, old version: else:
        except Exception:
            #Changed, old version: price_promo = 0.0
            price_promo = None
            #Changed, old version: price = float(response.xpath('//div[@class="price-box"]/span/span/text()').extract_first().replace("R$", "").replace(",", "."))
            path = '//div[@class="box-comprar"]//div[@class="price-box"]//span[contains(@id, "product-price")]//span[@class="price"]/text()'
            price = float(response.xpath(path).extract_first().replace("R$", '').replace("\n", '').replace(",", "."))

        yield {
            "title": title,
            "code": code,
            "ms_record": ms_record,
            "url_product": url_product,
            "description": description,
            "home_site": home_site,
            "url_image": url_image,
            "category": category,
            "price": price,
            "price_promo": price_promo
        }
