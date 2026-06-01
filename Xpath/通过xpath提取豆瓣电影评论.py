from lxml import etree
import requests

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
    "Referer": "https://movie.douban.com/",
    "DNT": "1",
}
def get_move_text(url):
    try:
        # 使用session保持连接
        session = requests.Session()
        req = session.get(url, headers=headers, timeout=10)

        # 检查状态码
        if req.status_code != 200:
            print(f"请求失败，状态码: {req.status_code}")
            return

        print(f"响应URL: {req.url}")
        print(f"响应头: {req.headers}")

        # 获取html对象
        html = etree.HTML(req.text)

        # 尝试查找评论元素
        # 检查是否被重定向到验证页面
        loading_divs = html.xpath('//div[@class="loading"]')
        if loading_divs:
            print("检测到验证页面，需要通过浏览器访问或使用Selenium")
            return

        # 查找评论容器
        comment_section = html.xpath('//*[@id="comments"]')
        if not comment_section:
            print("未找到评论容器，可能是页面结构已更改")
            # 打印一些调试信息
            print("页面标题:", html.xpath('//title/text()'))
            return

        # 查找评论者名称
        names = html.xpath('//span[contains(@class,"comment-info")]/a/text()')
        print(f"找到评论者名称: {names}")

        # 查找评论内容
        texts = html.xpath('//span[@class="short"]/text()')
        print(f"找到评论内容: {texts}")

        # 也可以尝试其他可能的XPath
        alternative_texts = html.xpath('//div[contains(@class,"comment-item")]//p[@class=""]/text()')
        print(f"备用评论内容: {alternative_texts}")

    except requests.RequestException as e:
        print(f"请求异常: {e}")
    except Exception as e:
        print(f"其他异常: {e}")




if __name__  == '__main__':
    url = 'https://movie.douban.com/subject/1292052/comments?status=P'
    get_move_text(url)