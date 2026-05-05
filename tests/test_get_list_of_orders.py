from data.api_requests import ScooterAPI
import allure

@allure.epic("Список заказов")
class TestGetListOrders:
    
    @allure.feature("Получение списка заказов")
    @allure.title("Проверка получения списка заказов")
    @allure.description("Проверка того, что API возвращает непустой список объектов-заказов")
    def test_list_of_orders(self):
        with allure.step("Запрос списка заказов через API"):
            response = ScooterAPI.get_orders_list_from_response()
            
        with allure.step("Проверка, что вернулся именно список"):
            assert isinstance(response, list), f"Ожидался список, но получен {type(response)}"
            
        with allure.step("Проверка, что список заказов не пуст"):
            assert len(response) > 0, "Список заказов пуст, ожидалось наличие хотя бы одного заказа"
            
        with allure.step("Проверка, что элементы списка являются объектами (словари)"):
            assert isinstance(response[0], dict), "Элемент списка заказов должен быть словарем"