from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, computed_field
from typing import Literal, Dict, Annotated, Optional
import json

DATA_FILE = r'D:\Study Folder\Ayush ahirrao study Folder\FastApi\FastApi_Project\student.json'

def load_data():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

class Datavalidation(BaseModel):
    id: Annotated[str, Field(max_length=5, min_length=4, description='Enter the ID of student', examples=['S001'])]
    name: Annotated[str, Field(max_length=50, min_length=3, description='Enter the Name of student', examples=['Ayush Ahirrao'])]
    age: Annotated[int, Field(ge=15, le=26, description='Enter the Age of student', examples=[18])]
    gender: Literal['Male', 'Female', 'Other']
    branch: Literal['AI', 'CO', 'IT', 'EE', 'CE', 'ME']
    semester: Annotated[int, Field(ge=1, le=6, description='Enter the Semester', examples=[6])]
    marks: Dict[str, float] = Field(..., description='Enter the Marks', examples=[{"python": 88, "ml": 92, "math": 76}])
    attendance_percent: Annotated[float, Field(ge=0, le=100, description='Enter the Attendance Percentage (dont include % sign)', examples=[85.0])]

    @computed_field
    @property
    def total_marks(self) -> float:
        return round(sum(self.marks.values()), 2)

    @computed_field
    @property
    def percentage(self) -> float:
        return round(self.total_marks / len(self.marks), 2) if self.marks else 0.0

    @computed_field
    @property
    def grade(self) -> str:
        pct = self.percentage
        if pct >= 85:
            return "A+"
        elif pct >= 75:
            return "A"
        elif pct >= 60:
            return "B"
        elif pct >= 40:
            return "C"
        else:
            return "F"

    @computed_field
    @property
    def result(self) -> str:
        if self.marks and all(score >= 40 for score in self.marks.values()):
            return "Pass"
        return "Fail"

    @computed_field
    @property
    def is_eligible_for_exam(self) -> bool:
        return self.attendance_percent >= 75


class StudentUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None, min_length=3, max_length=50, description="Enter the Name of student", examples=["Ayush Ahirrao"])]
    age: Annotated[Optional[int], Field(default=None, ge=15, le=26, description="Enter the Age of student", examples=[18])]
    gender: Optional[Literal["Male", "Female", "Other"]] = None
    branch: Optional[Literal["AI", "CO", "IT", "EE", "CE", "ME"]] = None
    semester: Annotated[Optional[int], Field(default=None, ge=1, le=6, description="Enter the Semester", examples=[6])]
    marks: Optional[Dict[str, float]] = Field(default=None, description="Enter the Marks", examples=[{"python": 88, "ml": 92, "math": 76}])
    attendance_percent: Annotated[Optional[float], Field(default=None, ge=0, le=100, description="Enter the Attendance Percentage (don't include % sign)", examples=[85.0])]


app = FastAPI(title='Student Management API!!!', description='Here you are able to manage the students!')

@app.get('/')
def home():
    return {
        'message': 'Hello, Welcome to the Student Management API!!!'
    }

@app.get('/view/{id}')
def view(id: str):
    data = load_data()

    if id not in data:
        raise HTTPException(status_code=404, detail='Bro no student found with this id')
    return data[id]

@app.post('/add')
def add_student(student: Datavalidation):
    data = load_data()

    if student.id in data:
        raise HTTPException(status_code=400, detail='Student already exists with this id')

    data[student.id] = student.model_dump()
    save_data(data)
    return {'message': 'Student added successfully', 'student': data[student.id]}


@app.put('/update/{n_id}')
def update(n_id: str, student: StudentUpdate):
    data = load_data()

    if n_id not in data:
        raise HTTPException(status_code=404, detail='Bro id is not in the DB')

    updatestudent = data[n_id]
    updatedFields = student.model_dump(exclude_unset=True)
    updatestudent.update(updatedFields)

    updatestudent['id'] = n_id
    student_obj = Datavalidation(**updatestudent)
    data[n_id] = student_obj.model_dump()

    save_data(data)
    return {'message': 'Student updated successfully', 'student': data[n_id]} 

@app.delete('/remove/{id}')
def remove(id: str):
    data = load_data()
    if id not in data:
        raise HTTPException(status_code=404, detail='No student found with this id!!')

    del data[id]
    save_data(data)
    return {'message': f'Student {id} removed successfully'}