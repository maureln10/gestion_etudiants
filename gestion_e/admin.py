from django.contrib import admin
from .models import Etudiant ,Matiere, Note 

# Register your models here.
class EtudiantAdmin(admin.ModelAdmin):    
    list_display = ("matricule", "nom" , "prenom" , "email")

class MatiereAdmin(admin.ModelAdmin):
   list_display = ("nom", "coefficient")
class NoteAdmin(admin.ModelAdmin):
   list_display = ("etudiant", "matiere","evaluation","valeur")


admin.site.register(Etudiant,EtudiantAdmin)

admin.site.register(Matiere)
admin.site.register(Note)

