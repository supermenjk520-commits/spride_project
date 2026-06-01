import scrapy
from scrapy import cmdline
from scrapy.http import HtmlResponse

class Top250Spider(scrapy.Spider):
    name = "top250"
    # allowed_domains = ["movie.douban.com"]
    start_urls = ["https://movie.douban.com/top250"]

    def parse(self, response:HtmlResponse,**kwargs):
        li_list = response.xpath('//ol[@class="grid_view"]/li')
        for li in li_list:
            title = li.xpath('.//div[@class="hd"]/a/span[1]/text()').get()
            url = li.xpath('.//div[@class="hd"]/a/@href').get()
            score = li.xpath('.//span[@class="rating_num"]/text()').get()

            yield {
                'type_':'text',
                'title':title,
                'url':url,
                'score':score
            }
            yield scrapy.Request(url,callback=self.parse_detail,cb_kwargs={'title':title})
        # 获取多页数据
        if response.xpath('//span[@class="next"]/a/@href"]'):
            next_url = response.urljoin(response.xpath('//span[@class="next"]/a/@href"]').extract_first())
            yield scrapy.Request(next_url,callback=self.parse)
        else:
            print('爬虫结束...')
    def parse_detail(self,response:HtmlResponse,title):
        yield {
            'type_':'img',
            'title':title + '.jpg',
            'img_content':response.body,
        }

if __name__ == "__main__":
    cmdline.execute("scrapy crawl top250 ".split())
