const axios = require('axios');

const headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
};

// 辅助函数：将对象转为 URLSearchParams
function toFormData(obj) {
    const params = new URLSearchParams();
    for (const key in obj) {
        params.append(key, obj[key]);
    }
    return params;
}

const url = 'http://www.cninfo.com.cn/new/disclosure';

const data = {
    "column": "szse_latest",
    "pageNum": "2",
    "pageSize": "30",
    "sortName": "",
    "sortType": "",
    "clusterFlag": "true"
};

axios.post(url, toFormData(data), {headers})
    .then(response => {
        // replacer	null	不筛选/转换任何属性(包含全部)
        console.log(JSON.stringify(response.data, null, 4));
    })
    .catch(error => {
        console.error('Error:', error);
    });
