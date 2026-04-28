# code here
from fastapi import FastAPI
import pandas as pd
# create object
app = FastAPI()

# create endpoint
@app.get("/")
def handleGetAll():
    return {
        "message": "hello world"
    }

@app.get("/data")
def handleGetData():
    # 1. baca data dari csv
    df = pd.read_csv('bikeshare_trips.csv')
    # 1.2 hapus missing value
    df = df.dropna()
    # 2. mengconcert data menjadi json(dict)
    result = df.to_dict(orient='records')
    # 3. memberikan respon
    return {
        "data" : result       
    }

@app.get("/data/{trip_id}")
def handleGetDataFilter(trip_id: str):
     # 1. baca data dari csv
    df = pd.read_csv('bikeshare_trips.csv')
    # 1.2 hapus missing value
    df = df.dropna()
    # 1.3 filter data sesuai trip_id
    df = df.query(f"trip_id == {trip_id}")
    # 2. mengconcert data menjadi json(dict)
    result = df.to_dict(orient='records')
    # 3. memberikan respon
    return {
        "data" : result       
    }