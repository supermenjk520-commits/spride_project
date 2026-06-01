const crypto_js = require('crypto-js')
function aes_encrypt(text,key,iv){
    var key = crypto_js.enc.Utf8.parse(key)
    var iv = crypto_js.enc.Utf8.parse(iv)

    var encrypted = crypto_js.AES.encrypt(text,key,{
        iv:iv,
        mode:crypto_js.mode.CBC,
        padding:crypto_js.pad.Pkcs7 // 填充方式
    })
    return encrypted.toString()
}
function aes_decrypt(text,key,iv){
    var key = crypto_js.enc.Utf8.parse(key)
    var iv = crypto_js.enc.Utf8.parse(iv)

    var decrypted = crypto_js.AES.decrypt(text,key,{
        iv:iv,
        mode:crypto_js.mode.CBC,
        padding:crypto_js.pad.Pkcs7 // 填充方式
    })
    // 返回utf8字符串
    return decrypted.toString(crypto_js.enc.Utf8)

}
var key = '12345678'
var iv = '12345678'
var text = 'hello world!'
console.log(aes_encrypt(text,key,iv))
const encrypt_text = aes_encrypt(text,key,iv)
console.log('解密结果：',aes_decrypt(encrypt_text,key,iv))