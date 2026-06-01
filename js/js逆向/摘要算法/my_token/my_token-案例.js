const crypto_js = require("crypto-js")

function md5Encrypt(str){
    return crypto_js.MD5(str).toString()
}


function get_prams(){
    var r = Date.now().toString()
    e = md5Encrypt(r + "9527" + r.substr(0, 6))
    return {
        "code":e,
        "time":r
    }
}

console.log(get_prams());