from django.urls import path
from . import views

urlpatterns = [
    # Page 
    path('', views.accueil, name='accueil'),
    path('liste_e/', views.etudiant, name='etudiant'),
    path('resultat/', views.resultat, name="resultat"),
    path('liste_n/',views.note,name='note'),
    path('liste_m/',views.matiere,name='matiere'),
    # Etudiant 
    path('ajouter_etudiant/',views.ajouter_etudiant, name="ajouter_etudiant"),
    path('modifier_etudiant/<int:id>/', views.modifier_etudiant, name="modifier_etudiant"),
    path('supprimer_etudiant/<int:id>/',views.supprimer_etudiant ,name="supprimer_etudiant"),
    # Matiere
    path('ajouter_matiere/',views.ajouter_matiere,name="ajouter_matiere"),
    path('modifier_matiere/<int:id>/',views.modifier_matiere,name="modifier_matiere"),
    path('supprimer_matiere/<int:id>/',views.supprimer_matiere,name="supprimer_matiere"),
    # Note
    path('ajouter_note/',views.ajouter_note,name="ajouter_note"),
   path('modifier_note/<int:id>/', views.modifier_note, name="modifier_note"),
    path('supprimer_note/<int:id>/', views.supprimer_note, name="supprimer_note"),
   
]