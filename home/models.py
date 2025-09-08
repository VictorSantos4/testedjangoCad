from django.db import models

# Create your models here.

class Usuario(models.Model):
    nome = models.CharField(max_length=50)
    senha = models.CharField(max_length=128, null=True, blank=True)

    def __str__(self):
        return self.nome


