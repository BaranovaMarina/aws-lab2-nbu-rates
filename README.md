# aws-lab2-nbu-rates

Lab work 2 (AWS S3), course "Modern ICT systems", Baranova M., IN-32/1, SumDU.

* `get_rates.py` - gets official UAH/USD and UAH/EUR rates for 2022 from the NBU API (JSON)
* `to_csv.py` - converts JSON to `rates_2022.csv` (date, currency, rate)
* `upload.py` - uploads JSON and CSV to the S3 bucket with boto3
* `rates_plot.ipynb` - reads CSV from S3, builds the plot and saves it to the bucket
* `deploy.sh` - clones this repository and installs dependencies (Lab 4)

```bash
curl -sO https://raw.githubusercontent.com/BaranovaMarina/aws-lab2-nbu-rates/main/deploy.sh
bash deploy.sh
```
