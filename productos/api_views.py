
from rest_framework import generics

from .models import Producto
from .serializers import ProductoSerializer
from .permissions import EsPropietarioOSupervisor


class ProductoAPIListCreateView(generics.ListCreateAPIView):
    serializer_class = ProductoSerializer
    permission_classes = [EsPropietarioOSupervisor]

    def get_queryset(self):
        usuario = self.request.user

        if usuario.is_superuser or usuario.groups.filter(
            name="Supervisores"
        ).exists():
            return Producto.objects.all()

        return Producto.objects.filter(propietario=usuario)

    def perform_create(self, serializer):
        serializer.save(propietario=self.request.user)


class ProductoAPIDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ProductoSerializer
    permission_classes = [EsPropietarioOSupervisor]

    def get_queryset(self):
        usuario = self.request.user

        if usuario.is_superuser or usuario.groups.filter(
            name="Supervisores"
        ).exists():
            return Producto.objects.all()

        return Producto.objects.filter(propietario=usuario)
