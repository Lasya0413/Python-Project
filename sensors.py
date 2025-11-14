import random

class Sensor:
    def __init__(self, name):
        self.name = name

class TemperatureSensor(Sensor):
    def read(self):
        return random.randint(20, 40)  # Simulated Temperature (°C)

class MotionSensor(Sensor):
    def read(self):
        return random.choice([True, False])  # Motion Detected or Not
