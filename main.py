import uuid

import numpy as np
from fastapi import FastAPI, Path, HTTPException,Query
from typing import List

import json
from typing import List,Dict,Optional,Annotated
from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field


app = FastAPI()

class Patient(BaseModel):
    @field_validator("email")
    @classmethod
    def validate(cls, value):
        email_list = ["tatasteel.com","hdfc.com"]
        email_value = value.split("@")[-1]
        if email_value not in email_list:
            raise ValueError("Invalid email address")
        return value

    name: str
    age: Annotated[int, Field(gt=0,lt=100,description="Patient age",examples=[14,45,2])]
    email: EmailStr
    url: AnyUrl
    allergies: Optional[List[str]]= Field(default=None, max_length=5)
    contact_details: Dict[str, str]

    @model_validator(mode="after")
    @classmethod
    def validate(cls, value):
        if value.age>25:
            raise ValueError("Invalid age")
        else:
            return value

    @computed_field
    @property
    def bmi(self) -> float:
        return (self.age/100)


patient_info = {
    "name": "ABC",
    "age": 10,
    "email": "ayushagrawa@tatasteel.com",
    "url": "https://www.google.com",
    "contact_details": {"email":"abc@gmail","phone":"596563"}
}

patient1 = Patient(**patient_info)

def patient_insert(patient: Patient):
    for i in patient:
        print(i[0]," : ",i[1])


patient_insert(patient1)
print(patient1.bmi)


