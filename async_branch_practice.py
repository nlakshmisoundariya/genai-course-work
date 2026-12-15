#PYDANTIC helps us in validation, keeps responses in queue with us of await
# #asyncio is for running the process parallel to other one
#asyncClient lets us write once, and use it multiple times, instead of creating a new client for each request
#You call an async function without await. What do you get? we get a coroutine object. We can await it to get the result.
 

#REVISION
# 1. What does Pydantic do with amount="20000" when the box is int? 
# PYDANTIC will convert the string "20000" to an integer 20000, 
""" as long as the string represents a valid integer. 
If the string cannot be converted to an integer, 
it will raise a validation error. """
'''--------------------------------------------------------------------'''
# 2. You call an async function without await. What do you get? 
"""Without await, calling an async function returns a 
coroutine(means a function that can be paused and resumed) object."""
'''--------------------------------------------------------------------'''
# 3. Five calls of 1 second each, using gather. About how long? 
"""Using asyncio.gather to run five calls of 1 second 
each concurrently would take about 1 second in total,"""
'''--------------------------------------------------------------------'''
# 4. Where should a bad form be stopped, and why there? 
"""A bad form should be stopped at the point of validation, 
which is typically done before any further processing or 
database operations. This is important because it prevents 
invalid data from being processed or stored, ensuring data 
integrity and reducing the risk of errors or security 
vulnerabilities later in the application flow."""
'''--------------------------------------------------------------------'''
# 5. Why does async not speed up a long calculation?
"""Async is designed to improve the efficiency of 
I/O-bound operations,"""
'''--------------------------------------------------------------------'''


import asyncio
from http import client
import time

import httpx
from pydantic import BaseModel, Field, ValidationError

BASE_URL ="http://127.0.0.1:8006"
KEY ="demo-key"


class Application(BaseModel):
    name: str = Field(min_length=1)
    amount: int = Field(gt=0)


def check(data):
    try:
        return Application(**data) #**kwargs => unpacking the name and amount
    except ValidationError as err:
        print("Refused:",err.errors()[0]['msg'])
        return None

async def get_rate(client,frm):
    response = await client.get("/rates", params={'from': frm, "to": 'INR'})
    response.raise_for_status()
    return response.json()['rate']


async def rate_in_turn(base_url, key, currencies):
    headers = {"Authorization": f"Bearer {key}"}
    async with  httpx.AsyncClient(base_url = base_url, headers = headers) as client:
        rates = []
        for frm in currencies:
            rates.append(await get_rate(client, frm))
        return rates


if __name__ == "__main__":
    print(Application(name="Ravi",amount="20000"))

print(check({'name':'Ravi', 'amount': 0}))
currencies = ["USD", "EUR", "GBP", "AED", "SGD"]
start = time.perf_counter()

print(asyncio.run(rate_in_turn(BASE_URL,KEY,currencies)))
print(f"one by one: {time.perf_counter() - start:.1f} seconds")