from django.db import connection
from django.http import JsonResponse


def healthz(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()

        return JsonResponse({"status": "ok"}, status=200)

    except Exception:
        return JsonResponse({"status": "unavailable"}, status=503)
