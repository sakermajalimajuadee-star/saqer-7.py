class AC:
    def __init__(self):
        self.temperature = 20
        self.mode = "auto"
        self.status = "off"

    def turn_on(self):
        self.status = "on"
        print("AC is now ON")

    def turn_off(self):
        self.status = "off"
        print("AC is now OFF")

    def set_mode(self, mode):
        if mode in ["cool", "heat", "auto"]:
            self.mode = mode
        else:
            print("Invalid mode")

    def increase_temp(self):
        if self.status == "on":
            self.temperature += 1
        else:
            print("AC is off")

    def decrease_temp(self):
        if self.status == "on":
            self.temperature -= 1
        else:
            print("AC is off")

    def get_status(self):
        print(f"AC Status:")
        print(f"  - Status: {self.status}")
        print(f"  - Mode: {self.mode}")
        print(f"  - Temperature: {self.temperature}°C")

# مثال على الاستخدام
ac = AC()
ac.get_status()
ac.turn_on()
ac.set_mode("cool")
ac.increase_temp()
ac.increase_temp()
ac.get_status()
ac.turn_off()
ac.get_status()