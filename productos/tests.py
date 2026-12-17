from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Producto


User = get_user_model()


class ProductoAPITests(APITestCase):

    def setUp(self):
        self.propietario = User.objects.create_user(
            username="propietario",
            password="Prueba123!",
        )

        self.otro_usuario = User.objects.create_user(
            username="otro_usuario",
            password="Prueba123!",
        )

        self.url = reverse("api-productos-list")

        self.producto = Producto.objects.create(
            nombre="Teclado",
            propietario=self.propietario,
            descripcion="Teclado de prueba",
            precio="25000.00",
            stock=10,
        )

    def test_crear_producto_valido(self):
        self.client.force_authenticate(user=self.propietario)

        datos = {
            "nombre": "Mouse",
            "descripcion": "Mouse de prueba",
            "precio": "15000.00",
            "stock": 5,
        }

        respuesta = self.client.post(self.url, datos, format="json")

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_201_CREATED,
        )

        self.assertTrue(
            Producto.objects.filter(
                nombre="Mouse",
                propietario=self.propietario,
            ).exists()
        )

    def test_rechazar_producto_con_datos_invalidos(self):
        self.client.force_authenticate(user=self.propietario)

        datos = {
            "nombre": "   ",
            "descripcion": "Producto inválido",
            "precio": "-100",
            "stock": 5,
        }

        respuesta = self.client.post(self.url, datos, format="json")

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_400_BAD_REQUEST,
        )

    def test_rechazar_solicitud_no_autenticada(self):
        respuesta = self.client.get(self.url)

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_403_FORBIDDEN,
        )

    def test_rechazar_modificacion_de_producto_ajeno(self):
        self.client.force_authenticate(user=self.otro_usuario)

        url = reverse(
            "api-productos-detail",
            kwargs={"pk": self.producto.pk},
        )

        respuesta = self.client.patch(
            url,
            {"nombre": "Nombre modificado"},
            format="json",
        )

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_404_NOT_FOUND,
        )

        self.producto.refresh_from_db()

        self.assertEqual(self.producto.nombre, "Teclado")
