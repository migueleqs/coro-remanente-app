import json
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand
from canciones.models import Alabanza

class Command(BaseCommand):
    help = "Carga o actualiza alabanzas desde alabanzas_pdf.json"

    def handle(self, *args, **kwargs):
        ruta_json = Path(settings.BASE_DIR) / "alabanzas_pdf.json"
        if not ruta_json.exists():
            self.stdout.write(self.style.ERROR(f"No se encontró {ruta_json}"))
            return

        with open(ruta_json, "r", encoding="utf-8") as f:
            canciones = json.load(f)

        creadas = 0
        actualizadas = 0

        for item in canciones:
            _, created = Alabanza.objects.update_or_create(
                titulo=item["titulo"],
                defaults={
                    "categoria": item["categoria"],
                    "tonalidad": item["tonalidad"],
                    "letra_acordes": item["letra_acordes"],
                },
            )
            if created:
                creadas += 1
            else:
                actualizadas += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"¡Listo! {creadas} creadas, {actualizadas} actualizadas."
            )
        )