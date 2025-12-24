# -*- coding: utf-8 -*-
import scrapy


class OnofreSpider(scrapy.Spider):
    name = 'onofre'
    # allowed_domains = ['https://www.onofre.com.br/']
    start_urls = ['https://www.onofre.com.br/']

    def parse(self, response):
        xpath = '//li[@class="header__nav-lvl2__item"]/a/@href'
        for link in response.xpath(xpath).extract():
            yield scrapy.Request(response.urljoin(link), callback=self.parse_link)

    def parse_link(self, response):
        links = response.xpath('//li[@class="showcase-content__item"]/div[@class="product-item"]/a/@href').extract()
        for link in links:
            yield scrapy.Request(response.urljoin(link), callback=self.parse_product)

        current_link = int(response.xpath('//ul[@class="showcase-pagination__list"]/li[@class="showcase-pagination__item active"]/a/text()').extract_first())
        next_link = 'https://www.onofre.com.br' + response.xpath('//ul[@class="showcase-pagination__list"]/li[@class="showcase-pagination__item "]/a[contains(text(),"' + str(current_link + 1) + '")]/@href').extract_first()
        if next_link is not None:
            yield scrapy.Request(url=next_link, callback=self.parse_link)

    def parse_product(self, response):
        title = response.xpath('//h1[@class="product-information__title"]/text()').extract_first()
        code = response.xpath('//span[@itemprop="productID"]/text()').extract_first()
        ms_record = response.xpath('string(//div[@id="product-registration-code"]/text())').extract_first()
        ms_record = ms_record.replace("MS:", "").strip()

        xpath = '//div[@class="product-tabs__content"][1]/*/text()'
        description = response.xpath(xpath).extract()
        description = ' '.join([x.strip() for x in description])
        # print(description)
        description = description.replace("\n", "")
        description = description.replace("\r", "")
        description = description.replace("\t", "")
        description = description.replace("\xa0", "")
        description = description.replace("Ler mais", "")
        description = description.strip()

        url_image = response.xpath('//img[@id="product-img__zoom"]/@src').extract_first()
        price = response.xpath('//div[@class="price-box__old"][1]/strike/text()').extract_first()
        price = price.replace('R$', '').strip()
        price = float(price.replace('.', '').replace(',', '.'))
        price_promo = response.xpath('//span[@class="price-box__value"][1]/text()').extract_first()
        price_promo = price_promo.replace('R$', '').strip()
        price_promo = float(price_promo.replace('.', '').replace(',', '.'))

        if price == price_promo:
            price_promo = 0.0

        yield {
            "title": title,
            "code": code,
            "ms_record": ms_record,
            "url_product": response.url,
            "description": description,
            "home_site": 'https://www.onofre.com.br/',
            "url_image": url_image,
            # "category": category,
            "price": price,
            "price_promo": price_promo
        }

