from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
app = FastAPI()
url = "/student/"
class Student(BaseModel):
  name :str
  id  : int
  age : int
  course : str

students=[]

@app.post(url)
def addStudent(student:Student):
    students.append(student)
    return {"message":"add student successfully"}

@app.get("/students/")
def getall():
   return students
@app.put("/{student-id}")
def update(student_id:int,student:Student):
   for index,student in enumerate(students):
      if student.id == student_id:
         student[index] = student
      return {"message":"student updated!"}
   raise HTTPException (status_code=404 ,detail="student not found")
@app.delete("/students/{student-id}")
def delete(student_id:int):
   for index,student in enumerate(students):
      if student.id == student_id:
         students.pop(index)
      return {"message":"student deleted!"}
   raise HTTPException (status_code=404 ,detail="student not found")

      
