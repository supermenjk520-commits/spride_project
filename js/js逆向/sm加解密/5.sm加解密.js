// npm install sm-crypto
var sm2 = require('sm-crypto').sm2;
var sm3 = require('sm-crypto').sm3;
var sm4 = require('sm-crypto').sm4;


/* sm2 非对称加解密 */
var key = sm2.generateKeyPairHex();  // 生成密钥对
var public_key = key.publicKey;
var private_key = key.privateKey;
// console.log(public_key, private_key)

var data = "Hello, SM2!"  // 定义明文

// 加密
var sm2_encrypted = sm2.doEncrypt(data, public_key);
console.log('sm2加密结果:', sm2_encrypted);
// 解密
var sm2_decrypted = sm2.doDecrypt(sm2_encrypted, private_key);
console.log('sm2解密结果:', sm2_decrypted);


/* sm3 哈希 */
var sm3_data = 'Hello SM3!';
var sm3_encode = sm3(sm3_data);
console.log('sm3:', sm3_encode);


/* sm4 对称加密 */
const sm4Key = '0123456789abcdeffedcba9876543210'; // 16字节密钥
const sm4Iv = '00000000000000000000000000000000';  // 16字节初始向量
const sm4PlainText = 'Hello, SM4!';

// CBC 模式加密
const sm4_encrypt = sm4.encrypt(
    Buffer.from(sm4PlainText),
    Buffer.from(sm4Key, 'hex'),
    {iv: Buffer.from(sm4Iv, 'hex')}
);

// CBC 模式解密
const sm4_decrypt = sm4.decrypt(
    sm4_encrypt,
    Buffer.from(sm4Key, 'hex'),
    {iv: Buffer.from(sm4Iv, 'hex')}
);

console.log('SM4 加密结果:', sm4_encrypt.toString('hex'));
console.log('SM4 解密结果:', sm4_decrypt.toString());

