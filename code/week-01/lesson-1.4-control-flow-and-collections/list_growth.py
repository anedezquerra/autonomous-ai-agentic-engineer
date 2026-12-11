import sys

items = []
last = sys.getsizeof(items)
print(f"len=0 size={last} bytes")
for i in range(40):
    items.append(i)
    size = sys.getsizeof(items)
    if size != last:
        print(f"len={len(items):<3} size={size} bytes")
        last = size
