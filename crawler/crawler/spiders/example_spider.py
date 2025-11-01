import scrapy

class ExampleSpider(scrapy.Spider):
    name = 'example'
    start_urls = ['https://example.org']
    def parse(self, response):
        yield {'title': response.css('title::text').get()}
