

class Smartphone:
    # Constructor (__init__) initializes attributes when an object is created
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.battery = battery  # battery percentage
    
    # Method to show phone details
    def show_info(self):
        print(f"{self.brand} {self.model} - Battery: {self.battery}%")
    
    # Method to charge the phone
    def charge(self, amount):
        self.battery += amount
        if self.battery > 100:
            self.battery = 100
        print(f"{self.brand} charged to {self.battery}%")

# Inheritance: GamingPhone inherits from Smartphone
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery, cooling_system):
        # Call the parent constructor using super()
        super().__init__(brand, model, battery)
        self.cooling_system = cooling_system
    
    # Override show_info to add cooling system info
    def show_info(self):
        print(f"{self.brand} {self.model} (Gaming Edition) - Battery: {self.battery}% - Cooling: {self.cooling_system}")
    
    # New method only for GamingPhone
    def play_game(self, game_name):
        if self.battery > 10:
            print(f"Playing {game_name} 🎮")
            self.battery -= 10
        else:
            print("Battery too low to play games! ⚠️")


# --- Testing the classes ---
phone1 = Smartphone("Samsung", "S23", 75)
phone1.show_info()
phone1.charge(15)

gaming_phone = GamingPhone("Asus", "ROG 6", 50, "Liquid Cooling")
gaming_phone.show_info()
gaming_phone.play_game("PUBG")
gaming_phone.show_info()
