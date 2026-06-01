import hmac


def hmac_encode(text,key):
    hamc_md5 = hmac.new(key.encode(),text.encode(),'md5').hexdigest()
    print(hamc_md5,len(hamc_md5))

    hamc_sha1 = hmac.new(key.encode(),text.encode(),'sha1').hexdigest()
    print(hamc_sha1,len(hamc_sha1))

    hamc_sha224 = hmac.new(key.encode(),text.encode(),'sha224').hexdigest()
    print(hamc_sha224,len(hamc_sha224))

    hamc_sha256 = hmac.new(key.encode(),text.encode(),'sha256').hexdigest()
    print(hamc_sha256,len(hamc_sha256))
    
    hamc_sha384 = hmac.new(key.encode(),text.encode(),'sha384').hexdigest()
    print(hamc_sha384,len(hamc_sha384))

    hamc_sha512 = hmac.new(key.encode(),text.encode(),'sha512').hexdigest()
    print(hamc_sha512,len(hamc_sha512))


text = 'hello'
key = '1'
hmac_encode(text,key)