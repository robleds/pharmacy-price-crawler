# -*- coding: utf-8 -*-
import scrapy


class ConsultaRemediosSpider(scrapy.Spider):
    name = 'consultaremedios'
    # allowed_domains = ['www.consultaremedios.com.br/']
    start_urls = [
        'https://consultaremedios.com.br/categorias',
        'https://consultaremedios.com.br/beleza-e-saude/c'
        ]
    URL = 'https://consultaremedios.com.br'

    def parse(self, response):
        xpath =  '//h4[@class="product-block__title has-presentations"]/a/@href'
        for link in response.xpath(xpath).extract():
            url = self.URL + link
            # print("#############################")
            # print("Parse 1 yield:", link)
            # print("Parse 1 yield:", url)
            # print("#############################")
            yield scrapy.Request(url=url, callback=self.parse_link)

        category = response.xpath('//ul[@class="category-link__list"]/li/a/@href').extract()
        for link in category:
            url = self.URL + link
            # print("#############################")
            # print("Parse 2 yield:", link)
            # print("Parse 2 yield:", url)
            # print("#############################")
            if link is not None:
                yield scrapy.Request(url=url, callback=self.parse)

        category = response.xpath('//div[@class="beauty-category-block"]/a/@href').extract()
        for link in category:
            url = self.URL + link
            # print("#############################")
            # print("Parse 3 yield:", link)
            # print("Parse 2 yield:", url)
            # print("#############################")
            if link is not None:
                yield scrapy.Request(url=url, callback=self.parse)

        next_link = response.xpath('//a[@rel="next"]/@href').extract_first()
        if next_link is not None:
            url = self.URL + link
            # print("#############################")
            # print("Parse 4 yield:", link)
            # print("Parse 4 yield:", url)
            # print("#############################")
            yield scrapy.Request(url=url, callback=self.parse)

    def parse_link(self, response):

        print("##################inicio####################")
        descxpath = '//div[@class="panel-body text-content"]//*/text()'
        description = response.xpath(descxpath).extract()
        description = ' '.join([x.strip() for x in description])
        description = description.replace("\n", " ")
        description = description.replace("\r", " ")
        description = description.replace("\t", " ")
        description = description.replace("\xa0", " ")
        description = description.replace("\u200b", "")
        description = description.replace("Ler mais", "")
        description = description.strip()
        print("Descrição:", description)
        print("###################fim###################")

        xpath = response.xpath('//h2[@class="presentation-offer-info__description"]/a/@href').extract()
        for link in xpath:
            url = self.URL + link
            request = scrapy.Request(url=url, callback=self.parse_product)
            request.meta['description'] = description
            yield request

    def parse_product(self, response):
        title = response.xpath('//h1[@class="product-header__title"]/text()').extract_first()
        print("passou do title")

        code = response.xpath('//h1[@class="product-header__title"]/text()').extract_first()
        print("passou do code")
        ms_record = response.xpath('//div[@class="extra-infos-block"]/h3[contains(text(), "Registro no Ministério da Saúde")]/../p/text()').extract_first()
        print("passou do ms_record")

        description = response.meta['description']
        print("passou do meta description")

        url_image = response.xpath('//figure["product-header__variation-image"]/img/@src').extract_first()
        print("passou do url_image")
        category = response.xpath('//div[@class="extra-infos-block"]/h3[contains(text(), "Categoria do Medicamento")]/../p/a/text()').extract_first()
        print("passou do category")

        print(response.xpath('*//div[@class="product-header__starting-price"]//div[@class="product-block__starting-price-value"]//strong/text()').extract())

        try:
            price = response.xpath('//div[@class="product-header__starting-price"]//div[@class="product-block__starting-price-value"]//strong/text()').extract()[1]
        except:
            price = None
        print("passou do price:", price)
        if price is not None:
            price = float(price.replace('R$', '').replace('.', '').replace(',', '.').strip())
        else:
            price = 0.0
        print("passou do price replace:", price)
        price_promo = response.xpath('//div[@class="product-header__starting-price"]//div[@class="product-block__starting-price-value"][1]//strong/text()').extract_first()
        print("passou do price promo", price_promo)
        if price_promo is not None:
            price_promo = float(price_promo.replace('R$', '').replace('.', '').replace(',', '.').strip())
            print("passou do price replace", price_promo)
        else:
            price_promo = 0.0

        print("price:", price, "price_promo:", price_promo)

        if price == 0.0:
            print("trocou o price zerado")
            price = price_promo

        print("price:", price, "price_promo:", price_promo)

        if price == price_promo:
            print("trocou o price igual")
            price_promo = 0.0

        print("price:", price, "price_promo:", price_promo)

        if price < price_promo:
            print("inverteram os valores")
            price, price_promo = price_promo, price
        
        print("price:", price, "price_promo:", price_promo)

        print("chegou no yield")
        yield {
            "title": title,
            "code": code,
            "ms_record": ms_record,
            "url_product": response.url,
            "description": description,
            "home_site": 'https://consultaremedios.com.br/',
            "url_image": url_image,
            "category": category,
            "price": price,
            "price_promo": price_promo
        }
        print("passou do yield")