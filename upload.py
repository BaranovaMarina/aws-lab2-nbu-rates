import boto3

BUCKET = "baranova-lab2-nbu-2026"
s3 = boto3.client("s3")
for path, key in [("rates_2022.json", "raw/rates_2022.json"),
                  ("rates_2022.csv", "data/rates_2022.csv")]:
    s3.upload_file(path, BUCKET, key)
    print("Uploaded", path, "->", f"s3://{BUCKET}/{key}")
