from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
  return {"msg": "My First FastAPI Endpoint"}