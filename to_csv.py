import csv, json
from datetime import datetime

with open("rates_2022.json", encoding="utf-8") as f:
    data = json.load(f)

with open("rates_2022.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["date", "currency", "rate"])
    for cur, rows in data.items():
        for r in rows:
            d = datetime.strptime(r["exchangedate"], "%d.%m.%Y").date()
            w.writerow([d.isoformat(), cur, r["rate"] / r["units"]])
print("Saved rates_2022.csv")
