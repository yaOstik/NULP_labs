class Engine:
    def __init__(self, name:str|None=None, hors_power: int|None=None, fuel_type: str|None=None):
        if name is None:
            name = input("Please enter a name: ")
        self.name = name

        if hors_power is None:
            hors_power = int(input("Please enter a hors power: "))
        self.hors_power = hors_power

        if fuel_type is None:
            fuel_type = input("Please enter a fuel type: ")
        self.fuel_type = fuel_type

    def info(self):
        print(self.name)
        print(self.hors_power)
        print(self.fuel_type)

    def launch_control(self):
        boost = int(self.hors_power) * 2
        print(f"Launch control active on '{self.name}' ({self.fuel_type}): holding {boost} RPM")