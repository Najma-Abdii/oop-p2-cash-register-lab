class CashRegister:
  """Track item totals, discounts, and reversible transactions."""

  def __init__(self, discount=0):
    self._discount = 0
    self.discount = discount
    self.total = 0
    self.items = []
    self.previous_transactions = []

  @property
  def discount(self):
    return self._discount

  @discount.setter
  def discount(self, value):
    """Accept only integer percentage discounts from 0 through 100."""
    if type(value) is int and 0 <= value <= 100:
      self._discount = value
    else:
      print("Not valid discount")

  def add_item(self, item, price, quantity=1):
    """Add a quantity of an item and record the call for possible reversal."""
    self.total += price * quantity
    self.items.extend([item] * quantity)
    self.previous_transactions.append({
      "item": item,
      "price": price,
      "quantity": quantity,
    })

  def apply_discount(self):
    """Apply the configured discount to the current total."""
    if self.discount == 0:
      print("There is no discount to apply.")
      return

    self.total *= (100 - self.discount) / 100
    print(f"After the discount, the total comes to ${self.total:g}.")

  def void_last_transaction(self):
    """Remove the most recent add_item call and reverse its total."""
    if not self.previous_transactions:
      print("There is no transaction to void.")
      return

    transaction = self.previous_transactions.pop()
    quantity = transaction["quantity"]
    self.total -= transaction["price"] * quantity
    if quantity:
      del self.items[-quantity:]
