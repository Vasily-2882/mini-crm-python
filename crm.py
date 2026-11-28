from secrets import choice


class Order():
    def __init__(self, title, price):
        self.title = title
        self.price = price
        self.status = "В процессе "
    def complete(self):
        self.status = "Выполнен "
    def __str__(self):
        return f"Заказ: {self.title} | Цена: {self.price} | Прогресс: {self.status}"
class Client():
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.orders = []
    def add_orders(self, order):
        self.orders.append(order)
    def total_spent(self):
        total = 0
        for order in self.orders:
            total += order.price
        return total
    def __str__(self):
        return f"Клиент: {self.name} | ({self.phone}) | Заказов: {len(self.orders)} | Сумма: {self.total_spent()} руб. "
import pickle
class CRM():
    def __init__(self):
        self.clients = []
    def add_client(self, client):
        self.clients.append(client)
    def find_client(self, name):
        for client in self.clients:
            if client.name.lower() == name.lower():
                return client
        return None
    def total_reveenue(self):
        revenue = 0
        for client in self.clients:
            revenue += client.total_spent()
        return revenue
    def save_data(self, failname = "crm_data.dat"):
        file = open(failname, "wb")
        pickle.dump(self.clients, file)
        file.close()
        print("Данные успешно сохранены ")
    def load_data(self, failname = "crm_data.dat"):
        try:
            file = open(failname, "rb")
            self.clients = pickle.load(file)
            file.close()
        except FileNotFoundError:
            print("Файл с базой пока не создан. Начинаемс чистого листа. ")
system = CRM()
system.load_data()
while True:
    choice = input("Выбор действий ")
    if choice == "1":
        name = input("Имя клиента: ")
        phone = input("Номер телефон клиента: ")
        new_client = Client(name, phone)
        system.add_client(new_client)
        print(f"Клиент {name} успешно добавлен ")
    elif choice == "2":
        name = input("Введите имя клиента: ")
        client = system.find_client(name)
        if client:
            title = input("Название товара ")
            price = int(input("Цена заказа: "))
            client.add_orders(Order(title, price))
            print("Закза успешно оформлен: ")
        else:
            print("Клиент с таким именем не найден ")
    elif choice == "3":
        print(f"Общая выручка компании {system.total_reveenue()} руб")
    elif choice == "0":
        system.save_data()
        print("Выход из прогарммы ")
        break
    else:
        print("Неверная команда, попробуйте еще раз")




