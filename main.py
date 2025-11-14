from controller import SmartHomeController
import time

home = SmartHomeController()

def menu():
    while True:
        home.dashboard()
        print("1. Toggle Light")
        print("2. Toggle Fan")
        print("3. Toggle AC")
        print("4. Lock/Unlock Door")
        print("5. Activate Auto-Mode")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            if home.light.status == "OFF":
                home.light.turn_on()
            else:
                home.light.turn_off()

        elif choice == "2":
            if home.fan.status == "OFF":
                home.fan.turn_on()
            else:
                home.fan.turn_off()

        elif choice == "3":
            if home.ac.status == "OFF":
                home.ac.turn_on()
            else:
                home.ac.turn_off()

        elif choice == "4":
            if home.door.status == "OFF":
                home.door.turn_on()
            else:
                home.door.turn_off()

        elif choice == "5":
            home.auto_mode()

        elif choice == "6":
            print("Exiting Smart Home Simulation...")
            break

        time.sleep(1)

menu()
