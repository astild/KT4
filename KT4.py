class User:
    _total = 0

    def __init__(self, name, login, password, level):
        self._name = name
        self._login = login
        self._password = password
        self._level = level
        User._total += 1

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def login(self):
        return self._login

    @login.setter
    def login(self, value):
        print("Невозможно изменить логин!")

    @property
    def password(self):
        return "******"

    @password.setter
    def password(self, value):
        self._password = value

    def display(self):
        print(f"Пользователь: {self._name}, Логин: {self._login}")

    def __lt__(self, other):
        return self._level < other._level

    def __gt__(self, other):
        return self._level > other._level

    def __eq__(self, other):
        return self._level == other._level

    def __getattr__(self, name):
        print(f"Неизвестное свойство {name}")

    @classmethod
    def get_count(cls):
        return cls._total


class SuperUser(User):
    _total = 0

    def __init__(self, name, login, password, role, level):
        super().__init__(name, login, password, level)
        self._role = role
        User._total -= 1  # Корректировка счетчика
        SuperUser._total += 1

    @property
    def role(self):
        return self._role

    @role.setter
    def role(self, value):
        self._role = value

    def display(self):
        print(f"Администратор: {self.name}, Логин: {self.login}")

    @classmethod
    def get_count(cls):
        return cls._total


# Создание объектов
user1 = User('Paul McCartney', 'paul', '1234', 3)
user2 = User('George Harrison', 'george', '5678', 2)
user3 = User('Richard Starkey', 'ringo', '8523', 3)
admin = SuperUser('John Lennon', 'john', '0000', 'admin', 5)

# Тестирование методов
user1.display()
admin.display()

print(f'Обычных пользователей: {User.get_count()}')
print(f'Суперпользователей: {SuperUser.get_count()}')

# Сравнение пользователей
print(user1 < user2)
print(admin > user3)
print(user1 == user3)

# Тестирование свойств
user3.name = 'Ringo Starr'
user1.password = 'Pa$$w0rd'

print(user3.name)
print(user2.password)
print(user2.login)

user2.login = 'geo'  # Вызовет сообщение об ошибке
print(user1.grade)   # Вызовет __getattr__
admin.grade = 10     # Вызовет __getattr__