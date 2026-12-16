from django.db import models
from datetime import timedelta
from django.utils import timezone

class Alabanza(models.Model):

    CATEGORIA_CHOICES = [
        ('himno', 'Himno'),
        ('corito', 'Corito'),
        ('especial', 'Alabanza Especial'),
        ('meditacion', 'Meditación'),
    ]

    # Solo 2 elementos por tupla: (valor interno, texto visible)
    TONALIDADES = [
        ('C', 'C - Do'), ('Cm', 'Cm - Dom'), ('C#', 'C# - Do#'), ('C7', 'C7 - Do7'),
        ('D', 'D - Re'), ('Dm', 'Dm - Rem'), ('D#', 'D# - Re#'), ('D7', 'D7 - Re7'),
        ('E', 'E - Mi'), ('Em', 'Em - Mim'), ('E7', 'E7 - Mi7'),
        ('F', 'F - Fa'), ('Fm', 'Fm - Fam'), ('F#', 'F# - Fa#'), ('F7', 'F7 - Fa7'),
        ('G', 'G - Sol'), ('Gm', 'Gm - Solm'), ('G#', 'G# - Sol#'), ('G7', 'G7 - Sol7'),
        ('A', 'A - La'), ('Am', 'Am - Lam'), ('A#', 'A# - La#'), ('A7', 'A7 - La7'),
        ('B', 'B - Si'), ('Bm', 'Bm - Sim'), ('B7', 'B7 - Si7'),
    ]
    
    titulo = models.CharField(max_length=200)
    categoria = models.CharField(max_length=20, choices=CATEGORIA_CHOICES)
    numero_himno = models.PositiveIntegerField(blank=True, null=True)  # Ahora es opcional
    tonalidad = models.CharField(max_length=10, choices=TONALIDADES)
    letra_acordes = models.TextField(
        help_text="Usa formato ChordPro. Ejemplo: Cuan [G]grande es [Em]Él"
    )
    link = models.URLField(blank=True, null=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo

class ItemCarpeta(models.Model):
    CATEGORIAS_CARPETA = [
        ('corito', 'Corito'),
        ('meditacion', 'Meditación'),
        ('especial', 'Alabanza Especial'),
    ]

    titulo = models.CharField(max_length=200)
    categoria = models.CharField(max_length=20, choices=CATEGORIAS_CARPETA)
    tono_hombre = models.CharField(max_length=20, blank=True, null=True)
    tono_mujer = models.CharField(max_length=20, blank=True, null=True)
    letra_acordes = models.TextField(blank=True, null=True)  # <-- Nuevo (opcional)
    es_nuevo = models.BooleanField(default=False)
    fecha_agregado = models.DateTimeField(default=timezone.now)  # <-- Nuevo

    @property
    def es_nuevo_vigente(self):
        # Solo es nuevo si está marcado Y tiene 30 días o menos
        if not self.es_nuevo:
            return False
        return timezone.now() - self.fecha_agregado <= timedelta(days=30)

    def __str__(self):
        return f"{self.titulo} ({self.tono_hombre or 'Sin tono'})"