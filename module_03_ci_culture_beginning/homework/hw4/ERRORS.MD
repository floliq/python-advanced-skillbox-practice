# Исправления в классе Person
+ Импортирование datetime из модуля datetime
```python
import datetime
```

+ Конструктор __init__. Необходимо заменить address="" на address=None
```python
def __init__(self, name: str, year_of_birth: int, address: str = None) -> None:
    self.name: str = name
    self.yob: int = year_of_birth
    self.address: str = address
```

+ Метод get_age. Исправил формулу по определению возраста (поменял местами now.year и self.yob)
```python
def get_age(self):
    now: datetime.datetime = datetime.datetime.now()
    return now.year - self.yob
```

+ Метод set_age. Ошибка в присвоении имени
```python
def set_name(self, name: str) -> None:
    self.name = name
```

+ Метод set_address. Ошибка в присвоении адреса
```python
def set_address(self, address: str) -> None:
    self.address = address
```

+ Метод проверки бездомности, изменения в docstring
```python
def is_homeless(self) -> bool:
    '''
    Метод проверки бездомности
    '''
    return self.address is None
```

>> **Можно упростить код геттерами и сеттерами и использовать инкапсуляцию**