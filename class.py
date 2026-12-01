# Create a class
class SmartBulb:

    def __init__(self, name):
        self.name = name
        self.status = "OFF"

    def turn_on(self):
        self.status = "ON"
        print(self.name, "is", self.status)

    def turn_off(self):
        self.status = "OFF"
        print(self.name, "is", self.status)


# Create objects
bulb1 = SmartBulb("Bedroom Bulb")
bulb2 = SmartBulb("Hall Bulb")

# Call methods
bulb1.turn_on()
bulb2.turn_on()
bulb1.turn_off()