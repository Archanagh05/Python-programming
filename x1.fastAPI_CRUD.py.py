from fastapi import FastAPI,HTTPException, Depends, Request
from pydantic import BaseModel
from pymongo import MongoClient
from bson import objectid

app=FastAPI()   

# mongodb connection 

client=MongoClient("mongodb://localhost:27017")
db=client['mydatabase']
collection=db['user']

class user(BaseModel):
    id: int
    username: str
    email : str
 
@app.post("/user")
def create_user(user:user):
    user_exist=collection.find_one({"id":user.id})
    if user_exist:
        raise HTTPException(status_code=400,detail="user already exist with this id ")
    collection.insert_one(user.dict())
    return { "message": "user created",
            "data":user}

@app.get("/user")
def get_all_user():
    user=list(collection.find({},{"_id":0}))
    return user

@app.get("/user/{user_id}")
def get_user_by_id(user_id:int):
    user=collection.find_one({"id":user_id},{"_id":0})
    if not user:
        raise HTTPException(status_code=400, detail="uder not found with this id")
    return user

@app.put("/user/{user_id}")
def update_user(user_id:int,updated_user:user):
    update=collection.update_one({"id":user_id},{"$set":updated_user.dict()})
    return {"message": "user successfully updated",
            "updated_data":updated_user}

@app.delete("/user/{user_id}")
def delete_user(user_id:int):
    user=collection.find_one({"id":user_id},{"_id":0})
    collection.delete_one(user)
    return {"message": "user deleted successfuly"}

# @app.post("/user2")
# async def new(request:Request):
#     data=await request.json()
#     result=collection.insert_one(data)
#     data["_id"] = str(result.inserted_id)   
#     return {"message":"user created successfully",
#             "data":data}
    