import json
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand
from canciones.models import Alabanza

ARCHIVOS = ["alabanzas_pdf.json", "adoracion_pdf.json"]

class Command(BaseCommand):
    help = "Carga o actualiza canciones desde los archivos JSON exportados"

    def handle(self, *args, **kwargs):
        creadas = 0
        actualizadas = 0

        for nombre in ARCHIVOS:
            ruta_json = Path(settings.BASE_DIR) / nombre
            if not ruta_json.exists():
                self.stdout.write(self.style.WARNING(f"Saltando {nombre} (no encontrado)"))
                continue

            with open(ruta_json, "r", encoding="utf-8") as f:
                canciones = json.load(f)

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