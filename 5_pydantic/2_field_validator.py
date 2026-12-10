from typing import Annotated, List
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field, ValidationError, field_validator


class data_validation(BaseModel):
    name: Annotated[str, Field(min_length=3, max_length=50)]
    age: Annotated[int, Field(ge=5, le=100)]
    allergies: Annotated[List[str], Field(max_length=5)]
    mail: Annotated[EmailStr, Field(min_length=10)]

    @field_validator("mail")
    @classmethod
    def mail_validator(cls, value):  
        valid_domains = ["gmail.com", "sbi.com", "linkedin.com"]

        domain = value.split("@")[-1]

        if domain not in valid_domains:
            raise ValueError("not a valid domain broooo!!!")
        return value

    @field_validator("name")
    @classmethod
    def name_transformer(cls, value):
        return value.upper()


def insert_data(patient: data_validation):
    print("Inserted successfully!!!")


patient = data_validation(
    name="ayush",
    age="18",
    allergies=["turmaric", "Dust"],
    mail="ayushahirrao4@gmail.com",
)
insert_data(patient)
print(patient.name)  # Outputs: AYUSH