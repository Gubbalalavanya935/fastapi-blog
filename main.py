from fastapi import FastAPI

app = FastAPI()   # 👈 THIS is the key fix

@app.get("/")
def index():
    return {'data': {'name': 'Lavanya'}}

@app.get('/about')
def about():
    return{'data': {'about page'}}
         
