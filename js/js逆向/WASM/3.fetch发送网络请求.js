// fetch需要指定node版本在18以上才能执行
fetch('https://careers.tencent.com/tencentcareer/api/post/Query?timestamp=1760873114793&countryId=&cityId=&bgIds=&productId=&categoryId=&parentCategoryId=&attrId=1&keyword=&pageIndex=1&pageSize=10&language=zh-cn&area=cn')
  .then(response => response.text())  // 获取响应文本的 Promise
  .then(text => console.log(text))    // 打印实际的文本内容
  .catch(error => console.error('错误:', error));
