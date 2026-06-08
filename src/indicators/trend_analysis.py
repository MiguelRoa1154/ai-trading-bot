import requests
import pandas as pd
from ta.momentum import RSIIndicator
from ta.trend import EMAIndicator

# =========================
# OBTENER DATOS BTC
# =========================

url = "https://api.binance.com/api/v3/klines"

params = {
    "symbol": "BTCUSDT",
    "interval": "1h",
    "limit": 100
}

response = requests.get(url, params=params)

data = response.json()

# =========================
# CREAR DATAFRAME
# =========================

df = pd.DataFrame(data)

df = df.iloc[:, :6]

df.columns = [
    "timestamp",
    "open",
    "high",
    "low",
    "close",
    "volume"
]

df["close"] = df["close"].astype(float)

# =========================
# CALCULAR RSI
# =========================

rsi = RSIIndicator(close=df["close"], window=14)

df["RSI"] = rsi.rsi()

# =========================
# CALCULAR EMAs
# =========================

ema_9 = EMAIndicator(close=df["close"], window=9)

ema_21 = EMAIndicator(close=df["close"], window=21)

df["EMA_9"] = ema_9.ema_indicator()

df["EMA_21"] = ema_21.ema_indicator()

# =========================
# OBTENER VALORES ACTUALES
# =========================

last_rsi = df["RSI"].iloc[-1]

last_ema9 = df["EMA_9"].iloc[-1]

last_ema21 = df["EMA_21"].iloc[-1]

last_price = df["close"].iloc[-1]

# =========================
# DETECTAR TENDENCIA
# =========================

if last_ema9 > last_ema21:
    trend = "ALCISTA 📈"
else:
    trend = "BAJISTA 📉"

# =========================
# EVALUAR RIESGO
# =========================

if last_rsi > 70:
    risk = "ALTO"
elif last_rsi < 30:
    risk = "MEDIO"
else:
    risk = "BAJO"

# =========================
# MOSTRAR ANALISIS
# =========================

print("\n=== ANALISIS BTC ===")

print(f"\nPrecio actual: ${last_price}")

print(f"RSI actual: {last_rsi:.2f}")

print(f"EMA 9: {last_ema9:.2f}")

print(f"EMA 21: {last_ema21:.2f}")

print(f"\nTendencia: {trend}")

print(f"Riesgo: {risk}")

# =========================
# SEÑAL BASICA
# =========================

if last_rsi < 30 and trend == "ALCISTA 📈":
    print("\nPosible señal de COMPRA")

elif last_rsi > 70 and trend == "BAJISTA 📉":
    print("\nPosible señal de VENTA")

else:
    print("\nSin señal clara")