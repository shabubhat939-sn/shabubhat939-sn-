from fastapi import FastAPI

app = FastAPI()

students = {
    'S001':{'name':'hoor', 'marks': 85, 'grade': 'A'},
    'S002':{'name':'shubu', 'marks': 98, 'grade': 'A+'},
    'S003':{'name':'aman', 'marks': 76, 'grade': 'B'},
}

@app.get('/student/{student_id}')
def get_student(student_id:str):
    return students[student_id]
