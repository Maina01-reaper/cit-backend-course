from fastapi import FastAPI

app = FastAPI(title="My world")
@app.get("/")
def read_root():
  return{"messege": "hello reaper"}

@app.get("/books")
def get_books(genre:str, number:int):
  return{"genre":genre, "number":number}

@app.get('/bags/{bag_id}')
def get_bags(bag_id: int):
   return{"bags":bag_id, "name": f"reaper |{bag_id}"}

@app.get('/shoes/{shoes_id}')
def get_shoes(shoes_id: str):
   return{"shoes":shoes_id, "beatricestores": f"Reaper |{shoes_id}"}