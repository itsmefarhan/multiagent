import os
import requests

PRODUCT_API = os.getenv("PRODUCT_API_URL")

def fetch_products():
    try:
        res = requests.get(PRODUCT_API)
        return res.json()
    except Exception:
        return []