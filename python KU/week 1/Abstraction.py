class Payment(ABC):



    @abstractmethod

    def pay(self, amount):pass
from abc import ABC, abstractmethod
class CashPayment(Payment):
 def pay(self, amount):
  return f"Paid {amount} in cash"