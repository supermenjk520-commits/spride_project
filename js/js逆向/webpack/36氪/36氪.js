
var js_encrypt = require("jsencrypt")

window = global;
navigator = {
    appName:'Netscape'
}
require("./36氪案例加载器")
i = "MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCeiLxP4ZavN8qhI+x+whAiFpGWpY9y1AHSQC86qEMBVnmqC8vdZAfxxuQWeQaeMWG07lXhXegTjZ5wn9pHnjg15wbjRGSTfwuZxSFW6sS3GYlrg40ckqAagzIjkE+5OLPsdjVYQyhLfKxj/79oOfjl/lV3rQnk/SSczHW0PEyUbQIDAQAB"

function get_num(e){
    var t = window.loader(490)
    r = new t.JSEncrypt;
    r.setPublicKey(i);
    var a = r.encrypt(e);
    return a
}


// console.log(get_num('1350000000'))

/*
    基于第一个案例，发现整个的webpack的实参是空的
    利用webpackJsonp完成的多模块加载
    找调用的函数：n(key）/n(索引）
    基于调用的函数n中的属性m完成模块定位
 */