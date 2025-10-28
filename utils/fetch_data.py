import yfinance as yf

def fetch_stock_data(symbols):
    data = []
    for symbol in symbols:
        try:
            info = yf.Ticker(symbol).info
            price = info.get('regularMarketPrice', 0)
            change = info.get('regularMarketChangePercent', 0)
            data.append((symbol, round(price, 2), round(change, 2)))
        except Exception as e:
            print(f"Error fetching {symbol}: {e}")
    return data
