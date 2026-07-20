from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
app = FastAPI()

# @app.post('/create_user/{user_id}')
# def create_user(user_id: int):
#     if user_id != 1:
#         raise HTTPException(
#             status_code = 404,
#             detail = "User not Found"
#         )
#     else:
#         return {
#             'id': 1,
#             'Name': 'Mohit'
#         }

class UserNotFoundException(Exception):
    def __init__(self, name:str):
        self.name = name

@app.get('/user/{user_name}')
def get_user(user_name:str):
    if user_name != 'Mohit':
        raise UserNotFoundException(user_name)
    else:
        return {
            'Name': 'Mohit',
            'Age': 27
        }
    
@app.exception_handler(UserNotFoundException)
def user_not_found_handler(request:Request, exc:UserNotFoundException) :
    return JSONResponse(
        status_code=404,
        content={
            "status": "Error",
            "message": f"User {exc.name} not Found"
        }
    )

students = []

@app.post('/create_student')
def create_student(student_name: str):
    students.append(student_name)
    return {
        'status': 'Student created successfully',
        'data': student_name
    }

@app.get('/get_student/{student_name}')
def get_student(student_name: str):
    if student_name not in students:
        raise UserNotFoundException(student_name)
    else:
        return {
            'Id': students.index(student_name),
            'Name': student_name
        }




