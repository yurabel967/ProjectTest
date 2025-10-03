import sys
import os

# Добавляем родительскую директорию в путь для импортов
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import allure
import pytest

from utils.api_client import ApiClient

BASE_URL = "https://petstore.swagger.io"
pet_id = 7691
pet_name = "Candy"
new_pet_name = "Kruzik"

@pytest.fixture
def api_client():
    return ApiClient(BASE_URL)

# Тест 1. Создание питомца
@allure.feature("[api test] Создание питомца")
@allure.story("Позитивный тест")
def test_create_pet(api_client):
    with allure.step("Тело запроса на создание питомца"):
      data = {
        "id": pet_id,
        "name": pet_name,
        "photoUrls": ["http://example.com/photo.jpg"],
        "status": "available"
      }

    with allure.step("Отправить POST запрос"):
     response = api_client.post("/v2/pet", data=data)

     assert response.status_code == 200
     assert response.json()["name"] == pet_name

# Тест 2. Получение питомца по его id
@allure.feature("[api test] Получение питомца по его id")
@allure.story("Позитивный тест")
def test_get_pet(api_client):
    with allure.step("Отправить GET запрос"):
     response = api_client.get(f"/v2/pet/{pet_id}")

    with allure.step("Проверка ответа"):
     assert response.status_code == 200
     assert response.json()["id"] == pet_id

# Тест 3. Обновить данные питомца
@allure.feature("[api test] Обновить данные питомца")
@allure.story("Позитивный тест")
def test_update_pet(api_client):
    with allure.step("Обновленные данные питомца"):
     data = {
        "id": pet_id,
        "name": new_pet_name,
        "status": "available"
    }

    with allure.step("Отправить PUT запрос"):
     response = api_client.put("/v2/pet", data=data)

    with allure.step("Проверка ответа"):
     assert response.status_code == 200
     assert response.json()["name"] == new_pet_name

# Тест 4. Удалить питомца
@allure.feature("[api test] Удалить питомца")
@allure.story("Позитивный тест")
def test_delete_pet(api_client):
    with allure.step("Отправить DELETE запрос"):
     response = api_client.delete(f"/v2/pet/{pet_id}")

    with allure.step("Проверка ответа"):
     assert response.status_code == 200

# Тест 5. Поверка несуществующего id
@allure.feature("[api test] Получение питомца по его id")
@allure.story("Негативный тест")
def test_get_pet_negative(api_client):
    with allure.step("Отправить GET запрос"):
     response = api_client.get(f"/v2/pet/999333")

    with allure.step("Проверка ответа"):
     assert response.status_code == 404, "Ожидалась ошибка 404"