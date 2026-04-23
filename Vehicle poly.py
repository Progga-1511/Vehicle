class BMW:

    def country(self):
        print("BMW was invented by a german brand.")
    def use(self):
        print("BMW is luxury car to be used daily.")
    def space(self):\
        print("BMWs have four doors, back seats and a spacious trunk.")

class Ferrari:

    def country(self):
        print("Ferrari was invented by a italian company.")
    def use(self):
        print("Ferraris are more suited for high-speed driving.")
    def space(self):
        print("Ferraris have 2 doors, and little to no space for luggage as the engine takes up most of the room.")

obj_bmw = BMW()
obj_frr = Ferrari()

for car in (obj_bmw, obj_frr):
    car.country()
    car.use()
    car.space()