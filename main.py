from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import uvicorn   # ✅ ADD THIS

app = FastAPI()

@app.get('/blog')
def index(limit: int = 10, published: bool = True):
    if published:
        return {'data': f'{limit} published blogs from the db'}
    else:
        return {'data': f'{limit} all blogs from the db'}

class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool] = True

@app.post('/blog')
def create_blog(request: Blog):
    return {'data': f'Blog is created with title: {request.title}'}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)


