import json, time, requests

URL = "https://bank.gov.ua/NBU_Exchange/exchange_site"
data = {}
for cur in ["USD", "EUR"]:
    params = {"start": "20220101", "end": "20221231", "valcode": cur.lower(),
              "sort": "exchangedate", "order": "asc", "json": ""}
    for attempt in range(5):
        rows = requests.get(URL, params=params, timeout=30).json()
        if rows and "rate" in rows[0]:
            break
        time.sleep(3)
    data[cur] = rows
    print(cur, len(rows), "records")

with open("rates_2022.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("Saved rates_2022.json")
