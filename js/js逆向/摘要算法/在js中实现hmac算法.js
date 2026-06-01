const crypto_js = require("crypto-js")

function hmacEncrypt(str, key){
    md5_obj = crypto_js.HmacMD5(str, key).toString()
    console.log(md5_obj, md5_obj.length)

    sha1_obj = crypto_js.HmacSHA1(str, key).toString()
    console.log(sha1_obj, sha1_obj.length)

    sha224_obj = crypto_js.HmacSHA224(str, key).toString()
    console.log(sha224_obj, sha224_obj.length)

    sha256_obj = crypto_js.HmacSHA256(str, key).toString()
    console.log(sha256_obj, sha256_obj.length)

    sha384_obj = crypto_js.HmacSHA384(str, key).toString()
    console.log(sha384_obj, sha384_obj.length)

    sha512_obj = crypto_js.HmacSHA512(str, key).toString()
    console.log(sha512_obj, sha512_obj.length)

}

const text = '1234'
const key = '1'

hmacEncrypt(text, key)