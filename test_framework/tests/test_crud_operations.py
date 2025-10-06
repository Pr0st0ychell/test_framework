from models.contact import ContactCreate, ContactResponse
from api.contact_client import ContactApi

def test_create_and_get_contact():
    api = ContactApi()
    contact_data = ContactCreate(
        first_name="Мария",
        second_name="Сидорова",
        phone="+79012345678",
        job_title="Аналитик"
    )

    # Создание
    create_resp = api.create_contact(contact_data)
    assert create_resp.status_code == 201

    # Парсим ответ в модель
    created = ContactResponse(**create_resp.json())
    create_resp.playload.first_name ==
    assert created.first_name == "Мария"
    contact_id = created.id

    # Получение по ID
    get_resp = api.get_contact_by_id(contact_id)
    assert get_resp.status_code == 200
    assert fetched.phone == "+79012345678"

    # Удаление
    delete_resp = api.delete_contact(contact_id)
    assert delete_resp.status_code == 204

    # Проверка, что удалён
    not_found = api.get_contact_by_id(contact_id)
    assert not_found.status_code == 404