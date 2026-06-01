import scrapy
from scrapy import cmdline
from scrapy.http import HtmlResponse

class SogouResponseSpider(scrapy.Spider):
    name = "sogou_response"
    allowed_domains = ["www.sogou.com"]
    start_urls = ["https://www.sogou.com"]

    def parse(self, response:HtmlResponse,**kwargs):
        print('响应状态码：',response.status)
        print('二进制数据：',response.body)
        print('文本数据:',response.text)
        print('请求对象中的url:',response.request.url)
        print('响应对象中的url:',response.url)
        print('请求方法：',response.request.method)
        print('请求头信息：',response.request.headers)
        print('响应头信息：',response.headers)

if __name__ == '__main__':
    # --nolog 不显示日志信息
    cmdline.execute('scrapy crawl sogou_response --nolog'.split())
    '''
    基于输出发现scrapy框架的默认UA信息在某些网站中不可用
        # DEFAULT REQUEST HEADERS ={
            'Accept': 'text/html,application/xhtml+xml,application/xml;g=0.9,*/*;9=0.8'
            "Accept-Language':'en'}
        # 在settings中配置UA信息
            DEFAULT_REQUEST_HEADERS = {
       "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    }
    '''
