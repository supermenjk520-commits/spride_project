import hashlib


def sha_encode(text):
    sha1_obj = hashlib.sha1()
    sha1_obj.update(text.encode())
    print(sha1_obj.hexdigest(),len(sha1_obj.hexdigest()))

    sha2_obj = hashlib.sha256()
    sha2_obj.update(text.encode())
    print(sha2_obj.hexdigest(),len(sha2_obj.hexdigest()))

    sha3_obj = hashlib.sha224()
    sha3_obj.update(text.encode())
    print(sha3_obj.hexdigest(),len(sha3_obj.hexdigest()))

    sha4_obj = hashlib.sha384()
    sha4_obj.update(text.encode())
    print(sha4_obj.hexdigest(),len(sha4_obj.hexdigest()))

    sha5_obj = hashlib.sha512()
    sha5_obj.update(text.encode())
    print(sha5_obj.hexdigest(),len(sha5_obj.hexdigest()))

sha_encode("123")