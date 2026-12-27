class Order:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.ready = False

    def finish(self):
        self.ready = True


class CoffeeShop:
    def __init__(self):
        self.orders = []
        self.money = 0

    def add_order(self, name, price):
        order = Order(name, price)
        self.orders.append(order)
        print(f"Добавлен заказ: {name} — {price} манат")

    def complete_order(self, index):
        order = self.orders[index]
        if not order.ready:
            order.finish()
            self.money += order.price
            print(f"Готов: {order.name}. Касса: {self.money} манат")

    def show_orders(self):
        print("\nСписок заказов:")
        for i, order in enumerate(self.orders):
            status = "готов" if order.ready else "в работе"
            print(f"{i}. {order.name} ({order.price} манат) — {status}")
        print(f"Всего заработано: {self.money} манат\n")


# Проверка работы
shop = CoffeeShop()
shop.add_order("Латте", 5)
shop.add_order("Американо", 4)
shop.show_orders()

shop.complete_order(0)
shop.show_orders()
