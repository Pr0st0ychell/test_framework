import pytest
from models.contact import ContactCreate
from api.contact_client import ContactApi

VALID_CONTACT = {
    "first_name": "Анна",
    "second_name": "Петрова",
    "phone": "+79001234567",
    "job_title": "Инженер"
}

class TestNameValidation:
    @pytest.mark.parametrize("field,value,expected_code", [
        ("first_name", "Ив", "too_short"),
        ("first_name", "А" * 16, "too_long"),
        ("first_name", "анна", "not_capitalized"),
        ("first_name", "Ан на", "multiple_spaces"),
        ("first_name", "-Анна", "dash_at_edge"),
        ("first_name", "Ан--на", "multiple_dashes"),
        ("first_name", "Анna", "invalid_chars"),
        ("first_name", "Анна1", "invalid_chars"),

        ("second_name", "И", "too_short"),
        ("second_name", "Ив" + "а" * 14, "too_long"),
        ("second_name", "иванов", "not_capitalized"),
        ("second_name", "Ив--анов", "multiple_dashes"),
        ("second_name", "-Иванов", "dash_at_edge"),
        ("second_name", "Иванов@", "invalid_chars"),
    ])
    def test_name_validation_1(self, field, value, expected_code):
        payload = VALID_CONTACT.copy()
        payload[field] = value

        contact = ContactCreate(**payload)
        response = ContactApi().create_contact(contact)

        # Проверяем статус
        assert response.status_code == 400

        # Проверяем заголовки
        validation_field = response.headers.get("X-Validation-Field")
        validation_code = response.headers.get("X-Validation-Code")

        # Если заголовков нет
        assert validation_field == field, f"Ожидал поле {field}, получил {validation_field}"
        assert validation_code == expected_code, f"Ожидал код {expected_code}, получил {validation_code}"