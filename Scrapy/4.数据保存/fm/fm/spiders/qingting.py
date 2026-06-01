import scrapy
from scrapy import cmdline
from scrapy.http import HtmlResponse

class QingtingSpider(scrapy.Spider):
    name = "qingting"
    allowed_domains = ["m.qingting.fm"]
    start_urls = ["https://m.qingting.fm/rank/"]

    def parse(self, response,**kwargs):

        rank_list = response.xpath('//div[@class="rank-list"]/a')
        for i in rank_list:
            # rank_number = i.xpath('./div[@class="badge"]/text()').get()
            # rank_title = i.xpath('.//div[@class="title"]/text()').get()
            # rank_desc = i.xpath('.//div[@class="desc"]/text()').get()
            # rank_cover = i.xpath('.//img[@class="cover"]/@src').get()
            # print(rank_number,rank_title,rank_desc,rank_cover)

            # rank_number = i.xpath('./div[@class="badge"]/text()').extract()[0]
            # rank_title = i.xpath('.//div[@class="title"]/text()').extract()[0]
            # rank_desc = i.xpath('.//div[@class="desc"]/text()').extract()[0]
            # rank_cover = i.xpath('.//img[@class="cover"]/@src').extract()[0]
            # print(rank_number,rank_title,rank_desc,rank_cover)

            rank_number = i.xpath('./div[@class="badge"]/text()').extract_first()
            rank_title = i.xpath('.//div[@class="title"]/text()').extract_first()
            rank_desc = i.xpath('.//div[@class="desc"]/text()').extract_first()
            rank_cover = i.xpath('.//img[@class="cover"]/@src').extract_first()
            # print(rank_number,rank_title,rank_desc,rank_cover)

            # 保存数据将数据转为字典格式
            item ={
                'rank_number':rank_number,
                'rank_title':rank_title,
                'rank_desc':rank_desc,
                'rank_cover':rank_cover
            }

            # 通过管道将数据保存 (yield)上传数据到数据库
            '''
            ITEM_PIPELINES = {
               "fm.pipelines.FmPipeline": 300, # 权重越大越后面执行}
            '''

            yield item

if __name__ == '__main__':
    cmdline.execute('scrapy crawl qingting --nolog'.split())