from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Force, Rank, Room, Booking, Payment, Bill


# ----------------------
# Custom User Admin
# ----------------------
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ("Additional Info", {
            "fields": ("mobile_no", "service_no", "force", "rank", "is_blocked"),
        }),
    )
    list_display = ("username", "email", "mobile_no", "force", "rank", "is_blocked", "is_staff")
    list_filter = ("force", "rank", "is_blocked", "is_staff", "is_superuser")
    search_fields = ("username", "email", "mobile_no", "service_no")


# ----------------------
# Force Admin
# ----------------------
@admin.register(Force)
class ForceAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active")
    search_fields = ("name",)
    list_filter = ("is_active",)


# ----------------------
# Rank Admin
# ----------------------
@admin.register(Rank)
class RankAdmin(admin.ModelAdmin):
    list_display = ("name", "force", "is_active")
    search_fields = ("name",)
    list_filter = ("force", "is_active")


# ----------------------
# Room Admin
# ----------------------
@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("room_no", "floor_no", "is_active")
    search_fields = ("room_no", "facilities", "remarks")
    list_filter = ("floor_no", "is_active")


# ----------------------
# Booking Admin
# ----------------------
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "room", "check_in_date", "check_out_date", "is_active")
    list_filter = ("is_active", "check_in_date", "check_out_date")
    search_fields = ("user__username", "room__room_no")


# ----------------------
# Payment Admin
# ----------------------
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "booking", "amount", "transaction_ref", "transaction_type", "is_active")
    search_fields = ("transaction_ref", "user__username")
    list_filter = ("transaction_type", "is_active")


# ----------------------
# Bill Admin
# ----------------------
@admin.register(Bill)
class BillAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "booking", "is_discount", "discount_amount", "discount_rate", "is_active")
    list_filter = ("is_discount", "is_active")
    search_fields = ("user__username", "booking__id")
from django.contrib import admin

# Register your models here.
