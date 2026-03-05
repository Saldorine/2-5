from src.models.exceptions import NegativePriceError, InsufficientStockError


class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity


        if self.price < 0:
            raise NegativePriceError('Ошибка валидации: Цена не может быть отрицательной')


    def sell(self, amount):
        if self.quantity < amount:
            raise InsufficientStockError(
                f"Товара недостаточно. На складе: {self.quantity}, требуется: {amount}"
            )
        self.quantity = self.quantity - amount


    def get_total_price(self):
        return self.price * self.quantity


    def __str__(self):
        return f'Товар: {self.name}, Цена: {self.price} руб., Количество: {self.quantity}'


    def __repr__(self):
        return f'Product(\'{self.name}\', {self.price}, {self.quantity})'


    def __lt__(self, other):
        return self.price < other.price


    def __eq__(self, other):
        return self.price == other.price and self.name == other.name