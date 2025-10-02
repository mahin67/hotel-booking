from django.db import models
from django.contrib.auth.models import AbstractUser

# ----------------------
# Custom User Model
# ----------------------
class User(AbstractUser):
    mobile_no = models.CharField(max_length=15, unique=True)
    service_no = models.CharField(max_length=50, blank=True, null=True)
    force = models.ForeignKey("Force", on_delete=models.SET_NULL, null=True, blank=True)
    rank = models.ForeignKey("Rank", on_delete=models.SET_NULL, null=True, blank=True)
    is_blocked = models.BooleanField(default=False)

    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('customer', 'Customer'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='customer')

    def __str__(self):
        return f"{self.username} ({self.role})"


# ----------------------
# Forces (Army, Navy, Airforce, Police, etc.)
# ----------------------
class Force(models.Model):
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


# ----------------------
# Ranks (Officer, Sergeant, etc.)
# ----------------------
class Rank(models.Model):
    name = models.CharField(max_length=100)
    force = models.ForeignKey(Force, on_delete=models.CASCADE, related_name="ranks")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.force.name})"


# ----------------------
# Hotel Rooms
# ----------------------
class Room(models.Model):
    room_no = models.CharField(max_length=10, unique=True)
    floor_no = models.IntegerField()
    facilities = models.TextField(blank=True, null=True)
    remarks = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Room {self.room_no} (Floor {self.floor_no})"


# ----------------------
# Bookings
# ----------------------
class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bookings")
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="bookings")
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Booking {self.id} - {self.user.username} in {self.room.room_no}"


# ----------------------
# Payments
# ----------------------
class Payment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="payments")
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name="payments")
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_ref = models.CharField(max_length=255, unique=True)
    transaction_type = models.CharField(max_length=50, choices=(
        ('SSL', 'SSLCommerz'),
        ('CASH', 'Cash'),
        ('CARD', 'Card'),
    ))
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Payment {self.transaction_ref} - {self.amount}"


# ----------------------
# Bills
# ----------------------
class Bill(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bills")
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name="bills")
    is_discount = models.BooleanField(default=False)
    discount_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    discount_rate = models.FloatField(default=0)  # e.g., 10% = 10.0
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Bill {self.id} for Booking {self.booking.id}"
