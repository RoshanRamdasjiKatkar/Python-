class SmartBulb:

    def __init__(self, name, status):
        self.name = name
        self.status = status

    def turn_on(self):
        self.status = "ON"
        print(self.name, "turned ON")

    def turn_off(self):
        self.status = "OFF"
        print(self.name, "turned OFF")

    def display_status(self):
        print("Device:", self.name)
        print("Status:", self.status)


# Create bulb
b1 = SmartBulb("Bedroom Bulb", "OFF")
b2  = SmartBulb("Hall Bulb","ON")

# Control bulb
b1.turn_on()
b2.turn_on()

# Verify status
b1.display_status()
b2.turn_off()