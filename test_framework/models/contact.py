from pydantic import BaseModel

class ContactCreate(BaseModel):
    first_name: str
    second_name: str
    phone: str
    job_title: str

class ContactResponse(ContactCreate):
    id: int