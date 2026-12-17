
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .models import Producto


class ProductoListView(LoginRequiredMixin, ListView):
    model = Producto
    template_name = "productos/producto_list.html"
    context_object_name = "productos"

    def get_queryset(self):
        usuario = self.request.user

        if usuario.is_superuser or usuario.groups.filter(
            name="Supervisores"
        ).exists():
            return Producto.objects.all()

        return Producto.objects.filter(propietario=usuario)


class ProductoDetailView(LoginRequiredMixin, DetailView):
    model = Producto
    template_name = "productos/producto_detail.html"
    context_object_name = "producto"

    def get_queryset(self):
        usuario = self.request.user

        if usuario.is_superuser or usuario.groups.filter(
            name="Supervisores"
        ).exists():
            return Producto.objects.all()

        return Producto.objects.filter(propietario=usuario)


class ProductoCreateView(LoginRequiredMixin, CreateView):
    model = Producto

    fields = [
        "nombre",
        "descripcion",
        "precio",
        "stock",
    ]

    template_name = "productos/producto_form.html"
    success_url = reverse_lazy("producto-list")

    def form_valid(self, form):
        form.instance.propietario = self.request.user
        return super().form_valid(form)


class ProductoUpdateView(LoginRequiredMixin, UpdateView):
    model = Producto

    fields = [
        "nombre",
        "descripcion",
        "precio",
        "stock",
    ]

    template_name = "productos/producto_form.html"
    success_url = reverse_lazy("producto-list")

    def get_queryset(self):
        usuario = self.request.user

        if usuario.is_superuser or usuario.groups.filter(
            name="Supervisores"
        ).exists():
            return Producto.objects.all()

        return Producto.objects.filter(propietario=usuario)


class ProductoDeleteView(LoginRequiredMixin, DeleteView):
    model = Producto
    template_name = "productos/producto_confirm_delete.html"
    success_url = reverse_lazy("producto-list")

    def get_queryset(self):
        usuario = self.request.user

        if usuario.is_superuser or usuario.groups.filter(
            name="Supervisores"
        ).exists():
            return Producto.objects.all()

        return Producto.objects.filter(propietario=usuario)
