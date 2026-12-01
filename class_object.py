# Class = Blueprint (Design)
# Object = Actual instance created from a class

class Bulb:
    def turn_on(self):
        print("Bulb On")

    def turn_off(self):
        print("Bulb Off")

b = Bulb()  #Creating and Objecr
b.turn_on()
b.turn_off()