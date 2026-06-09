# main.py
from src.api.binance_client import get_binance_data
from src.indicators.technical import apply_indicators

def run_bot():
    print("=== AI TRADING BOT INICIADO ===")

    symbol = "BTCUSDT"
    df = get_binance_data(symbol=symbol)

    if df is None:
        print("❌ Error: No se pudieron obtener datos de Binance.")
        return

    try:
        df = apply_indicators(df)
        last_row = df.iloc[-1]
        price    = last_row['close']
        rsi      = last_row['RSI']
        ema9     = last_row['EMA_9']
        ema21    = last_row['EMA_21']
    except KeyError as e:
        print(f"❌ Columna no encontrada: {e}")
        return
    except Exception as e:
        print(f"❌ Error inesperado al procesar datos: {e}")
        return

    print(f"\nAnálisis para {symbol}:")
    print(f"Precio: ${price:.2f} | RSI: {rsi:.2f}")
    print(f"EMA9: {ema9:.2f} | EMA21: {ema21:.2f}")

    # Lógica de tendencia con RSI incluido
    if ema9 > ema21 and rsi < 70:
        trend = "ALCISTA 📈"
    elif ema9 < ema21 and rsi > 30:
        trend = "BAJISTA 📉"
    else:
        trend = "NEUTRAL ⏸️"

    print(f"Tendencia: {trend}")

if __name__ == "__main__":
    run_bot()
