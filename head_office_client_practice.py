""""Session 6 : our branch talks to the head office over HTTP."""

import json #for handling JSON data
import time #to add some waiting time

import httpx #library that sends requests over the internet

BASE_URL = "http://127.0.0.1:8006" #the head office's address
KEY = "demo-key" #the key we use to identify ourselves to the head office

#head office reply that we are getting we are converting to a rate
def parse_rate(text):
    data = json.loads(text) #this converts the text to a Python dictionary
    return data['rate'] #we return the value of the 'rate' key

#we want every function to have itsbown parameters,hence base_url and key
def get_rate(base_url,key,frm,to): #frm means who we are [USD in this case], and to means to whom we are asking [INR in this case]
    headers = {"Authorization":f"Bearer {key}"}
    params = {"from":frm,"to":to} #parameters means the question we are asking
    response = httpx.get(f"{base_url}/rates",
                         params = params, headers = headers)
    response.raise_for_status() #to check the status of the response
    return response.json()["rate"]


if __name__ == "__main__":
    print(parse_rate('{"from":"USD","to":"INR","rate":92.68}')) #json[dict] inside our string '..'
    rate = get_rate(BASE_URL, KEY, "USD", "INR")
    print("1 USD = ", rate, "INR")
