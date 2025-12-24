# -*- coding: utf-8 -*-
import scrapy
import json


class PachecoSpider(scrapy.Spider):
    name = 'pacheco'
    # allowed_domains = ['https://www.onofre.com.br/']
    # site categories urls
    start_urls = [
        'https://www.drogariaspacheco.com.br/medicamentos',  # Products found: 9507
        'https://www.drogariaspacheco.com.br/dermocosmeticos',  # Products found: 1502
        'https://www.drogariaspacheco.com.br/higiene',  # Products found: 4087
        'https://www.drogariaspacheco.com.br/bebe-e-mamae',  # Products found: 5264
        'https://www.drogariaspacheco.com.br/testes-e-ortopedia', #~'https://www.drogariaspacheco.com.br/ortopedia',  # Products found: 1420
        'https://www.drogariaspacheco.com.br/estetica',  # Products found: 3773
        'https://www.drogariaspacheco.com.br/nutricao-e-alimentos',  # Products found: 897
        'https://www.drogariaspacheco.com.br/perfumaria',  # Products found: 1897
        'https://www.drogariaspacheco.com.br/maquiagem',  # Products found: 1078
    ]

    # load the category page and extract urls of subcategories
    def parse(self, response):

        url_splited = response.url.split('/')[3]
        navigation_bar = response.xpath('//div[contains(@class, "search-single-navigator")]')
        categories_urls = navigation_bar.xpath('//h4[contains(@class, "' + url_splited + ' even")]/a/@href').extract()

        for category_url in categories_urls:
            if '?PS' in category_url:
                category_url = category_url.split('?PS')[0]
            yield scrapy.Request(url=category_url, callback=self.list_products)

    # load page from subcategory and extract page url
    def list_products(self, response):

        script = response.xpath('//script[contains(text(), "partialSearchUrl")]/text()').extract_first()
        code = script.split("'")
        pagination = 'https://www.drogariaspacheco.com.br/buscapagina?' + code[1].split('?')[
            1] + 'sl=cbf1ff71-7d10-4ab0-8b10-8f46a655f2a4&cc=20&sm=0&PageNumber=1'
        yield scrapy.Request(url=pagination, callback=self.pagination_urls)

    # loads the product list and extracts the URL of each product.
    def pagination_urls(self, response):

        if response.xpath('//a[contains(@class, "productPrateleira")]/@href'):
            products_urls = response.xpath('//a[contains(@class, "productPrateleira")]/@href').extract()
            for product_url in products_urls:
                yield scrapy.Request(url=product_url, callback=self.product_json)
        else:
            products_urls = False

        if not products_urls == False:
            page = int(response.url.split('PageNumber=')[1]) + 1
            url = response.url.split('PageNumber=')[0]
            yield scrapy.Request(url=url + 'PageNumber=' + str(page), callback=self.pagination_urls)

    def product_json(self, response):
        code = response.xpath('//meta[@itemprop="productID"]/@content').extract_first()
        json_link = 'https://www.drogariaspacheco.com.br/api/catalog_system/pub/products/search?fq=productId:' + code
        request = scrapy.Request(url=json_link, callback=self.product_send_data)
        request.meta['link_original'] = response.url
        yield request

    def product_send_data(self, response):
        json_response = json.loads(response.body_as_unicode())
        try:
            json_response = json_response[0]['Registro MS'][0]
        except:
            json_response = None
        request = scrapy.Request(url=response.meta['link_original'], callback=self.product_detail)
        request.meta['Registro MS'] = json_response
        yield request

    # load the product page and extract the necessary information.
    @staticmethod
    def product_detail(response):
        print("####################################")
        print("response:", response)
        title = response.xpath('//title/text()').extract_first().replace(' - Drogarias Pacheco', '')
        code = response.xpath('//meta[@itemprop="productID"]/@content').extract_first()
        print("####################################")
        print("code:", code)
        category = ' / '.join(response.xpath('//div[@class="bread-crumb"]/ul/li/a/text()').extract())
        print("####################################")
        print("category:", category)
        ms_record = response.meta['Registro MS']
        print("####################################")
        print("ms_record:", ms_record)
        description = ' '.join(response.xpath('//div[@class="productDescription"]/text()').extract())
        print("####################################")
        print("code:", code)
        url_image = response.xpath('//*img[@class="image-main"]/@src').extract_first()
        home_site = response.url.split('/')[2]
        # logic to prices
        if not response.xpath('//strong[@class="skuBestPrice"]/text()'):

            if response.xpath('//div[contains(@class, "preco")]/em/strong/text()'):

                if response.xpath('//div[contains(@class, "preco")]/em[@class="valor-por"]/strong/text()'):
                    try:
                        price_promo = response.xpath('//div[contains(@class, "preco")]/em/strong/text()')[
                            1].extract().replace('R$ ', '')
                        price_promo = float(price_promo.replace('.', '').replace(',', '.'))
                    except:
                        price_promo = 0.0
                    try:
                        price = response.xpath('//div[contains(@class, "preco")]/em/strong/text()')[0].extract().replace(
                            'R$ ', '')
                        price = float(price.replace('.', '').replace(',', '.'))
                    except:
                        price = 0.0
                else:
                    price_promo = 0.0
                    price = response.xpath(
                        '//div[contains(@class, "preco")]/em[@class="valor-por"]/strong/text()').extract_first().replace(
                        'R$ ', '')
                    price = float(price.replace('.', '').replace(',', '.'))
            else:
                price_promo = 0.0
                price = 0.0
        else:
            try:
                price_promo = response.xpath('//strong[@class="skuBestPrice"]/text()').extract_first().replace('R$ ', '')
                price_promo = float(price_promo.replace('.', '').replace(',', '.'))
            except:
                price_promo = 0.0
            try:
                price = response.xpath('//strong[@class="skuListPrice"]/text()').extract_first().replace('R$ ', '')
                price = float(price.replace('.', '').replace(',', '.'))
            except:
                price = 0.0
        if price == 0.0:
            price = price_promo
            price_promo = 0.0

        yield {
            'title': title, #put_space.put_space(title),
            'code': code,
            'category': category,
            'ms_record': re.sub('[^A-Za-z0-9]+', '', str(ms_record)) if ms_record else None,
            'price': price,
            'price_promo': price_promo,
            'url_product': response.url,
            'description': description,
            'url_image': url_image,
            'home_site': home_site,
        }
