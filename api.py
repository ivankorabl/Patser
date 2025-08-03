from fastapi import FastAPI, Query, HTTPException
from typing import List
import pandas as pd
from parse import parse_tenders
from storage import save_to_csv

app = FastAPI(title="Tender Parser API")

CSV_FILE = "tenders.csv"

@app.get("/tenders")
def get_tenders(limit: int = Query(10, ge=1, le=100)):
    try:
        df = pd.read_csv(CSV_FILE)
        tenders = df.head(limit).to_dict(orient="records")
        return tenders
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="CSV файл с тендерами не найден")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/update")
def update_tenders(max: int = Query(10, ge=1, le=100)):
    try:
        tenders = parse_tenders(limit=max)
        save_to_csv(tenders, filename=CSV_FILE)
        return {"message": f"Парсинг выполнен. Сохранено тендеров: {len(tenders)}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
