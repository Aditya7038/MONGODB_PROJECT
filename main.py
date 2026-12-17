

from fastapi import FastAPI

from schema import MongoDbSchema

from config import collection



# create fastapi instance

app = FastAPI()


# create endpoint

@app.post('/mongodb_create')
def create_user(user:MongoDbSchema):

    dic = user.model_dump()  # pydantic obj --> dictionary  The user you receive is not a plain dictionary. It's a Pydantic object, built from your schema.
    #MongoDB can't store that object directly, it needs a normal Python dictionary.
    #So model dump converts the Pydantic object into a dictionary

    response = collection.insert_one(dic)

    return{
        "id" : str(response.inserted_id)
    }





# one route one function

@app.get("/mongodb_read")

def read_all():
    data = collection.find()   # cursor with all documents

    result = []                # empty list to collect the answers

    for i in data:             # take one document at a time
        item = {
            "id": str(i["_id"]),
            "user_id": i.get("user_id"),
            "bio": i.get("bio")
        }
        result.append(item)    # add it to the list

    return result





@app.get("/mongodb_read_filtered")
def read_filtered(interests:str):

    data = collection.find({"interests":interests},{'user_id':1})
    return list(data)





    

@app.put('/mongodb_update')

def update(id:int , newbio: str):

    result = collection.update_one(
        {"user_id" : id},
        {"$set" : {"bio":newbio}}

    )

    if result.matched_count == 0:
        return {"message": "user not found"}

    return {"message" : "update successful",

            

    }





@app.delete('/mongodb_ddelete')

def delete(id:int):

    result = collection.delete_one({"user_id": id})


    if result.deleted_count == 0:
     return {"message": "user not found"}

    return {"message": "deleted"}

