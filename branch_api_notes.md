================================================================================
SESSION 8: MapleTrust Financial Branch API (branch_api.py)
================================================================================

1. OVERVIEW
--------------------------------------------------------------------------------
- Purpose: branch_api.py acts as a web service (server) that the Head Office 
  and other external systems can call to fetch branch data, check rates, 
  submit applications, and request currency quotes.
- Framework: FastAPI (creates the API endpoints and automatic documentation).
- Server: Uvicorn (an ASGI web server that runs the FastAPI application).


2. HOW TO RUN THE SERVER
--------------------------------------------------------------------------------
Command:
  uv run uvicorn branch_api:app --reload --port 8008

Command Breakdown:
  - uv run          : Runs the command using the project's virtual environment.
  - uvicorn         : The ASGI server used to host the FastAPI app.
  - branch_api:app  : Looks inside "branch_api.py" and runs the FastAPI object named "app".
  - --reload        : Auto-restarts the server whenever you save changes to the code.
  - --port 8008     : Hosts the server locally on port 8008.

Base URL & Useful Paths:
  - Base URL : http://127.0.0.1:8008
  - /health  : Health check path to confirm the server is live.
  - /docs    : Interactive Swagger UI to test all API endpoints in the browser.


3. KEY IMPORTS & CONFIGURATION
--------------------------------------------------------------------------------
Imports:
  - httpx          : Async HTTP client used by our branch to call the Head Office API.
  - FastAPI        : Main class used to build the API application.
  - HTTPException  : Used to return proper HTTP error codes (e.g., 404, 503).
  - BaseModel      : Pydantic class used to define and validate incoming JSON data.
  - Field          : Adds validation rules (e.g., min_length=1, gt=0) to model fields.

Configuration Constants:
  - HEAD_OFFICE    : "http://127.0.0.1:8006" (Base URL of the Head Office server).
  - KEY            : "demo-key" (Bearer token used for authenticating with Head Office).
  - RATES          : Local dictionary storing fallback/branch exchange rates.


4. API ENDPOINTS (STEP-BY-STEP)
--------------------------------------------------------------------------------
STEP 1: Health Check [GET /health]
  - Analogy: Like checking if the branch office door is open.
  - Behavior: Returns {"status": "OK"} to confirm the service is up and running.

STEP 2: Get Exchange Rate [GET /rates/{currency}]
  - Behavior: Accepts a currency code as a path parameter (e.g., /rates/USD).
  - Validation: Uses type hinting (`currency: str`) to expect a string.
  - Success: Returns the currency and its rate from the local RATES dictionary.
  - Error: Raises a 404 HTTPException if the currency is not in RATES.

STEP 3: Create Loan/Service Application [POST /applications]
  - Behavior: Accepts customer details (name, amount) in the request body.
  - Validation (Pydantic):
      * name must be at least 1 character (`min_length=1`).
      * amount must be greater than 0 (`gt=0`).
  - Success: Saves the application in memory, generates an ID (e.g., "BR-1"), 
    and returns HTTP status 201 (Created).

STEP 4: Get Live Currency Quote [GET /quote]
  - Behavior: Acts as a client calling the Head Office API (`/rates`) using 
    query parameters (`amount` and `currency`, defaulting to "USD").
  - Auth: Sends `Authorization: Bearer demo-key` in the request headers.
  - Success: Multiplies `amount * rate` from Head Office and returns the INR total.
  - Error Handling:
      * 503 Service Unavailable: If Head Office cannot be reached (`httpx.ConnectError`).
      * 404 Not Found: If Head Office does not have a rate for the requested currency.
