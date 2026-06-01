import hashlib


def md5_encode(text):
    md5 = hashlib.md5()
    md5.update(text.encode())
    return md5.hexdigest()

print(md5_encode('123456'))
