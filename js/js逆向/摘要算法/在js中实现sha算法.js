const crypto_js = require("crypto-js")


function shaEncrypt(str){
    sha1_obj = crypto_js.SHA1(str)
    console.log(sha1_obj.toString(),sha1_obj.toString().length)

    sha2_obj = crypto_js.SHA224(str)
    console.log(sha2_obj.toString(),sha2_obj.toString().length)


    sha3_obj = crypto_js.SHA256(str)
    console.log(sha3_obj.toString(),sha3_obj.toString().length)

    sha4_obj = crypto_js.SHA384(str)
    console.log(sha4_obj.toString(),sha4_obj.toString().length)

    sha5_obj = crypto_js.SHA512(str)
    console.log(sha5_obj.toString(),sha5_obj.toString().length)
}
shaEncrypt("123")

