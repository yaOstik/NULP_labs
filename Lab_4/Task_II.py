from Task_I import Transport
from Task_lll import Engine
class Car(Transport):
    def __init__(self,*args, doors: int|None=None, body_type: str|None=None, engine: Engine|None=None, **kwargs):
        super().__init__(*args, **kwargs)
        if doors is None:
            doors = int(input("Please enter number of doors: "))
        self.doors = doors

        if body_type is None:
            body_type = input("Please enter body type: ")
        self.body_type = body_type
        self.engine = engine if engine is not None else Engine()


    def auto_type_changer(self):
        if self.doors == 2:
            self.body_type = "Cupe"
        if self.doors == 4:
            self.body_type = "Sedan"
        if self.doors == 6:
            self.body_type = "Miniven"
        print(self.body_type)

    def info(self):
        super().info()
        print(f"Number of doors: {self.doors}")
        print(F"Type of car: {self.body_type}")

    def street_launch(self):
        self.engine.launch_control()
        print(f"{self.mark} [{self.body_type}, {self.doors} doors] launches off the line!")

car = Car()
car.info()
car.auto_type_changer()
car.street_launch()