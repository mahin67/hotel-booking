from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import User, Force, Rank, Room, Booking, Payment, Bill
from .serializers import (
    UserSerializer, ForceSerializer, RankSerializer,
    RoomSerializer, BookingSerializer, PaymentSerializer, BillSerializer
)

# Only allow admins
class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "admin"

# Only allow customers
class IsCustomer(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "customer"

# ----------------------
# Room ViewSet
# ----------------------
class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    authentication_classes = [JWTAuthentication]

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdmin()]
        return [permissions.IsAuthenticated()]  # Any authenticated user can view


# ----------------------
# Booking ViewSet
# ----------------------
class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    authentication_classes = [JWTAuthentication]

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [IsAdmin()]  # Admin can see all bookings
        return [permissions.IsAuthenticated()]  # Customers can create bookings

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# ----------------------
# Payment ViewSet
# ----------------------
class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    authentication_classes = [JWTAuthentication]

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [IsAdmin()]  # Admin can see all payments
        return [permissions.IsAuthenticated()]  # Customers can make payment

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# ----------------------
# User ViewSet (Admin Only)
# ----------------------
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAdmin]


# ----------------------
# Force & Rank (Admin Only)
# ----------------------
class ForceViewSet(viewsets.ModelViewSet):
    queryset = Force.objects.all()
    serializer_class = ForceSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAdmin]


class RankViewSet(viewsets.ModelViewSet):
    queryset = Rank.objects.all()
    serializer_class = RankSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAdmin]


# ----------------------
# Bill ViewSet (Admin Only)
# ----------------------
class BillViewSet(viewsets.ModelViewSet):
    queryset = Bill.objects.all()
    serializer_class = BillSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAdmin]
