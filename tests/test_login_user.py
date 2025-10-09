import pytest
import allure
import requests
from urls import Url
from generators import generate_random_credentials
from data import ResponseCode

class TestLoginUser:
    @allure.title('Успешный запрос на авторизацию пользователя')
    def test_successful_login_user(self, generate_login_user):
        with allure.step('Получение успешного ответа запроса'):
            login_response = generate_login_user['login_response']
            email = generate_login_user['email']
            name = generate_login_user['name']
            assert login_response.status_code == 200
            response_data = login_response.json()
            assert response_data['success'] is True
            assert response_data['user']['email'] == email
            assert response_data['user']['name'] == name

    @allure.title('Если неправильно указать email при авторизации, запрос возвращает ошибку')
    def test_login_wrong_email(self, generate_login_user):
        with allure.step('Попытка входа с неверным email'):
            payload = {
                'email': 'wrong_email@example.com',
                'password': generate_login_user['password']
            }
            response = requests.post(Url.auth_login, json=payload)
            assert response.status_code == 401
            response_data = response.json()
            assert response_data == ResponseCode.responce_code_fielf_missing_login

    @allure.title('Если неправильно указать пароль при авторизации, запрос возвращает ошибку')
    def test_login_wrong_password(self, generate_login_user):
        with allure.step('Попытка входа с неверным паролем'):
            payload = {
                'email': generate_login_user['email'],
                'password': 'wrong_password123'
            }
            response = requests.post(Url.auth_login, json=payload)
            
            assert response.status_code == 401
            response_data = response.json()
            assert response_data == ResponseCode.responce_code_fielf_missing_login
            