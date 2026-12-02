"""Session 8 : Our branch becomes a service that other's system can call."""

import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

HEAD_OFFICE = "http://127.0.0.1:8006"
KEY = "demo-key"
RATES = {"USD":84.5, "EUR":91.2, "GBP":107.3}

app = FastAPI(title = "MapleTrust Financial Branch API")


@app.get("/health")
def health():
    return {"status": "OK"}


@app.get("/rates/{currency}")
def get_rate(currency: str): #typehint (str) says what to expect as currency
    if currency not in RATES:
        raise HTTPException(status_code=404, detail= f"Rate for {currency} not found")
    return {"currency": currency, "rate": RATES[currency]}

class Application(BaseModel):
    name: str = Field(min_length=1)
    amount: int = Field(gt=0)

applications =[]
@app.post("/applications", status_code=201)
def create_application(application: Application):
    applications.append(application)
    return{"id" : f"BR-{len(applications)}", "name": application.name, "amount": application.amount, "status": "created"}


@app.get("/quote")
async def get_quote(amount: int, currency: str = "USD"):
    headers = {"Authorization" : f"Bearer {KEY}"}
    try:
        async with httpx.AsyncClient(base_url=HEAD_OFFICE, headers=headers) as client:
            response = await client.get("/rates", params={"from": currency, "to": "INR"})
    except httpx.ConnectError:
        raise HTTPException(status_code=503, detail="Head office is not reachable")

    if response.status_code == 404:
        raise HTTPException(status_code=404, detail=f"Rate for {currency} not found")

    response.raise_for_status()
    rate = response.json()['rate']
    return {"amount": amount, "currency": currency, "rate": rate, "rupees": (amount * rate)}
