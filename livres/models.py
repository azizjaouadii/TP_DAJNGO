from django.db import models
from django.utils import timezone


class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=200)
    date_publication = models.DateField()
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.titre} - {self.auteur}"


class Emprunt(models.Model):
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE, related_name='emprunts')
    nom_emprunteur = models.CharField(max_length=200)
    date_emprunt = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.livre.titre} emprunté par {self.nom_emprunteur}"
