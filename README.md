# Benin Price Tracker

A simple web app where people in Benin City can share and check market prices for everyday food items, so they know what to expect before they leave the house.

## Why I built it

The price of rice, garri or tomatoes can be different from one market to another, and you often only find out after you have paid. This app lets people share what they paid, so others can check first.

## Features

- Share a price: item, market, price in naira, and unit (for example "per derica")
- See the latest shared prices on a mobile-friendly page
- Prices are stored in a database and survive app restarts
- Input checks: empty fields and prices of zero or less are rejected

## Tech stack

- **Backend:** Python, FastAPI
- **Database:** SQLite (to be replaced with PostgreSQL)
- **Frontend:** plain HTML, CSS and JavaScript, served by the backend
- **Containers:** Docker
- **CI:** GitHub Actions (builds the Docker image and checks the app responds on every push)

## Run it locally

Requires Python 3.

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000 in your browser. Interactive API docs are at http://127.0.0.1:8000/docs.

## Run it with Docker

```powershell
cd backend
docker build -t benin-price-tracker .
docker run -d -p 8000:8000 --name price-tracker benin-price-tracker
```

## API

| Method | Path | What it does |
|--------|------|--------------|
| GET | `/` | The front page |
| GET | `/prices` | List all shared prices |
| POST | `/prices` | Share a new price |

Example request body for `POST /prices`:

```json
{
  "item": "Garri",
  "market": "New Benin Market",
  "price": 1500,
  "unit": "per kg"
}
```

## Status

Working locally and inside Docker. The CI pipeline passes. Deployment to a public URL is in progress.

## Roadmap

- [ ] Deploy online
- [ ] Move from SQLite to a hosted PostgreSQL database
- [ ] Show average price per item per market
- [ ] Filter by market and date
- [ ] Better protection against wrong or spam entries

## About

Built by Benedicta, a technical/customer support and junior cloud and DevOps professional based in Benin City, Nigeria, as a hands-on project to practise building and shipping a real application.
