
import allure
from data.api_requests import ScooterAPI


@allure.epic("Регистрация курьера")
class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    @allure.description("Проверка, что курьера можно создать со всеми обязательными полями")
    def test_courier_created(self, delete_courier_after):
        with allure.step("Генерация данных курьера"):
            payload = ScooterAPI.generate_courier_payload()
        
        with allure.step("Отправка запроса на создание курьера"):
            response = ScooterAPI.create_courier(payload)
            delete_courier_after.append(payload)
        
        with allure.step("Проверка статус-кода и тела ответа"):
            assert response.status_code == 201
            assert response.json() == {"ok": True}

    @allure.title("Ошибка при создании двух одинаковых курьеров")
    def test_cannot_create_two_identical_couriers(self, delete_courier_after):
        with allure.step("Создание первого курьера"):
            payload = ScooterAPI.generate_courier_payload()
            ScooterAPI.create_courier(payload)
            delete_courier_after.append(payload)
        
        with allure.step("Попытка создания точно такого же курьера"):
            response = ScooterAPI.create_courier(payload)
        
        with allure.step("Проверка ошибки 409"):
            assert response.status_code == 409

    @allure.title("Ошибка при создании курьера с уже существующим логином")
    def test_error_if_create_two_identical_logins(self, delete_courier_after):
        with allure.step("Создание первого курьера"):
            payload_1 = ScooterAPI.generate_courier_payload()
            ScooterAPI.create_courier(payload_1)
            delete_courier_after.append(payload_1)
        
        with allure.step("Подготовка данных второго курьера с тем же логином"):
            payload_2 = ScooterAPI.generate_courier_payload()
            payload_2["login"] = payload_1["login"]
        
        with allure.step("Попытка регистрации второго курьера"):
            response = ScooterAPI.create_courier(payload_2)
            if response.status_code == 201:
                delete_courier_after.append(payload_2)
        
        with allure.step("Проверка сообщения об ошибке"):
            assert response.status_code == 409
            assert "Этот логин уже используется" in response.json().get("message", "")

    @allure.title("Успешное создание курьера только с обязательными полями")
    def test_create_courier_only_required_fields(self, delete_courier_after):
        with allure.step("Подготовка payload (только login и password)"):
            full_payload = ScooterAPI.generate_courier_payload()
            payload = {
                "login": full_payload["login"],
                "password": full_payload["password"]
            }
        
        with allure.step("Запрос на создание курьера"):
            response = ScooterAPI.create_courier(payload)
            delete_courier_after.append(payload)
        
        with allure.step("Проверка успешного создания"):
            assert response.status_code == 201
            assert response.json() == {"ok": True}

    @allure.title("Ошибка при создании курьера без логина")
    def test_create_without_login(self):
        with allure.step("Подготовка payload без поля login"):
            full_payload = ScooterAPI.generate_courier_payload()
            payload = {"password": full_payload["password"]}
        
        with allure.step("Запрос на создание"):
            response = ScooterAPI.create_courier(payload)
        
        with allure.step("Проверка ошибки 400"):
            assert response.status_code == 400
            assert "Недостаточно данных" in response.json().get("message", "")

    @allure.title("Ошибка при создании курьера без пароля")
    def test_create_without_password(self):
        with allure.step("Подготовка payload без поля password"):
            full_payload = ScooterAPI.generate_courier_payload()
            payload = {"login": full_payload["login"]}
        
        with allure.step("Запрос на создание"):
            response = ScooterAPI.create_courier(payload)
        
        with allure.step("Проверка ошибки 400"):
            assert response.status_code == 400
            assert "Недостаточно данных" in response.json().get("message", "")