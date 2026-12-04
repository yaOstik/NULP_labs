class Transport:
    def __init__(self,mark: str|None = None, VIN: str|None=None, year: int|None=None, cherecters: list|None=None, tuned: dict|None=None):
        if mark is None:
            mark = input("Please enter a mark: ")
        self.mark = mark

        if VIN is None:
            VIN = input("Please enter a VIN: ")
        self.VIN = VIN

        if year is None:
            year = int(input("Please enter the year: "))
        self.year = year

        if cherecters is None:
            cherecters = list(input("Please enter cherecters: ").split(","))
        self.cherecters = cherecters

        if tuned is None:
            tuned = {}
            tuned[input("What tuned: ")]= input("Please enter tuned: ")
        self.tuned = tuned

    def info(self):
        print(self.mark)
        print(self.VIN)
        print(self.year)
        print(self.cherecters)
        print(self.tuned)

    def change_year(self, new_year: int|None=None):
        new_year = int(input("Please enter new year: "))
        self.year = new_year

    def calculate_year(self):
        this_year = 2026
        age = this_year - self.year
        print(f"Your car are {age} years old")

    def change_cherecters(self, new_cherecters: list|None=None):
        new_cherecters = list(input("Please enter new cherecters: ").split(","))
        self.cherecters = new_cherecters

    def add_tuned(self, new_tuned: dict|None=None):
        key = input("Please enter what tuned: ")
        value = input("Please enter new tuned: ")
        self.tuned[key] = value


t1=Transport()
t1.info()
t1.change_year()
t1.change_cherecters()
t1.add_tuned()
t1.info()
t1.calculate_year()