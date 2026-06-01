# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import pymongo
import os
class FmPipeline:
    mongo_client = pymongo.MongoClient()
    db = mongo_client['py_spiders']['fm_data_scrapy']
    def process_item(self, item, spider):
        if spider.name == 'qingting':
            type_ = item.get('type_')
            if type_ == 'text':
                self.db.insert_one(item)
                print('数据保存成功:',item.get('rank_title'))
            elif type_ == 'content':
                # 图片保存路径
                imgdir = os.getcwd() + '/download_img/'
                if not os.path.exists(imgdir):
                    os.makedirs(imgdir)

                imgname = item.get('img_name')
                imgcontent = item.get('img_content')

                with open(imgdir + imgname, 'wb') as f:
                    f.write(imgcontent)
                    print('图片保存成功：',imgname)
            else:
                print('数据保存失败：',item)
        return item
