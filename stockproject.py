import os
import requests
import time
from dotenv import load_dotenv

load_dotenv()  # reads the .env file next to this script
API_KEY = os.getenv("API_KEY")
if not API_KEY:
    raise SystemExit("API_KEY is missing: add API_KEY=yourkey to .env")

keywords = ["stocks", "crypto", "bitcoin", "NYSE", "NASDAQ", 
            "Federal Reserve", "inflation", "interest rates",
            "earnings", "IPO", "merger", "hedge fund"]
parameters = {
    "apikey": API_KEY,
    "category":"business",
    "lang":"en",

}
#vars=
seen = set()
Not_Found = False


while True:
        reponse = requests.get("https://gnews.io/api/v4/search?q=Google&lang=en&max=5",params=parameters)
        print(reponse.status_code)
        res_json = reponse.json()['articles']
        for article in res_json:
            print(article['title'])
            time.sleep(5)