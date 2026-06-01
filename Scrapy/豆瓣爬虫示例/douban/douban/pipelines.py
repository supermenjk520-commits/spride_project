# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import pymysql
import os
class DoubanPipeline:
    db = pymysql.connect(host='localhost',user='root',password='root',db='py_spider')
    cursor = db.cursor()
    def process_item(self, item, spider):
        if spider.name == 'top250':
            type_ = item.get('type_')
            if type_ == 'text':
                # 创建表格
                create_table = '''
                create table if not exists top250(
                    id int not null auto_increment,
                    title varchar(255),
                    img_url varchar(255),
                    score varchar(255)
                );
                '''
                self.cursor.execute(create_table)
                # 插入数据
                insert_data = '''
                    insert into top250(title, img_url,score) values (%s, %s, %s)
                '''
                params =(
                    item.get('title'),
                    item.get('url'),
                    item.get('score')
                )
                self.cursor.execute(insert_data,params)
                self.db.commit()
                self.cursor.close()

            elif type_ == 'img':
                download = os.getcwd() + '/download_img/'
                if not os.path.exists(download):
                    os.makedirs(download)
                img_name = item.get('title')
                img_content = item.get('img_content')
                with open(download + img_name,'wb') as f:
                    f.write(img_content)
                    print('图片保存成功：',img_name)
            else:
                print('未知错误：', item)


        return item