from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Plant Assistant")

class Question(BaseModel):
    question: str = Field(min_length=5, max_length=500)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(body: Question):
    if not body.question.strip():
        raise HTTPException(status_code=400, detail="Question is empty")
    return {"question": body.question, "answer": "Not connected to AI yet"}

EQUIPMENT = {
    "P101": {"name": "Cooling water pump", "status": "running"},
    "C201": {"name": "Air compressor", "status": "stopped"},
    "M301": {"name": "Conveyor motor", "status": "running"},
}

@app.get("/equipment/{equipment_id}")
def get_equipment(equipment_id: str):
    if equipment_id not in EQUIPMENT:
        raise HTTPException(status_code=404, detail="Equipment not found")
    return EQUIPMENT[equipment_id]
