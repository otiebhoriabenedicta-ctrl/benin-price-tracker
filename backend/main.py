import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


def get_connection():
    conn = sqlite3.connect("prices.db")
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item TEXT,
            market TEXT,
            price INTEGER,
            unit TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.commit()
    conn.close()


create_table()


class PriceReport(BaseModel):
    item: str
    market: str
    price: int
    unit: str


@app.get("/")
def home():
    return {"message": "Welcome to the Benin Price Tracker"}


@app.post("/prices")
def add_price(report: PriceReport):
    conn = get_connection()
    conn.execute(
        "INSERT INTO prices (item, market, price, unit) VALUES (?, ?, ?, ?)",
        (report.item, report.market, report.price, report.unit),
    )
    conn.commit()
    conn.close()
    return {"message": "Price saved"}


@app.get("/prices")
def get_prices():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM prices").fetchall()
    conn.close()
    return [dict(row) for row in rows]