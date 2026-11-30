from django.db import models

class Livro(models.Model):
    GENERO_CHOICES = [
        ('FICCAO', 'Ficcao'),
        ('TECNICO', 'Tecnico'),
        ('DIDATICO', 'Didatico')
    ]

    titulo = models.CharField(max_length=150)
    autor = models.CharField(max_length=100)
    genero = models.CharField(max_length=10, choices=GENERO_CHOICES)
    ano_publicacao = models.DecimalField(max_digits=4,decimal_places=0)

    def __str__(self):
        return f"{self.nome} ({self.genero})"