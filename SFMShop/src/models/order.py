from src.models.exceptions import InvalidOrderError


class Order:
    def __init__(self, order_id, user, products):
        if not products:
            raise InvalidOrderError("Заказ невалиден: пустой список товаров")

        self.order_id = order_id
        self.user = user
        self.products = products
        self.total = self.calculate_total()



    def calculate_total(self):
        total = 0
        for product in self.products:
            total += product.get_total_price()

        return total


    def add_product(self, product):
        try:
            if product not in self.products:
                raise KeyError("Товар не найден в списке")
        except KeyError as e:
            print("Ошибка при создании заказа:", e)


    def __str__(self):
        return f'Заказ #{self.order_id} на сумму {self.total} руб. (Пользователь: {self.user})'