import time
from devices import Device
from sensors import TemperatureSensor, MotionSensor

class SmartHomeController:
    def __init__(self):
        self.light = Device("Light")
        self.fan = Device("Fan")
        self.ac = Device("Air Conditioner")
        self.door = Device("Door Lock")
        self.alarm = Device("Security Alarm")

        self.temp_sensor = TemperatureSensor("Temperature Sensor")
        self.motion_sensor = MotionSensor("Motion Sensor")

    def dashboard(self):
        print("\n===== SMART HOME DASHBOARD =====")
        print(self.light)
        print(self.fan)
        print(self.ac)
        print(self.door)
        print(self.alarm)
        print(f"Temperature: {self.temp_sensor.read()}°C")
        print(f"Motion: {self.motion_sensor.read()}")
        print("================================\n")

    def auto_mode(self):
        temperature = self.temp_sensor.read()
        motion = self.motion_sensor.read()

        print("\nAUTO-MODE ACTIVATED")
        print(f"Temperature: {temperature}°C")

        if temperature > 30:
            self.ac.turn_on()
            self.fan.turn_on()
        else:
            self.ac.turn_off()

        if motion:
            self.light.turn_on()
            self.alarm.turn_off()
        else:
            self.light.turn_off()

        print("Auto-mode adjustments completed.\n")
