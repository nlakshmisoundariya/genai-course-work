"""Session 8 : Our branch becomes a service that other's system can call."""

import os
from pathlib import Path
from typing import Literal

import httpx
from dotenv import load_dotenv #for loading environment variables from a .env file
from fastapi import FastAPI, HTTPException #for creating the API and handling exceptions
from openai import APIError, AsyncOpenAI # for waiting for slow systems
from pydantic import BaseModel, Field, ValidationError #for data validation and serialization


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


load_dotenv(override=True) #for loading environment variables from a .env file, override=True allows overwriting existing environment variables with values from the .env file
client = AsyncOpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY")) #ayncOpenAI is a class that allows us to make asynchronous calls to the OpenAI API. We are passing the base URL and API key as environment variables.
MODEL = os.getenv("MODEL")

PROMPT_FILE = Path(__file__).parent/"prompts"/"classify_v4.txt"
SYSTEM = PROMPT_FILE.read_text(encoding="utf-8")


@app.get("/prompt")
def prompt():
    return {"file" : PROMPT_FILE.name}

class Complaint(BaseModel):
    text: str = Field(min_length=10)


class Classification(BaseModel):
    category: Literal["Card", "Loan", "Account", "Digital"]
    urgency: Literal["low", "medium", "high"]


@app.post("/classify")
async def classify(complaint: Complaint):
    messages = [
        {"role": "system", "content": SYSTEM},
        # {"role": "user", "content": complaint.text},
        {"role": "user", "content": f"<complaint>\n{complaint.text}\n</complaint>"},

    ]
    for _ in range(2):
        try:
            reply = await client.chat.completions.create(
                model=MODEL,
                messages=messages,
                response_format={"type": "json_object"},
            )
        except APIError:
            raise HTTPException(status_code=502, detail="the LLM call failed")

        raw = reply.choices[0].message.content
        try:
            return Classification.model_validate_json(raw)
        except ValidationError as error:
            messages.append({"role": "assistant", "content": raw})
            messages.append(
                {
                    "role": "user",
                    "content": f"That answer was not valid: {error}. Answer again in JSON.",
                }
            )
    raise HTTPException(status_code=502, detail="the LLM did not give a valid answer")