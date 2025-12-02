class Payment:
  def __init__(self, amount):
    self.amount = amount

  def process_payment(self):
     raise NotImplementedError("Implement in subclass")


class CardPayment(Payment):
  def process_payment(self):
    return f"Processing card payment of Rs.{self.amount}"

class WalletPayment(Payment):
  def process_payment(self):
    return f"processing card payment of Rs.{self.amount}"

class CashOnDelivery(Payment):
  def process_payment(self):
    return f"Processing Cash on delivery of Rs.{self.amount}"    
  

payment = [CardPayment(3000), WalletPayment(4000), CashOnDelivery(5000)]

for p in payment:
  print(p.process_payment())