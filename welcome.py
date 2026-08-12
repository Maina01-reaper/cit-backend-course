from fastapi import FastAPI
app = FastAPI()

@app.get("/welcome/{name}")
def get_welcome(name:str):
  return{"message" :f"welcome {name}"}