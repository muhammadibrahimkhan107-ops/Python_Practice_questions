from random import randint

class Train:

    def __init__(self, trainNo):
        self.trainNO = trainNo

    def book(self, fro, to):
        print(f"Ticket is booked in {self.trainNO} from {fro} to {to}")

    def getstatus(self):
        print(f"Train no: {self.trainNO} is running on time")

    def getfare(self, fro, to):
        print(f"The fare of this train {self.trainNO} from {fro} to {to} is {randint(720,1800)}") 

t = Train(12778)
t.book("Mirzapur","Mysore")
t.getstatus()
t.getfare("Mirzapur","Mysore")
