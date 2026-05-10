class Student:
    def __init__(self, name):
        self.name = name
        self.money = 100
        self.energy = 100
        self.knowledge = 50
        self.day = 0

    def work(self):
        earned = 30
        self.money += earned
        self.energy -= 20
        print(f"{self.name} работает и зарабатывает {earned} денег.")

    def study(self):
        gained = 10
        self.knowledge += gained
        self.energy -= 15
        print(f"{self.name} учится и получает {gained} знаний.")

    def rest(self):
        spent = 20
        self.money -= spent
        self.energy += 25
        print(f"{self.name} отдыхает и тратит {spent} денег.")

    def choose_action(self):
        if self.money < 20:
            return self.work
        elif self.knowledge < 40:
            return self.study
        elif self.energy < 30:
            return self.rest
        else:
            cycle = [self.work, self.study, self.rest]
            return cycle[self.day % 3]

    def live_day(self):
        self.day += 1
        print(f"\nДень {self.day}")

        action = self.choose_action()
        action()

        # ограничения
        if self.energy > 100:
            self.energy = 100
        if self.energy <= 0:
            print(f"{self.name} слишком устал и вынужден отдыхать!")
            self.rest()

        print(f"Деньги: {self.money}, Энергия: {self.energy}, Знания: {self.knowledge}")

    def live_year(self):
        for _ in range(365):
            self.live_day()

        print("\nГод завершён!")
        print(f"Итог: Деньги={self.money}, Знания={self.knowledge}")


student = Student("Миша")
student.live_year()