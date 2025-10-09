import sys
sys.path.append('.')
import pytest
import string
import random
import requests
from urls import Url
from generators import generate_random_credentials

@pytest.fixture()
def generate_creating_user():  #создание уникального пользователя
    name, password, email = generate_random_credentials()
    payload = {
        'email': email,
        'password': password,
        'name': name
    }
   
    response = requests.post(Url.creating_user, json=payload)
    yield {
        'response': response,
        'payload': payload,
        'email': email,
        'password': password        
    }

    requests.delete(f'{Url.removing_user}')



@pytest.fixture()
def generate_login_user():  #создание и авторизация пользователя
    name, password, email = generate_random_credentials()
    register_payload = {
        'email': email,
        'password': password,
        'name': name
    }
    register_response = requests.post(Url.auth_register, json=register_payload)
     
    login_payload = {
        'email': email,
        'password': password
    }
    login_response = requests.post(Url.auth_login, json=login_payload)

    yield {
        'email': email,
        'password': password,
        'name': name,
        'register_response': register_response,
        'login_response': login_response
    }

    requests.delete(f'{Url.removing_user}')