from abc import ABC,abstractmethod

class Payment(ABC):
    @abstractmethod
    def process_payment(self,amount):
         return f"process_payment(Payment):{amount}"

class CreditCardPayment(Payment):
    #  def process_payment_likePayment(self, amount):
    #       return super().process_payment(amount)

     def process_payment(self, amount):
          return f"process_payment(CreditCardPayment):{amount}"

class UPIPayment(Payment):

     def process_payment(self, amount):
          return f"process_payment(UPIPayment):{amount}"


pay1 = CreditCardPayment()
p1=pay1.process_payment(100)
print(p1)

print("________________________________")

pay2 = UPIPayment()
p2 = pay2.process_payment(18)            ############# Yes 18 :)
print(p2)

print("________________________________")
# Below part of the code throws error as Payment has abstract method process_payment
pay = Payment()
p=pay.process_payment(100)                   
print(p)