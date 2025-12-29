from fastapi import FastAPI, requests, HTTPException
from pydantic import BaseModel
from pymongo import MongoClient

app=FastAPI()

client=MongoClient("mongodb://localhost:27017")
db=client["mydb"]
collection=db['mydocs']

class Userdata(BaseModel):
    name: str
    age: int
    id: int

@app.post("/student/")
def create_user(user:Userdata):
    exist_user=collection.find_one({"id":user.id})
    if exist_user:
        raise HTTPException(status_code=404, detail="user is already exist with this Id")
    else:
        collection.insert_one(user.dict())
    return { "message": "user created",
            "data":user}



@app.get("/student/{student_id}")
def get_data(student_id:int):
   user=collection.find_one({"id":student_id})
   if not user:
    raise HTTPException(status_code=404, detail="user not exists with this id")
   
   return{"message":"Student data fetch successfully....",
           "student_id": student_id}


@app.put("/student/{student_id}")
def update_user(student_id:int, updateduser:Userdata):
    user_exist=collection.find_one({'id':student_id})
    if not user_exist:
       raise HTTPException(status_code=404, detail="user not exist with this id")
    else:
       collection.update_one({'id':student_id},{"$set":updateduser.dict()})
    return {"message ":"successfully updated...",
            "updated_data":updateduser}

 
@app.delete("/student/{student_id}")
def delete_user(student_id:int):
   user_exist=collection.find_one({"id":student_id})
   if not user_exist:
      raise HTTPException(status_code=404, detail="user not exist with this id")
   else:
      collection.delete_one({"id":student_id})
   return {"message":"user deleted successfully"} 