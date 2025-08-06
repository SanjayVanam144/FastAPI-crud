from fastapi import FastAPI, APIRouter, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi import Request
from uuid import uuid4
from configurations import db, collection
from databases.schemas import all_todos
from databases.models import Todo
from bson.objectid import ObjectId
from datetime import datetime

app = FastAPI()
router = APIRouter()
templates = Jinja2Templates(directory = "templates")

todos = []

@app.get("/home", response_class=HTMLResponse)
async def home(request: Request):
    data = list(collection.find({"is_deleted": False}))
    return templates.TemplateResponse("index.html", {"request": request, "todos": data})


@router.get("/")
async def get_all_todos():
    data = list(collection.find())
    return all_todos(data)



@router.post("/")
async def create_task(new_task :Todo):
    try:
        resp = collection.insert_one(new_task.dict())
        return {"status": "success", "id": str(resp.inserted_id)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) 
    

@router.put("/{task_id}")    
async def edit_task(task_id:str, updated_task: Todo):
    try:
        id = ObjectId(task_id)
        existing_doc = collection.find_one({"_id": id, "is_deleted": False})
        if not existing_doc:
            return HTTPException(status_code=404, detail="task not found")
        updated_task.updated_at = datetime.now().timestamp()
        resp = collection.update_one({"_id": id}, {"$set": updated_task.dict()})
        return {"status" : "success", "id": task_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
@router.delete("/")
async def delete_task(task_id: str):
    try:
        id = ObjectId(task_id)
        existing_doc = collection.find_one({"id":id, "is_deleted":False})
        if not existing_doc:
            return HTTPException(status_code= 200, detail="task already deleted")
        resp = collection.update_one({"_id": id}, {"$set": {"is_deleted": True}})  
        return {"status": "success", "id": task_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


app.include_router(router)
