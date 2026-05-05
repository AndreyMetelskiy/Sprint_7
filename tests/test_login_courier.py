import pytest
import allure
from data.api_requests import ScooterAPI

@allure.epic("Авторизация курьера")
class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    def test_courier_can_login(self, courier_data):
        with allure.step("Отправка запроса на логин с корректными данными"):
            response = ScooterAPI.login_courier(courier_data)
        
        with allure.step("Проверка статус-кода 200 и наличия ID"):
            assert response.status_code == 200
            assert response.json().get("id") is not None

    @allure.title("Ошибка авторизации без поля login")
    def test_login_without_login_data(self, courier_data):
        with allure.step("Подготовка данных: только пароль"):
            login_data = {"password": courier_data["password"]}
        
        with allure.step("Отправка запроса на логин"):
            response = ScooterAPI.login_courier(login_data)
        
        with allure.step("Проверка ошибки 400"):
            assert response.status_code == 400

    @allure.title("Ошибка авторизации без поля password")
    def test_login_without_password_data(self, courier_data):
        with allure.step("Подготовка данных: только логин"):
            login_data = {"login": courier_data["login"]}
        
        with allure.step("Отправка запроса на логин"):
            response = ScooterAPI.login_courier(login_data)
        
        with allure.step("Проверка ошибки 400"):
            assert response.status_code == 400

    @allure.title("Ошибка авторизации с некорректным логином")
    def test_login_with_login_data_incorrect(self, courier_data):
        with allure.step("Подготовка данных с неверным логином"):
            login_data = {
                "login": courier_data["login"] + "_incorrect",
                "password": courier_data["password"]
            }
        
        with allure.step("Отправка запроса на логин"):
            response = ScooterAPI.login_courier(login_data)
        
        with allure.step("Проверка ошибки 404"):
            assert response.status_code == 404

    @allure.title("Ошибка авторизации с некорректным паролем")
    def test_login_with_password_data_incorrect(self, courier_data):
        with allure.step("Подготовка данных с неверным паролем"):
            login_data = {
                "login": courier_data["login"],
                "password": courier_data["password"] + "_incorrect"
            }
        
        with allure.step("Отправка запроса на логин"):
            response = ScooterAPI.login_courier(login_data)
        
        with allure.step("Проверка ошибки 404"):
            assert response.status_code == 404