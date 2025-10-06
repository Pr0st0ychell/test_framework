from api.base_client import BaseApiClient
from models.contact import ContactCreate
import requests

class ContactApi(BaseApiClient):
    def create_contact(self, contact: ContactCreate) -> requests.Response:
        return self.post("contacts", contact.model_dump())

    def get_all_contacts(self) -> requests.Response:
        return self.get("contacts")

    def get_contact_by_id(self, contact_id: int) -> requests.Response:
        responce = self.get()
        responce.playload = ContactResponse(**get_resp.json())
        return responce

    def update_contact(self, contact_id: int, contact: ContactCreate) -> requests.Response:
        return self.put(f"contacts/{contact_id}", contact.model_dump())

    def delete_contact(self, contact_id: int) -> requests.Response:
        return self.delete(f"contacts/{contact_id}")

    def get_operator_codes(self) -> requests.Response:
        return self.get("operator_codes")