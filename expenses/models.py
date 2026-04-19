from django.db import models

class Expense(models.Model):
    # This is the shopping trip
    shop = models.CharField(max_length=100)     # "Rewe"
    category = models.CharField(max_length=100) # "Groceries"
    date = models.DateField(auto_now_add=True)  # "Today automatically"
    place = models.CharField(max_length=100)    # "Magdeburg(Place)"

    class Meta:
        ordering = ['-date']                    # newest trip shows first
    
    def __str__(self):
        return f"{self.shop} - {self.place}"
    
    @property
    def total(self):
        # adds up all items: Milk(1.50x2) + Bread(2.00x1) = 5.00€
        return sum(item.price * item.quantity for item in self.items.all())

class ExpenseItem(models.Model):
    # This is each product in the trip
    expense = models.ForeignKey(
        Expense, 
        on_delete=models.CASCADE,               # delete trip = delete its items too
        related_name = 'items'                  # lets you do expense.items.all()
        )
    item_name = models.CharField(max_length=100) # "Milk"
    price = models.DecimalField(max_digits=10, decimal_places=2) # 1.50
    quantity = models.IntegerField() # 2

    def __str__(self):
        return f"{self.item_name} - {self.quantity}x {self.price}€"