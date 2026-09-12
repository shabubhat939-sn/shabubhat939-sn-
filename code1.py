from fastapi import FastAPI              
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    age: int
    
@app.get('/user')
def user(data:User):
    return{
        'name': 'hoor',
        'age': 23
    }