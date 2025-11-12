from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import sqlite3, os, json, uvicorn

app = FastAPI()

DB_PATH = os.path.join("data", "signals.db")

@app.post("/webhook")
async def receive_signal(request: Request):
    try:
        data = await request.json()
        symbol = data.get("symbol")
        signal = data.get("signal")
        price = float(data.get("price"))
        time_str = data.get("time")

        if not os.path.exists(DB_PATH):
            return JSONResponse({"status": "error", "message": "Database not found."}, status_code=500)

        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("""
            INSERT INTO signals (symbol, signal, price, time)
            VALUES (?, ?, ?, ?)
        """, (symbol, signal, price, time_str))
        conn.commit()
        conn.close()

        print(f"✅ Stored: {symbol} | {signal} | {price} | {time_str}")
        return JSONResponse({"status": "success", "message": "Signal stored successfully."})

    except Exception as e:
        print(f"❌ Error: {e}")
        return JSONResponse({"status": "error", "message": str(e)}, status_code=400)


@app.get("/signals")
def get_signals():
    if not os.path.exists(DB_PATH):
        return JSONResponse({"status": "error", "message": "Database not found."}, status_code=500)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT symbol, signal, price, time, created_at FROM signals ORDER BY id DESC")
    rows = c.fetchall()
    conn.close()
    return {"signals": [
        {"symbol": r[0], "signal": r[1], "price": r[2], "time": r[3], "created_at": r[4]}
        for r in rows
    ]}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
