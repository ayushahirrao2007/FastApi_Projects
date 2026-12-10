from typing import Annotated, List, Optional
from pydantic import BaseModel, EmailStr, Field, computed_field


class data_validator(BaseModel):
    name: Annotated[str, Field(max_length=50)]
    age: Annotated[int, Field(ge=5, le=100)]
    allergies: Optional[Annotated[List[str], Field(max_length=3)]] = None
    email: Annotated[EmailStr, Field(min_length=9)]
    contact: Optional[str] = None
    weight: float  # in kg
    height: float  # in meters (e.g., 1.75)

    @computed_field
    @property
    def cal_bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)


def inser_data(patient: data_validator):
    print("data inserted sucessfully!!")
    print("BMI:", patient.cal_bmi)
    print("Serialized dict:", patient.model_dump())


patient = data_validator(
    name="ayush",
    age=18,
    allergies=["dust", "green vegitable"],
    email="ayushahirrao@gmail.com",
    weight=60,
    height=1.75,
)

inser_data(patient)