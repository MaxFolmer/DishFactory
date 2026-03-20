from abc import ABC, abstractmethod
from typing import List


class Dish(ABC):
    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def get_price(self) -> float:
        pass

    def __str__(self):
        return f"{self.get_name()} ({self.get_price()} руб.)"

    def to_dict(self):
        return {"name": self.get_name(), "price": self.get_price()}


class Pizza(Dish):
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def get_name(self):
        return f"Пицца {self.name}"

    def get_price(self):
        return self.price


class Sushi(Dish):
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def get_name(self):
        return f"Суши {self.name}"

    def get_price(self):
        return self.price


class Burger(Dish):
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def get_name(self):
        return f"Бургер {self.name}"

    def get_price(self):
        return self.price


class Salad(Dish):
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def get_name(self):
        return f"Салат {self.name}"

    def get_price(self):
        return self.price

class Drink(Dish):
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def get_name(self):
        return f"Напиток {self.name}"

    def get_price(self):
        return self.price


class DishFactory:
    @staticmethod
    def create_dish(dish_type: str, name: str, price: float) -> Dish:
        types = {
            "pizza": Pizza,
            "sushi": Sushi,
            "burger": Burger,
            "salad": Salad,
            "drink": Drink
        }
        cls = types.get(dish_type.lower())
        if cls:
            return cls(name, price)
        raise ValueError(f"Неизвестный тип блюда: {dish_type}")



class ComboMeal(Dish):
    def __init__(self):
        self.components: List[Dish] = []
        self.discount = 0.9

    def add_item(self, dish: Dish):
        if dish:
            self.components.append(dish)

    def get_name(self) -> str:
        names = [d.get_name() for d in self.components]
        return f"Комбо-обед [{', '.join(names)}]"

    def get_price(self) -> float:
        total = sum(d.get_price() for d in self.components)
        return round(total * self.discount, 2)


class ComboMealBuilder:
    def __init__(self):
        self._combo = ComboMeal()

    def add_main(self, dish: Dish):
        self._combo.add_item(dish)
        return self

    def add_drink(self, dish: Dish):
        self._combo.add_item(dish)
        return self

    def add_dessert(self, dish: Dish):
        self._combo.add_item(dish)
        return self

    def build(self) -> ComboMeal:
        result = self._combo
        self._combo = ComboMeal()
        return result
