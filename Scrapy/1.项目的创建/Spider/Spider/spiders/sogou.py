import scrapy
from scrapy import cmdline

class SogouSpider(scrapy.Spider):
    name = "sogou"
    # allowed_domains = ["www.sogou.com"]  # 白名单一般直接注释，否则回导致请求资源的时候报错
    start_urls = ["https://www.sogou.com"]

    def parse(self, response,**kwargs):
        pass
if __name__ == '__main__':
    # -- nolog : 不显示日志信息
    cmdline.execute('scrapy crawl sogou'.split())

'''
当spider爬虫模板创建之后，可以直接启动这个工程项目:
    1.使用指令的方式启动爬虫工程(必须保证cmd终端命令行在工程项目根目录之下)
        scrapy crawl <爬虫名称>

    2.使用cmdline启动爬虫工程
        cmdline.execute('scrapy crawl<爬虫名>'.split())
        
    3.爬虫启动之后通过日志发现scrapy默认遵守爬虫君子协议手动关闭爬虫君子协议:在settings.py中设置
        ROBOTSTXT 0BEY= True 将True修改为False
'''