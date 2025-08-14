from django.db import models

# Create your models here.

# ---------------------------------------Promotions table-----------------------------------------------------------------


class Promotions(models.Model):
    description = models.CharField(max_length=255)
    discount = models.FloatField()

# ---------------------------------------Collections table-----------------------------------------------------------------


class Collections(models.Model):
    title = models.CharField(max_length=255)

# ---------------------------------------Products table-----------------------------------------------------------------


class Products(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    inventory = models.IntegerField()
    last_update = models.DateTimeField(auto_now=True)
    collection = models.ForeignKey(Collections, on_delete=models.PROTECT)
    promotion = models.ManyToManyField(Promotions)

# ----------------------------------------Customers table----------------------------------------------------------------


class Customers(models.Model):
    MEMBERSHIP_BRONZE = 'B'
    MEMBERSHIP_SILVER = 'S'
    MEMBERSHIP_GOLD = 'G'

    MEMBERSHIP_CHOICES = [
        (MEMBERSHIP_BRONZE, 'Bronze'),
        (MEMBERSHIP_SILVER, 'Silver'),
        (MEMBERSHIP_GOLD, 'Gold')
    ]

    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=255)
    birth_date = models.DateField(null=True)
    membership = models.CharField(
        max_length=1, choices=MEMBERSHIP_CHOICES, default=MEMBERSHIP_BRONZE)

# --------------------------------------------Orders table------------------------------------------------------------


class Orders(models.Model):
    STATUS_PENDING = 'P'
    STATUS_COMPLETE = 'C'
    STATUS_FAILED = 'F'

    STATUS_CHOICES = [
        (STATUS_PENDING, 'Pending'),
        (STATUS_COMPLETE, 'Complete'),
        (STATUS_FAILED, 'Failed')
    ]

    placed_at = models.DateTimeField(auto_now_add=True)
    payment_status = models.CharField(
        max_length=1, choices=STATUS_CHOICES, default=STATUS_PENDING)
    customers = models.ForeignKey(Customers, on_delete=models.PROTECT)

# ---------------------------------------OrderItem table-----------------------------------------------------------------


class OrderItem(models.Model):
    order = models.ForeignKey(Orders, on_delete=models.PROTECT)
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField()
    unit_price = models.DecimalField(max_digits=6, decimal_places=2)

# ---------------------------------------Address table-----------------------------------------------------------------

# Implimenting a one to one relationship


class Address(models.Model):
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    customer = models.OneToOneField(
        Customers, on_delete=models.CASCADE, primary_key=True)

# -------------------------------------Cart table-------------------------------------------------------------------


class Cart(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

# -------------------------------------CartItem table-------------------------------------------------------------------


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField()
