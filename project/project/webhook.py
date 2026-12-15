import hashlib
import hmac
import json
import subprocess
from django.http import HttpResponseForbidden, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

WEBHOOK_SECRET = b"wagtail-sirius-159753"
TARGET_BRANCH = "refs/heads/main"  # Troque 'main' pela branch desejada


@csrf_exempt
@require_POST
def github_webhook(request):
    signature = request.headers.get("X-Hub-Signature-256", "")
    expected = (
        "sha256=" + hmac.new(WEBHOOK_SECRET, request.body, hashlib.sha256).hexdigest()
    )

    if not hmac.compare_digest(signature, expected):
        return HttpResponseForbidden("Assinatura inválida.")

    payload = json.loads(request.body)
    if payload.get("ref") != TARGET_BRANCH:
        return JsonResponse({"status": "ignorado", "motivo": "outra branch"})

    log_file = open("/home/riuqs/django-start-front/deploy.log", "a")
    subprocess.Popen(
        ["/bin/bash", "/home/riuqs/django-start-front/deploy.sh"],
        stdout=log_file,
        stderr=subprocess.STDOUT,
        start_new_session=True,
    )
    return JsonResponse({"status": "deploy iniciado"})
