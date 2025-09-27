from django.shortcuts import render

# Create your views here.
"""
from rest_framework import viewsets, permissions
from .models import Rol, Usuario
from .serializers import RolSerializer, UsuarioSerializer

class RolViewSet(viewsets.ModelViewSet):
    queryset = Rol.objects.all()
    serializer_class = RolSerializer
    permission_classes = [permissions.IsAdminUser]  # solo staff/admin

class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAdminUser]  # solo staff/admin
"""
from rest_framework import viewsets, permissions, filters
from .models import Rol, Usuario
from .serializers import RolSerializer, UsuarioListSerializer, UsuarioWriteSerializer

class SoloAdmin(permissions.IsAdminUser):
    pass

class RolViewSet(viewsets.ModelViewSet):
    queryset = Rol.objects.all().order_by("id")
    serializer_class = RolSerializer
    permission_classes = [SoloAdmin]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["nombre","descripcion"]
    ordering_fields = ["id","nombre"]

class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all().order_by("id")
    permission_classes = [SoloAdmin]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["username","email","first_name","last_name"]
    ordering_fields = ["id","username","email"]

    def get_serializer_class(self):
        return UsuarioWriteSerializer if self.action in ("create","update","partial_update") else UsuarioListSerializer
