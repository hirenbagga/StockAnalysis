from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import yfinance as yf

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/price/{ticker}")
def get_stock_price(ticker: str):
    stock = yf.Ticker(ticker)
    data = stock.history(period="30d")  # last 30 days

    if data.empty:
        # Return 404 if ticker is invalid or no data found
        raise HTTPException(status_code=404, detail="Ticker not found")

    try:
        closing_prices = data['Close'].tolist()
        dates = [d.strftime('%Y-%m-%d') for d in data.index]

        return {"ticker": ticker.upper(), "dates": dates, "closing_prices": closing_prices}
    except Exception as e:
        # Other unexpected errors
        raise HTTPException(status_code=500, detail=str(e))
