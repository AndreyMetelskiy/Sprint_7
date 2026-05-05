from data.api_requests import ScooterAPI
import allure
import pytest

@allure.epic("Заказы")
class TestOrdersCreate:
    
    @allure.feature("Создание заказа")
    @allure.title("Проверка создания заказа с различными вариантами цветов: {colors}")
    @pytest.mark.parametrize("colors", [
        pytest.param(["BLACK"], id="black"),
        pytest.param(["GREY"], id="grey"),
        pytest.param(["BLACK", "GREY"], id="both_colors"),
        pytest.param([], id="no_color")
    ])
    def test_orders_create(self, colors):
        with allure.step(f"Отправка запроса на создание заказа с цветами: {colors}"):
            response = ScooterAPI.register_new_order(colors)
        
        with allure.step("Проверка статус-кода 201"):
            assert response.status_code == 201, f"Ожидался код 201, но пришел {response.status_code}"
        
        with allure.step("Проверка, что в ответе пришел track (число)"):
            track = response.json().get("track")
            assert isinstance(track, int), f"Track должен быть числом, а пришло: {type(track)}"