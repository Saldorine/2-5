from src.models.product import Product
from src.models.order import Order
from src.models.exceptions import (
    ValidationError, BusinessLogicError, SFMShopException
)


try:
    product = Product("Ноутбук", -50000, 10)
except ValidationError as e:
    print("Ошибка валидации:", e)

try:
    product = Product("Ноутбук", 50000, 10)
    product.sell(100)
except BusinessLogicError as e:
    print("Ошибка бизнес-логики:", e)

try:
    order = Order(1, "Иван", [])
except BusinessLogicError as e:
    print("Ошибка бизнес-логики:", e)