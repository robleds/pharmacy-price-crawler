# -*- coding: utf-8 -*-
import scrapy


class DrogasilSpider(scrapy.Spider):
    name = 'drogasil'
    # allowed_domains = ['https://www.drogasil.com.br']
    start_urls = ['https://www.drogasil.com.br/todas-as-categorias']

    def parse(self, response):
        menu = response.xpath('//ul[@class="allcategory"]/li/a')
        for item in menu:
            menu_link = item.xpath('./@href').extract_first()
            yield scrapy.Request(url=menu_link, callback=self.parse_menu)

    def parse_menu(self, response):
        products = response.xpath('//li[@class="item"]')
        for item in products:
            link_product = item.xpath('./div/a/@href').extract_first()
            yield scrapy.Request(url=link_product, callback=self.parse_product)

        if response.xpath('//a[@title="Próximo"]/@href'):
            next_url = response.xpath('//a[@title="Próximo"]/@href').extract_first()
            yield scrapy.Request(url=next_url, callback=self.parse_menu)

    def parse_product(self, response):
        title = response.xpath('//title/text()').extract_first()

        xpath = '//th[text()="Código do Produto"]/following-sibling::td/text()'
        code = response.xpath(xpath).extract_first()

        xpath = '//th[text()="Registro MS"]/following-sibling::td/text()'
        ms_registry = response.xpath(xpath).extract_first()

        xpath = '//h2[text()="Descrição do Produto"]/following-sibling::div/text()'
        description = response.xpath(xpath).extract_first()

        xpath = '//img[@id="image-main"]/@src'
        image = response.xpath(xpath).extract_first()

        try:
            xpath = '//div[@class="price-info"]//*/span[text()="Preço Normal:"]/' \
                    'following-sibling::span[contains(@id, "old")]/text()'
            price = response.xpath(xpath).extract()[-1].strip()
            xpath = '//div[@class="price-info"]//*/meta[@property="price"]/@content'
            price_promo = response.xpath(xpath).extract_first()

        except IndexError:
            xpath = '//div[@class="price-info"]//*/meta[@property="price"]/@content'
            price = response.xpath(xpath).extract_first()
            price_promo = None

        try:
            price = float(price.replace('.', '').replace(',', '.').strip())
            price_promo = float(price_promo.replace('.', '').replace(',', '.').strip())
        except:
            pass

        yield {
            # 'category': category,
            'title': title,
            'code': code,
            'ms_registry': ms_registry,
            'url_product': response.url,
            'description': description,
            'home_site': 'https://www.drogasil.com.br',
            'url_image': image,
            'price': price,
            'price_promo': price_promo
        }
