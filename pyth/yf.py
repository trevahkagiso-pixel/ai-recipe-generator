from curl_cffi import requests as curl_requests
import yfinance as yf

session = curl_requests.Session(verify=False)

df = yf.download("AAPL", start='2020-01-01', end='2024-01-01', session=session)
print(df)