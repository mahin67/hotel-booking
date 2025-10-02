from rest_framework import serializers
from .models import User, Force, Rank, Room, Booking, Payment, Bill


# ----------------------
# Force Serializer
# ----------------------
class ForceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Force
        fields = "__all__"


# ----------------------
# Rank Serializer
# ----------------------
class RankSerializer(serializers.ModelSerializer):
    force = ForceSerializer(read_only=True)  # Show nested force details

    class Meta:
        model = Rank
        fields = "__all__"


# ----------------------
# Room Serializer
# ----------------------
class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = "__all__"


# ----------------------
# User Serializer
# ----------------------
class UserSerializer(serializers.ModelSerializer):
    force = ForceSerializer(read_only=True)
    rank = RankSerializer(read_only=True)

    class Meta:
        model = User
        fields = [
            "id", "username", "email", "mobile_no", "service_no",
            "force", "rank", "is_blocked", "role"
        ]


# ----------------------
# Booking Serializer
# ----------------------
class BookingSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    room = RoomSerializer(read_only=True)

    class Meta:
        model = Booking
        fields = "__all__"


# ----------------------
# Payment Serializer
# ----------------------
class PaymentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    booking = BookingSerializer(read_only=True)

    class Meta:
        model = Payment
        fields = "__all__"


# ----------------------
# Bill Serializer
# ----------------------
class BillSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    booking = BookingSerializer(read_only=True)

    class Meta:
        model = Bill
        fields = "__all__"
