from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class InspectionInput(BaseModel):
    product_id: str
    viewpoint: str
    anomaly_score: float
    confidence: float

@app.get("/")
def root():
    return {"message": "Defect Physical AI API is running"}

@app.post("/inspection/judge")
def judge(data: InspectionInput):
    need_reinspection = data.anomaly_score >= 0.5 and data.confidence < 0.7
    next_view = "side" if need_reinspection else None
    return {
        "product_id": data.product_id,
        "judgement": "abnormal" if data.anomaly_score >= 0.5 else "normal",
        "need_reinspection": need_reinspection,
        "suggested_next_view": next_view
    }