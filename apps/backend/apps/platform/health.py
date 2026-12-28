"""Operational health probes for the KVR Studies backend foundation."""
from django.db import DatabaseError, connection
from django.http import JsonResponse
from django.views.decorators.http import require_GET


def _database_is_available() -> bool:
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except DatabaseError:
        return False
    return True


@require_GET
def live(_request):
    """Report process liveness without depending on external services."""
    return JsonResponse({"status": "ok"})


@require_GET
def ready(_request):
    """Report readiness only when the configured database can answer a query."""
    if not _database_is_available():
        return JsonResponse({"status": "not_ready"}, status=503)
    return JsonResponse({"status": "ready"})
