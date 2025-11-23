
from fastapi import FastAPI
from Backend.schemas import Table
# import database_model

app = FastAPI()



full =[
    Table(id = 1,name = "Alice",age= 18),
    Table(id = 2,name = "Aswin",age= 18)
]

@app.post("/post")
def post(id,name,age):
    details = Table(id= id ,name = name,age = age)
    full.append(details)

    return "value added successfully"


@app.get("/")
def greet():
    return  full

# @app.put("/put")
# def put(id:int,name:str):
#     for el in full:
#         if el["id"]== id:
#             el["name"]= name
#     return "value updated successfully"

@app.put("/update/{id}/{name}")
def put(id: int, name: str):
    for i in full:
        if i["id"] == id:
            i["name"] = name
            return "value updated successfully"
    return "id not found"
 


@app.delete("/delete")
def delete(id):
    for el in full:
        if el["id"] == id:
            full.remove(el)
    







 





