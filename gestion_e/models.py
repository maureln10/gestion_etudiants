
from django.db import models


# Etudiants
class Etudiant(models.Model):
    matricule = models.CharField(max_length=20, unique=True)
    nom = models.CharField(max_length=255)
    prenom = models.CharField(max_length=255)
    email = models.EmailField()
    date_naiss = models.DateField()
    def __str__ (self) :
        return f"{self.matricule} {self.nom} {self.prenom} {self.email}"


# Matiere
class Matiere(models.Model):
    nom = models.CharField(max_length=255)
    coefficient = models.PositiveIntegerField()
    def __str__ (self):
        return f"{ self.nom} {self.coefficient}"

# Note
class Note(models.Model):
    etudiant = models.ForeignKey(
        Etudiant,
        on_delete=models.CASCADE,
        related_name="notes"
    )

    matiere = models.ForeignKey(
        Matiere,
        on_delete=models.CASCADE,
        related_name="notes"
    )

    evaluation = models.CharField(max_length=100)
    valeur = models.FloatField()
