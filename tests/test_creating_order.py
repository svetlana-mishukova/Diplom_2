import pytest
import allure
import requests
from urls import Url
from generators import generate_random_credentials
from data import ResponseCode

class TestCreatingOrder:
    @allure.title('Успешное создание заказа при авторизации пользователя')
    def test_creating_order_with_auth(self, generate_login_user):
        with allure.step('Автризация пользвателя'):
            login_response = generate_login_user['login_response']
            token = login_response.json()['accessToken']
            headers = {'Authorization': f'Token {token}'}

            valid_ingredients = [
            "60d3463f7034a000269f45e8",
            "60d3463f7034a000269f45ea"
        ]
        
            payload = {
            'ingredients': valid_ingredients
        }
        with allure.step('Отправление запроса по созданию заказа'):
            response = requests.post(Url.creating_order, json=payload, headers=headers)
        with allure.step('Получение успешного ответа запроса по созданию заказа'):
            assert response.status_code == 200
            response_data = response.json()
            assert response_data.get('success') is True
            assert 'name' in response_data
            assert 'order' in response_data
            assert 'number' in response_data['order']
                 
    @allure.title('Создание заказа без авторизации пользователя')
    def test_creating_order_without_auth(self):
        valid_ingredients = [
            "60d3463f7034a000269f45e8",
            "60d3463f7034a000269f45ea"
        ]
        
        payload = {
            'ingredients': valid_ingredients
        } 
        with allure.step('Отправление запроса по созданию заказа без авторизации'):
            response = requests.post(Url.creating_order, json=payload)
        with allure.step('Получение ошибки запроса по созданию заказа'):
            response_data = response.json()
            assert response_data['success'] is False

    @allure.title('Успешное создание заказа с ингредиентами')
    def test_creating_order_with_ingredients(self, generate_login_user):
        with allure.step('Автризация пользвателя'):
            login_response = generate_login_user['login_response']
            token = login_response.json()['accessToken']
            headers = {'Authorization': f'Token {token}'}

            valid_ingredients = [
            "60d3463f7034a000269f45e8",
            "60d3463f7034a000269f45ea"
        ]
        
            payload = {
            'ingredients': valid_ingredients
        }
        with allure.step('Отправление запроса по созданию заказа'):
            response = requests.post(Url.creating_order, json=payload, headers=headers)
        with allure.step('Получение успешного ответа запроса по созданию заказа с ингредиентами'):
            assert response.status_code == 200
            response_data = response.json()
            assert response_data.get('success') is True
            assert 'name' in response_data
            assert 'order' in response_data
            assert 'number' in response_data['order']
                 
    @allure.title('Создание заказа без ингредиентов')
    def test_creating_order_without_ingredients(self, generate_login_user):
        with allure.step('Автризация пользвателя'):
            login_response = generate_login_user['login_response']
            token = login_response.json()['accessToken']
            headers = {'Authorization': f'Token {token}'}

            payload = {}
        with allure.step('Отправление запроса по созданию заказа'):
            response = requests.post(Url.creating_order, json=payload, headers=headers)
        with allure.step('Получение ошибки запроса по созданию заказа без ингредиентов'):
            assert response.status_code == 400
            response_data = response.json()
            assert response_data['success'] is False
          
    @allure.title('Создание заказа с неверным хешем ингредиентов')
    def test_creating_order_with_invalid_ingredient(self, generate_login_user):
        with allure.step('Автризация пользвателя'):
            login_response = generate_login_user['login_response']
            token = login_response.json()['accessToken']
            headers = {'Authorization': f'Token {token}'}    

            invalid_ingredients = [
           '60d3b41abdacab026a733c',  # недостаточное количество символов
           '609646e4d333916e002767b28700',  # лишнее количество символов
           'abcdefghijklmnopqrstuvwx',  # только буквы
           '123456789012345678901234'   # только цифры
        ]
        
            payload = {
           'ingredients': invalid_ingredients
        } 
            
        with allure.step('Отправление запроса по созданию заказа'):
            response = requests.post(Url.creating_order, json=payload, headers=headers)
        with allure.step('Получение ошибки запроса по созданию заказа с неверным хешем ингредиентов'):
            assert response.status_code == 500
            response_data = response.json()
            assert response_data['success'] is False