from fastapi import FastAPI
from typing import List, Annotated, Optional, Dict
from pydantic import BaseModel, Field, EmailStr, field_validator, model_validator

class data_validator(BaseModel):
    name : Annotated[str, Field(max_length=50)]
    age : Annotated[int, Field(ge=5, le=100)]
    allergies : Optional[Annotated[List[str], Field(max_length=3)]] = None
    email : Annotated[EmailStr, Field(min_length=9)]
    contact : Optional[int] = None

    #we use model validator when we have to work on multiple fields that time we uses the model validator!!!
    @model_validator(mode="after")
    def must_contact(self):
        if self.age > 50:
            if not self.contact or len(self.contact) < 10:
                raise ValueError("Please provide a valid 10-digit contact number")
        return self
    
def inser_data(patient: data_validator):
    print('data inserted sucessfully!!')


patient = data_validator(name='ayush', age=8, allergies=['dust', 'green vegitable'], email='ayushahirrao@gmail.com')

inser_data(patient)
