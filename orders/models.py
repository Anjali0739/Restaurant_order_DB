from django.db import models


class Menu(models.Model):
    class choices(models.TextChoices):
        FOOD = 'Food'
        DRINKS = 'Drinks'
    menu = models.AutoField(primary_key=True)
    menu_name = models.CharField(max_length=100, choices=choices.choices, unique=True)

    def __str__(self):
        return self.menu_name
    
    class Meta:
        db_table = 'menu'
    

class Category(models.Model):
    category = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=100)
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE, related_name='categories')

    def __str__(self):
        return self.category_name
    
    class Meta:
        db_table = 'category'
    


class Item(models.Model):
    class choices(models.TextChoices):
        SMALL = 'Small'
        MEDIUM = 'Medium'
        LARGE = 'Large'
        
    item = models.AutoField(primary_key=True)
    item_name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='items')
    size = models.CharField(max_length=50, choices=choices.choices)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.item_name
    
    class Meta:
        db_table = 'items'
    


class Order(models.Model):
    class choices(models.TextChoices):
        COMPLETED = 'Completed'
        CANCELLED = 'Cancelled'
        
    order = models.AutoField(primary_key=True)
    order_date = models.DateTimeField(auto_now_add=True)
    order_status = models.CharField(max_length=50, choices=choices.choices)

    def __str__(self):
        return f"Order id: {self.order}"
    
    class Meta: 
        db_table = 'orders'
    


class OrderHistory(models.Model):
    orderhistory = models.AutoField(primary_key=True)
    orders = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_histories')
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='order_histories')
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return f"OrderHistory id: {self.orderhistory}"
    
    class Meta:
        db_table = 'order_history'
    


class Payment(models.Model):
    class pay_status(models.TextChoices):
        COMPLETED = 'Completed'
        REFUNDED = 'Refunded'
        
    class pay_type(models.TextChoices):
        CASH = 'Cash'
        CARD = 'Card'
        
    payment = models.AutoField(primary_key=True)
    payment_date = models.DateTimeField(auto_now_add=True)
    orders = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='payments')
    tips = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    total_paid = models.DecimalField(max_digits=10, decimal_places=2)
    payment_type = models.CharField(max_length=50, choices=pay_type.choices)
    payment_status = models.CharField(max_length=50, choices=pay_status.choices)

    def __str__(self):
        return f"Payment id: {self.payment}"
    
    class Meta:
        db_table = 'payments'