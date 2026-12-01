from django.db import models


class Livro(models.Model):
    GENEROS = [
        ("FICCAO", "Ficção"),
        ("TECNICO", "Técnico"),
        ("DIDATICO", "Didático"),
    ]

    titulo = models.CharField(max_length=150)
    autor = models.CharField(max_length=100)
    genero = models.CharField(max_length=10, choices=GENEROS)
    ano_publicacao = models.IntegerField()

    def __str__(self):
        return self.titulo
