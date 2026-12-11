# Code-review exercise from the lesson studio: this code is deliberately
# flawed and is not meant to run. Find the problems; do not copy it.

def fetch_price(symbol, cache={}):
    try:
        if symbol not in cache:
            cache[symbol] = http_get(f"/prices/{symbol}")
        return cache[symbol]
    except:
        return None
