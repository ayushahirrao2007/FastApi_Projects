import json
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
from fastapi import FastAPI, HTTPException

FILE_PATH = r"D:\Study Folder\Ayush ahirrao study Folder\FastApi\8_Delete_request\patient.json"


class Patient(BaseModel):
    id: Annotated[str, Field(..., description='Patient ID', examples=['P006'])]
    name: Annotated[str, Field(..., max_length=50, min_length=3, description='Enter first and last name', examples=['Ayush Ahirrao'])]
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
            return 'Underweight'
        elif self.bmi < 25:
            return 'Normal'
        elif self.bmi < 30:
            return 'Overweight'
        else:
            return 'Obese'


class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None, max_length=50, min_length=3)]
    city: Annotated[Optional[str], Field(default=None, max_length=50, min_length=3)]
    age: Annotated[Optional[int], Field(default=None, gt=0, le=100)]
    gender: Annotated[Optional[Literal['male', 'female', 'other']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0, le=2.5)]
    weight: Annotated[Optional[float], Field(default=None, gt=0, le=150)]


def load_data():
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


app = FastAPI()


@app.get('/')
def home():
    return {'message': 'Welcome to patient management system!!!'}


@app.get('/view/{patient_id}')
def view(patient_id: str):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(
            status_code=404,
            detail='Patient is not available, you can add the patient'
        )

    return data[patient_id]


@app.post('/add_patient', status_code=201)
def add_patient(patient: Patient):
    data = load_data()

    if patient.id in data:
        raise HTTPException(
            status_code=400,
            detail='Patient ID already exists'
        )

    patient_dict = patient.model_dump(exclude={'id'})
    data[patient.id] = patient_dict
    save_data(data)

    return {
        'message': 'Patient added successfully',
        'patient_id': patient.id,
        'patient': patient_dict
    }


@app.put('/edit/{patient_id}')
def update_patient(patient_id: str, patient_update: PatientUpdate):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')

    # 1. Grab existing patient record by ID
    existing_patient = data[patient_id]

    # 2. Extract only the fields sent in the request
    updated_fields = patient_update.model_dump(exclude_unset=True)

    # 3. Merge updates into the existing dictionary
    existing_patient.update(updated_fields)

    # 4. Re-validate with Patient model so bmi & verdict recalculate
    existing_patient['id'] = patient_id
    validated_patient = Patient(**existing_patient)

    # 5. Save back without duplicating 'id' inside the inner dict
    data[patient_id] = validated_patient.model_dump(exclude={'id'})
    save_data(data)

    return {
        'message': 'Patient updated successfully',
        'patient_id': patient_id,
        'patient': data[patient_id]
    }

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id : str):

    data = load_data()

    if patient_id not in data:
        raise HTTPException(404, detail='No patient found with this id')

    del data[patient_id]

    save_data(data)

    return 'Patient deleted sucessfully!!!'