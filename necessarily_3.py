class Employee:
    def __init__(self, name, salary, worked_days, bonus_percent=0):
        self._name = name
        self._salary = salary
        self._worked_days = worked_days
        self._bonus_percent = bonus_percent

    def calculate_salary(self):
        return (self._salary / 30) * self._worked_days

    def calculate_bonus(self):
        return (self.calculate_salary() / 100) * self._bonus_percent


class Manager(Employee):
    _premium = 100  

    def __init__(self, name, salary, worked_days, bonus_percent=0, subordinates=0):
        super().__init__(name, salary, worked_days, bonus_percent)
        self._subordinates = subordinates

    def calculate_bonus(self):
        return super().calculate_bonus() + (self._subordinates * Manager._premium)

    def generate_report(self):
        return f"Менеджер {self._name} керує {self._subordinates} співробітниками."


employees = [
    Employee("Іван", 30000, 20, 10),
    Employee("Марія", 25000, 22, 5),
    Manager("Олег", 50000, 25, 15, 5),
    Manager("Світлана", 60000, 28, 20, 3)
]

print(f"{'Ім\'я':<10} {'Зарплата':<12} {'Бонус':<10} {'Звіт':<40}")
print("-" * 75)

for emp in employees:
    name = emp._name
    salary = f"{emp.calculate_salary():.2f}"
    bonus = f"{emp.calculate_bonus():.2f}"
    report = emp.generate_report() if isinstance(emp, Manager) else ""
    print(f"{name:<10} {salary:<12} {bonus:<10} {report:<40}")
