# 3. Todo klassi
class TodoList:
    def __init__(self, tasks=None):
        self.tasks = tasks if tasks else []

    def add_task(self, task):
        self.tasks.append(task)

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index] = self.tasks[index] + " ✔"

    def __str__(self):
        return f"Vazifalar: {self.tasks}"


# 4. O'yinchi klassi
class Player:
    def __init__(self, name, score=0, level=1):
        self.name = name
        self.score = score
        self.level = level

    def add_points(self, points):
        self.score += points

    def level_up(self):
        self.level += 1

    def __str__(self):
        return f"O'yinchi: {self.name}, Ball: {self.score}, Daraja: {self.level}"


# 5. Mahsulot klassi
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def discount(self, percent):
        self.price -= self.price * percent / 100

    def sell(self, amount):
        if amount <= self.quantity:
            self.quantity -= amount
        else:
            return "Yetarli mahsulot yo‘q"

    def __str__(self):
        return f"Mahsulot: {self.name}, Narx: {self.price}, Soni: {self.quantity}"
