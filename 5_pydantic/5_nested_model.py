from typing import Annotated, List, Optional
from pydantic import BaseModel, EmailStr, Field, computed_field


class address(BaseModel):
    city: str
    state: str
    pin: int


class data_validator(BaseModel):
    name: Annotated[str, Field(max_length=50)]
    age: Annotated[int, Field(ge=5, le=100)]
    allergies: Optional[Annotated[List[str], Field(max_length=3)]] = None
    email: Annotated[EmailStr, Field(min_length=9)]
    contact: Optional[str] = None
    address: address  



def inser_data(patient: data_validator):
    print("data inserted sucessfully!!")
    print("City:", patient.address.city)  
   


patient = data_validator(
    name="ayush",
    age=18,
    allergies=["dust", "green vegitable"],
    email="ayushahirrao@gmail.com",
    address={"city": "nsk", "state": "maharashtra", "pin": 422010},
)

inser_data(patient)