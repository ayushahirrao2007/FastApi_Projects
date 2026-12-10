from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Optional, Annotated

class data_validation(BaseModel):
    name: Annotated[str, Field(max_length=50,title='name of the student', description='enter the name of the student bro here', examples=['ayush', 'amitbhai', 'ajjubhai'])]
    age: int = Field(gt=5, le=100, strict=True)
    allergies: Optional[List[str]] = Field(max_length=50, default= None) 
    mail: Optional[EmailStr] = None
    linkdin_url: Optional[AnyUrl] = None

def insert_student(patient: data_validation):
    print('patient inserted successfully!!!')

patient = data_validation(name='ayush', age=18, allergies=['sardi', 'khassi'], mail='hashdjakhsd@gmail.com')
insert_student(patient)