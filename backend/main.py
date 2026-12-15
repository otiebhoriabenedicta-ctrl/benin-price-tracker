import sqlite3
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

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
    item: str = Field(min_length=1, max_length=50)
    market: str = Field(min_length=1, max_length=60)
    price: int = Field(gt=0)
    unit: str = Field(min_length=1, max_length=30)


@app.get("/")
def home():
    return FileResponse("index.html")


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