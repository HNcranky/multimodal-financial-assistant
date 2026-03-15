from fastapi import FastAPI, HTTPException
# from app.api.router import api_router
# from app.core.config import settings


# title=settings.PROJECT_NAME
title = "Multimodal Financial Assistant"
app = FastAPI(title = title)

items = {}

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.post("/items")
async def create_item(qid:int, item:str):
    items[qid] = item
    return item

@app.get("/items/all")
async def get_all_item():
    return items

@app.get("/items/{item_id}")
async def get_item(item_id: int):
    if item_id in items:
        return {'item_id':item_id, 'item':items[item_id]}
    else:
        raise HTTPException(status_code = 404, detail="Item not found")

@app.get("/ping")
async def ping():
    return {"status": "ok"}

# app.include_router(api_router, prefix="/api/v1")