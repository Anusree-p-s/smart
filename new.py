class Appliance:
    def __init__(self,brand,power_rating):
        self.brand=brand
        self.power_rating=power_rating
        self.status="Off"
    def turn_on(self):
        self.status="On"
    def turn_off(self):
        self.status="Off"
    def show_info(self):
        print(f"brand:{self.brand}")
        print(f"power rating:{self.power_rating}")
        print(f"current status:{self.status}")
class WashingMachine(Appliance):
    def __init__(self,brand,power_rating,capacity):
        super().__init__(brand,power_rating)
        self.mode=None
        self.capacity=capacity
    def set_mode(self,mode):
        self.mode=mode
    def start_wash(self):
        if self.status!="On":
            print("please turn on the machine first")
        elif self.mode is None:
            print("please set a wash mode")
        else:
            print("washing started in quick wash mode")
print("smart washing machine setup")
brand=input("enter appliance brand:")
power=int(input("enter power rating:"))
capacity=float(input("enter capacity:"))
wm=WashingMachine(brand,power,capacity)
while True:
    print("""----Menu-----
    1.turnon
    2. turnoff
    3. set wash mode
    4.start washing
    5.show appliance info
    6.exit""")
    choice=input("enter your choice(1-6):")
    if choice=='1':
        wm.turn_on()
        print(f"{brand} appliance is now ON")
    elif choice=='2':
        wm.turn_off()
        print(f"{brand} appliance is now off")
    elif choice=='3':
        mode=input("enter wash mode:")
        wm.set_mode(mode)
        print(f"wash mode set to {mode}")
    elif choice=='4':
        wm.start_wash()
        print(f"washing {capacity}kg load using {wm.mode} mode")
    elif choice=='5':
        wm.show_info()
    elif choice=='6':
        print("exiting program")
        break
    else:
        print("enter valid option")
print("ok")
