class House:
    def __init__(self, address, price):
        self.address = address
        self.price = price
        self.free = True

class Client:
    def __init__(self, name):
        self.name = name
        self.houses = []

class RentSystem:
    def __init__(self):
        self.houses = []
        self.clients = []

    def add_house(self, address, price):
        self.houses.append(House(address, price))

    def add_client(self, name):
        self.clients.append(Client(name))

    def rent(self, client_name, address):
        c = next((x for x in self.clients if x.name == client_name), None)
        h = next((x for x in self.houses if x.address == address), None)

        if c and h and h.free:
            h.free = False
            c.houses.append(h)
            print("Ijara berildi")
        else:
            print("Xatolik")

def run():
    sys = RentSystem()
    sys.add_house("Chilonzor", 300)
    sys.add_house("Yunusobod", 500)
    sys.add_client("Jahongir")

    while True:
        print("\n1. Uylar\n2. Ijara\n3. Chiqish")
        c = input("Tanlang: ")

        if c == "1":
            for h in sys.houses:
                print(h.address, "Bo‘sh" if h.free else "Band")
        elif c == "2":
            sys.rent(input("Client: "), input("Manzil: "))
        else:
            break

run()
