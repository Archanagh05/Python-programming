from fastapi import FastAPI
from pydantic import BaseModel 
import asyncio

app=FastAPI()

class User(BaseModel):
    id: int
    name: str
    age: int
    address :str

@app.post("/student/")
def student(user:User):
    return {"Student ":user}

@app.get("/student/{student_id}")
async def get_student(student_id:int):
    print("processing...")
    await asyncio.sleep(1)
    print( "Processing finished ...")

    return {"student_id ": student_id,
            "massage :":"student data fetch successfully "}
