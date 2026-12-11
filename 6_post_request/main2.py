import json
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal
from fastapi import FastAPI, HTTPException

FILE_PATH = r"D:\Study Folder\Ayush ahirrao study Folder\FastApi\6_post_request\patient.json"


class data_validator(BaseModel):
    name: Annotated[str, Field(..., max_length=50, min_length=3, description='Enter first and last name', examples=['ayush ahirrao'])]
    city: Annotated[str, Field(..., max_length=50, min_length=3, description='Enter the City name here', examples=['Nashik'])]
    age: Annotated[int, Field(..., gt=0, le=100, description='Enter the age here', examples=[19])]
    gender: Annotated[Literal['male', 'female', 'other'], Field(..., description='Enter the Gender', examples=['male'])]
    height: Annotated[float, Field(..., gt=0, le=2.5, description='Enter Height in meters', examples=[1.75])]
    weight: Annotated[float, Field(..., gt=0, le=150, description='Enter weight in kg', examples=[60.5])]

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)

    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return 'underweight'
        elif self.bmi < 25:
            return 'normal'
        elif self.bmi < 30:
            return 'overweight'
        else:
            return 'obese'


def load_data():
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

app = FastAPI()

@app.get('/')
def home():
    return 'Welcome to the patient management system!!!'


@app.get('/view/{name}')
def view(name: str):
    data = load_data()

    for patient in data:
        if patient['name'].lower() == name.lower():
            return {
                'name': patient['name'],
                'city': patient['city'],
                'age': patient['age'],
                'gender': patient['gender'],
                'height': patient['height'],
                'weight': patient['weight'],
                'bmi': patient['bmi'],
                'verdict': patient['verdict']
            }

    raise HTTPException(
        status_code=404,
        detail='No patient available!'
    )


@app.post('/add_patient', status_code=201)
def add_patient(patient: data_validator):
    data = load_data()

    # Prevent duplicate patient names
    for existing_patient in data:
        if existing_patient['name'].lower() == patient.name.lower():
            raise HTTPException(
                status_code=400,
                detail='Patient already exists'
            )

    # Convert Pydantic model into a dictionary
    patient_dict = patient.model_dump()

    # Append the new patient dictionary to the list
    data.append(patient_dict)

    save_data(data)

    return {
        'message': 'Patient added successfully',
        'patient': patient_dict
    }
