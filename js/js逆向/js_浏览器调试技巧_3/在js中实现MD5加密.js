
const crypto_js = require("crypto-js")

function md5Encrypt(str){
    return crypto_js.MD5(str).toString()
}

console.log(md5Encrypt("123"));

