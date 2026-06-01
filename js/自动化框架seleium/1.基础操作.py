from selenium import webdriver  # 用于创建web对象
from selenium.webdriver.support.ui import WebDriverWait # 等待页面响应
from selenium.webdriver.common.by import By  # 用于XPATH定位元素
from selenium.webdriver.chrome.options import Options  # 浏览器自定义配置

# options  配置浏览器
chrome_options = Options()

'''
# 添加无页面模式
chrome_options.add_argument('--headless=new')
# 修改窗口大小
chrome_options.add_argument('--window-size=600,600')
# 禁用图片加载
chrome_options.add_argument('--disable-images')
# 禁用自动化提示条
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
# 禁用blink渲染引擎的自动化特征
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
# 保留用户登录状态
# 路径一定要是绝对路径
user_data_dir = r'D:'
chrome_options.add_argument(f'--user-data-dir={user_data_dir}')
'''


# 创建浏览器对象
web = webdriver.Chrome()

web.get('https://www.baidu.com')
web.maximize_window()
input()