class Vehicle:

    def __init__(self, capacity):
        self.capacity = capacity


class Bus(Vehicle):

    def __init__(self, capacity):

        super().__init__(capacity)
    
    def Fare_Price(self):
        
        D_Fare = self.capacity * 100
        M_Charge = D_Fare / 10
        T_Fare = D_Fare + M_Charge
        return T_Fare
        print("The total fare is: ", T_Fare)

b = Bus(50)
b.capacity = 50
print("The total fare is: ", b.Fare_Price())