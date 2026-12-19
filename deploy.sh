#!/bin/bash
# Lab 4: deploy Lab 2 code (NBU exchange rates) from GitHub on Ubuntu
set -e
REPO_URL="https://github.com/BaranovaMarina/aws-lab2-nbu-rates.git"
APP_DIR="$HOME/aws-lab2-nbu-rates"

echo "== 1. System packages (git, python3-venv, pip) =="
sudo apt-get update -qq
sudo apt-get install -y -qq git python3-venv python3-pip

echo "== 2. Clone or update repository =="
if [ -d "$APP_DIR/.git" ]; then
    git -C "$APP_DIR" pull
else
    git clone "$REPO_URL" "$APP_DIR"
fi
cd "$APP_DIR"

echo "== 3. Virtual environment and dependencies =="
python3 -m venv .venv
.venv/bin/pip install -q --upgrade pip
.venv/bin/pip install -q -r requirements.txt
.venv/bin/pip list | grep -iE "boto3|requests|pandas|matplotlib|notebook"

echo "== 4. Test run =="
.venv/bin/python get_rates.py
.venv/bin/python to_csv.py
head -3 rates_2022.csv
echo "Deploy finished: $APP_DIR"
