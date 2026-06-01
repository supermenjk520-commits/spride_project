const crypto_js = require("crypto-js")

var secret_key = '12345678'
var iv = '12345678'
var text = 'hello word!'


//加密函数
function des_encrypt(){
    var key = crypto_js.enc.Utf8.parse(secret_key)
    var iv = crypto_js.enc.Utf8.parse(iv)
    var encrypt_text = crypto_js.enc.Utf8.parse(text)

    var encrypted = crypto_js.DES.encrypt(encrypt_text,key,{
        iv:iv,
        mode:crypto_js.mode.CBC,
        padding:crypto_js.pad.Pkcs7 // 填充方式
    })
    return encrypted.toString()
}


//解密函数
function des_decrypt(){
    var key = crypto_js.enc.Utf8.parse(secret_key)
    var iv = crypto_js.enc.Utf8.parse(iv)
    var decrypt_text = des_encrypt()

    var decrypted = crypto_js.DES.decrypt(decrypt_text,key,{
        iv:iv,
        mode:crypto_js.mode.CBC,
        padding:crypto_js.pad.Pkcs7 // 填充方式
    })
    return decrypted.toString(crypto_js.enc.Utf8)
}

console.log(des_encrypt())
console.log('解密后的：',des_decrypt())