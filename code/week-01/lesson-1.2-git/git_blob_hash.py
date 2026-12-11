import hashlib

data = b"hello\n"
header = b"blob %d\x00" % len(data)
print(hashlib.sha1(header + data).hexdigest())
