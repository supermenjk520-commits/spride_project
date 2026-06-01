const node_rsa = require('node-rsa')

class RSAEncryptDecrypt{
    constructor(key_size=1024){
        this.node_rsa = new node_rsa({b: key_size})
        this.publicKey = this.node_rsa.exportKey('public')
        this.privateKey = this.node_rsa.exportKey('private')
    }
    encrypt(text){
        var encrypted = new node_rsa(this.publicKey, 'public')
        return encrypted.encrypt(text, 'base64')
    }
    decrypt(encrypt_text){
        var decrypted = new node_rsa(this.privateKey, 'private')
        return decrypted.decrypt(encrypt_text, 'utf8')
    }
}

var text = 'hello world'
var rsa = new RSAEncryptDecrypt()
console.log('加密结果:', rsa.encrypt(text))
console.log('解密结果:', rsa.decrypt(rsa.encrypt(text)))