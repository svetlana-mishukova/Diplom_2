import pytest
import allure
import requests
from urls import Url
from generators import generate_random_credentials
from data import ResponseCode

class TestCreatingUser:
    @allure.title('Успешный запрос на создание уникального пользователя')
    def test_successful_creating_user(self, generate_creating_user):
        with allure.step('уникального пользователя'):
            user = generate_creating_user
            response_data = user['response'].json()
            assert response_data.get('success') is True
            assert user['response'].status_code == 200
                        
    @allure.title('При создании двух одинаковых пользователей, запрос возвращает ошибку')
    def test_creating_two_identical_users(self, generate_creating_user):
        with allure.step('Создание пользователя'):
            payload = generate_creating_user['payload']
        with allure.step('Дублирование созданного пользователя'):    
            duplicate_payload = payload.copy()   
            duplicate_response = requests.post(Url.creating_user, json=duplicate_payload)
            assert duplicate_response.status_code == 403
            
    @allure.title('Если одно из обязательных полей не заполнено при создании пользователя, запрос возвращает ошибку')
    @pytest.mark.parametrize('field, value', [('name', None),  ('email', None)])
    def test_field_missing(self, field, value):        
        with allure.step('Генерирование рандомных данных'):
            credentials = generate_random_credentials()
            random_name, random_email = credentials[:2]
        with allure.step('Создание payload с валидными данными'):
            payload = {'name': random_name, 'email': random_email}
            payload[field] = value
        with allure.step('Отправление запроса на создание пользователя, при незаполнении одного из обязательных полей'):
            response = requests.post(Url.creating_user, json=payload)
            assert response.status_code == 403
            