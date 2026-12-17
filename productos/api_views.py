from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Producto
from .serializers import ProductoSerializer


class ProductoAPIListCreateView(generics.ListCreateAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = [IsAuthenticated]


class ProductoAPIDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = [IsAuthenticated]