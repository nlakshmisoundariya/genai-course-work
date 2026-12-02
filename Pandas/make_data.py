
"""Create the MapleTrust Financial practice files used in the Pandas notes.

Run once:  python make_data.py
Creates (in the current folder):
  MapleTrust_customers.csv, MapleTrust_customers.xlsx, MapleTrust_customers.json,
  customers_legacy.csv  (saved in Latin-1 to practise encoding errors)
Requires: pip install pandas openpyxl
"""
import pandas as pd

customers = pd.DataFrame({
    "CustomerID": [f"SB{1001 + i}" for i in range(20)],
    "Name": ["Ravi Kumar", "Priya Sharma", "Aman Verma", "Sara Khan", "Kiran Rao",
             "Anita Desai", "Rahul Mehta", "Sneha Iyer", "Vikram Singh", "Divya Menon",
             "Arjun Nair", "Meera Joshi", "Farhan Ali", "Lakshmi Reddy", "Rohit Gupta",
             "Neha Kapoor", "Suresh Babu", "Pooja Patil", "Imran Shaikh", "Kavya Pillai"],
    "Branch": ["Hyderabad", "Mumbai", "Hyderabad", "Pune", "Chennai",
               "Mumbai", "Hyderabad", "Chennai", "Pune", "Hyderabad",
               "Chennai", "Pune", "Mumbai", "Hyderabad", "Mumbai",
               "Pune", "Chennai", "Pune", "Mumbai", "Hyderabad"],
    "AccountType": ["Savings", "Current", "Savings", "Salary", "Savings",
                    "Current", "Salary", "Savings", "Current", "Savings",
                    "Salary", "Savings", "Current", "Savings", "Salary",
                    "Savings", "Current", "Salary", "Savings", "Savings"],
    "Age": [29, 34, 26, 31, 28, 45, 38, 24, 52, 27,
            33, 41, 36, 58, 30, 25, 47, 29, 39, 23],
    "Balance": [65000, 182000, 8500, 61000, 76000, 240500, 54000, 12000, 310000, 47500,
                88000, 125000, 99000, 205000, 43000, 9800, 157000, 71000, 36000, 5200],
})

customers.to_csv("MapleTrust_customers.csv", index=False)
customers.to_excel("MapleTrust_customers.xlsx", index=False)
customers.to_json("MapleTrust_customers.json", orient="records", indent=2)

legacy = pd.DataFrame({
    "CustomerID": ["SB0901", "SB0902", "SB0903"],
    "Name": ["Renée Fernandes", "José D'Costa", "Zoë Pereira"],
    "Branch": ["Panaji", "Panaji", "Margao"],
    "Balance": [42000, 18500, 73000],
})
legacy.to_csv("customers_legacy.csv", index=False, encoding="latin1")

print("Created 5 files: MapleTrust_customers.csv/.xlsx/.json, customers_legacy.csv")