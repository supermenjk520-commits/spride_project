# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import pymongo

class FmPipeline:
    # 数据库连接对象设置为类属性
    client = pymongo.MongoClient()
    db = client['py_spiders']['fm_scrapy']
    def process_item(self, item, spider):
        print('爬虫名称：',spider.name)
        self.db.insert_one(item)
        # 接收数据
        print('数据:',item)
        return item
