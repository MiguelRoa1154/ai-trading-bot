import requests



url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"

response = requests.get(url)

data = response.json()

print("Precio actual BTC:")
print(data)

price = data["price"]

print("=== MERCADO BTC ===")
print(f"Precio actual: ${price}")

nombre = "Miguel"

print(f"Hola {nombre}")