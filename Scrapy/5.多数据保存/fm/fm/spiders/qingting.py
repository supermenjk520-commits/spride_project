import scrapy
from scrapy import cmdline
from scrapy.http import HtmlResponse

class QingtingSpider(scrapy.Spider):
    name = "qingting"
    # allowed_domains = ["m.qingting.fm"]
    start_urls = ["https://m.qingting.fm/rank/"]

    def parse(self, response:HtmlResponse,**kwargs):
        rank_list = response.xpath('//div[@class="rank-list"]/a')
        for i in rank_list:
            rank_number = i.xpath('./div[@class="badge"]/text()').extract_first()
            rank_title = i.xpath('.//div[@class="title"]/text()').extract_first()
            rank_desc = i.xpath('.//div[@class="desc"]/text()').extract_first()
            rank_url = i.xpath('.//img[@class="cover"]/@src').extract_first()

            # 保存数据位字典类型
            item_data_text = {
                'type_':'text',
                'rank_number':rank_number,
                'rank_title':rank_title,
                'rank_desc':rank_desc,
                'rank_url':rank_url
            }

            # 通过引擎提交给管道
            yield item_data_text

            # 在parse文件中创建一个新的引擎并提交给管道
            # callback 回调函数 用来
            yield scrapy.Request(rank_url,callback=self.parse_img,cb_kwargs={'img_name':rank_title})

    def parse_img(self,response:HtmlResponse,img_name):
        item_data_content = {
            'type_':'content',
            'img_name':img_name + '.jpg',
            'img_content':response.body  # 获取二进制数据
        }
        yield item_data_content

if __name__ == '__main__':
    cmdline.execute('scrapy crawl qingting --nolog'.split())