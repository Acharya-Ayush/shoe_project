from fastapi import FastAPI

app = FastAPI()


@app.get("/items/{item_id}")
async def read_item(item_id: str, q: str | None = None):
    if q:
        return {"item_id": item_id, "q": q}
    return {"item_id": item_id}

# Multiple path queries example

@app.get("/users/{user_id}/items/{item_id}")
async def get_item_information(user_id: int, item_id: str, q : int | None = None, sort: bool = False):
    item = {"user_id":user_id, "item_id": item_id}
    if q:
        item.update({"q":q})
    if sort:
        item.update({"information":"user said to sort the list"})
    return item    

    