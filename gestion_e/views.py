from django.shortcuts import render ,redirect
from .models import Etudiant ,Note ,Matiere
from django.contrib import messages


# Page d'accueil
def accueil(request):
    nombre_etudiants =Etudiant.objects.all().count()
    nombre_matieres = Matiere.objects.all().count()
    nombre_notes = Note.objects.all().count()
    return render(request, 'accueil.html',{'nombre_etudiants':nombre_etudiants,'nombre_matieres':nombre_matieres,'nombre_notes':nombre_notes})

# Page de base 
def etudiant(request):
    nombre_etudiants = Etudiant.objects.all().count()
    etudiants = Etudiant.objects.all().order_by('nom')
    return render(request, 'Etudiant/etudiant.html', {'etudiants': etudiants,'nombre_etudiants': nombre_etudiants})
# page résultat

def resultat(request):
    etudiants = Etudiant.objects.all().order_by('nom')
    notes = Note.objects.none()

    moyenne_generale = 0
    somme_ponderee = 0
    somme_coefficients = 0
    rang = "-"

    # Total des coefficients des 14 matières
    total_coefficients_general = sum(
        Matiere.objects.values_list('coefficient', flat=True)
    )

    # Nombre total d'étudiants
    nombre_etudiants = etudiants.count()

    etudiant_id = request.GET.get('etudiant')

    if etudiant_id:

        # Récupérer les notes de l'étudiant sélectionné
        notes = Note.objects.filter(
            etudiant_id=etudiant_id
        ).select_related('matiere')

        # Récupérer ses matières
        matieres = Matiere.objects.filter(
            notes__etudiant_id=etudiant_id
        ).distinct()

        # Calcul des moyennes par matière
        for matiere in matieres:

            notes_matiere = notes.filter(matiere=matiere)

            somme_notes = 0

            for note in notes_matiere:
                somme_notes += note.valeur

            if notes_matiere.exists():

                moyenne_matiere = (
                    somme_notes / notes_matiere.count()
                )

                somme_ponderee += (
                    moyenne_matiere * matiere.coefficient
                )

                somme_coefficients += matiere.coefficient

        # Moyenne générale de l'étudiant
        if somme_coefficients > 0:
            moyenne_generale = (
                somme_ponderee / somme_coefficients
            )

        # Calcul des moyennes de tous les étudiants
        moyennes_etudiants = []

        for etudiant in etudiants:

            notes_etudiant = Note.objects.filter(
                etudiant=etudiant
            ).select_related('matiere')

            matieres_etudiant = Matiere.objects.filter(
                notes__etudiant=etudiant
            ).distinct()

            total_pondere = 0
            total_coeff = 0

            for matiere in matieres_etudiant:

                notes_matiere = notes_etudiant.filter(
                    matiere=matiere
                )

                somme = 0

                for note in notes_matiere:
                    somme += note.valeur

                if notes_matiere.exists():

                    moyenne = somme / notes_matiere.count()

                    total_pondere += (
                        moyenne * matiere.coefficient
                    )

                    total_coeff += matiere.coefficient

            moyenne = 0

            if total_coeff > 0:
                moyenne = total_pondere / total_coeff

            moyennes_etudiants.append({
                'id': etudiant.id,
                'moyenne': moyenne
            })

        # Classement par moyenne décroissante
        moyennes_etudiants.sort(
            key=lambda x: x['moyenne'],
            reverse=True
        )

        # Recherche du rang de l'étudiant sélectionné
        for index, resultat_etudiant in enumerate(moyennes_etudiants):

            if resultat_etudiant['id'] == int(etudiant_id):
                rang = index + 1
                break

    return render(request, 'Resultat/resultat.html', {
        'etudiants': etudiants,
        'notes': notes,
        'moyenne_generale': round(moyenne_generale, 2),
        'total_coefficients': somme_coefficients,
        'total_coefficients_general': total_coefficients_general,
        'rang': rang,
        'nombre_etudiants': nombre_etudiants
    })


# Page note
def note(request):
    matieres = Matiere.objects.all()
    matiere_id = request.GET.get('matiere')

    notes = Note.objects.all().order_by('etudiant__nom', 'etudiant__prenom')

    if matiere_id:
        notes = notes.filter(matiere_id=matiere_id)

    return render(request, 'Note/note.html', {
        'notes': notes,
        'matieres': matieres
    })


# Page matière
def matiere(request):
    nombre_matiere = Matiere.objects.all().count()
    matieres = Matiere.objects.all().order_by('nom')
    matiere_id = request.GET.get('matiere')

    if matiere_id:
        matieres = matieres.filter(id=matiere_id)

    return render(request, 'Matiere/matiere.html', {
        'matieres': matieres,'nombre_matiere':nombre_matiere
    })


# Ajouter un étudiant
def ajouter_etudiant(request):

    if request.method == "POST":

        # Récupérer les données du formulaire
        etudiant_matricule = request.POST.get("matricule")
        etudiant_nom = request.POST.get("nom")
        etudiant_prenom = request.POST.get("prenom")
        etudiant_email = request.POST.get("email")
        etudiant_date_naiss = request.POST.get("date_naiss")

        # Enregistrer l'étudiant
        Etudiant.objects.create(
            matricule=etudiant_matricule,
            nom=etudiant_nom,
            prenom=etudiant_prenom,
            email=etudiant_email,
            date_naiss=etudiant_date_naiss
        )
        # afficher messages
        messages.success(request, "Étudiant ajouté avec succès !")

        return redirect('etudiant')

    else:
        return render(request, 'Etudiant/ajouter_etudiant.html')

# Ajouter une matiere

def ajouter_matiere(request):

    if request.method == "POST":

        # Récupérer les données du formulaire
        matiere_nom = request.POST.get("nom")
        matiere_coefficient = request.POST.get("coefficient")

        # Ajouter une matière
        Matiere.objects.create(
            nom=matiere_nom,
            coefficient=matiere_coefficient
        )
        messages.success(request, "Matière ajoutée avec succès !")
        return redirect('matiere')

    else:
        return render(request, 'Matiere/ajouter_matiere.html')

# Ajouter une note

def ajouter_note(request):
    if request.method =="POST" :
        # Reccupérer les données 
        etudiant_nom = request.POST.get("nom")
        etudiant_matiere = request.POST.get("matiere")
        etudiant_evaluation = request.POST.get("evaluation")
        etudiant_note = request.POST.get("valeur")

        # ajouter les valeurs
        Note.objects.create(
            nom = etudiant_nom,
            matiere =etudiant_matiere,
            evaluation = etudiant_evaluation,
            valeur = etudiant_note
        )
        messages.success(request, "Note ajoutée avec succès !")
        return redirect('note')
    else :
        return render(request,'Note/ajouter_note.html')


# Modifier un étudiant

def modifier_etudiant(request, id):
    etudiant = Etudiant.objects.get(id=id)

    if request.method == "POST":
        # Récupérer les nouvelles informations
        etudiant_matricule = request.POST.get("matricule")
        etudiant_nom = request.POST.get("nom")
        etudiant_prenom = request.POST.get("prenom")
        etudiant_email = request.POST.get("email")
        etudiant_date_naiss = request.POST.get("date_naiss")

        # Modifier les attributs
        etudiant.matricule = etudiant_matricule
        etudiant.nom = etudiant_nom
        etudiant.prenom = etudiant_prenom
        etudiant.email = etudiant_email
        etudiant.date_naiss = etudiant_date_naiss

        # Enregistrer
        etudiant.save()

        messages.success(request, "Modification effectuée avec succès !")
        return redirect('etudiant')

    else:
        return render(request, 'Etudiant/modifier_etudiant.html', {
            'etudiant': etudiant
        })

# Supprimer un étudiants
def supprimer_etudiant(request, id):
    if request.method == "POST":
        etudiant = Etudiant.objects.get(id=id)
        etudiant.delete()
        messages.success(request, "Étudiant supprimé avec succès !")

    return redirect('etudiant')

# Modifier une matière
def modifier_matiere(request, id):
    matiere = Matiere.objects.get(id=id)

    if request.method == "POST":
        # Récupérer les données
        matiere_nom = request.POST.get("nom")
        matiere_coefficient = request.POST.get("coefficient")

        # Modifier les attributs
        matiere.nom = matiere_nom
        matiere.coefficient = matiere_coefficient
       

        # Enregistrer
        matiere.save()

        messages.success(request, "Matière modifiée avec succès")
        return redirect('matiere')

    else:
        return render(request, 'Matiere/modifier_matiere.html', {
            'matiere': matiere
        })
# supprimer une matiere
def supprimer_matiere(request,id):
    matiere = Matiere.objects.get(id=id)
    if request.method =='POST':
        # supprimer
        matiere.delete()
        #Messages
        messages.success(request,"Matière modifier avec succès")
    return redirect('matiere')


# Ajouter note
def ajouter_note(request):

    # Récupérer tous les étudiants et toutes les matières
    etudiants = Etudiant.objects.all()
    matieres = Matiere.objects.all()

    if request.method == "POST":

        # Récupérer les données du formulaire
        etudiant_id = request.POST.get("etudiant")
        matiere_id = request.POST.get("matiere")
        evaluation = request.POST.get("evaluation")
        valeur = request.POST.get("valeur")

        # Retrouver l'étudiant et la matière
        etudiant = Etudiant.objects.get(id=etudiant_id)
        matiere = Matiere.objects.get(id=matiere_id)

        # Enregistrer la note
        note = Note.objects.create(
            etudiant=etudiant,
            matiere=matiere,
            evaluation=evaluation,
            valeur=valeur
        )

        # Préparer le message
        message = f"La note de l'étudiant {note.etudiant.nom} {note.etudiant.prenom} a été ajoutée avec succès !"

        # Message de confirmation
        messages.success(request, message)

        # Redirection vers la liste des notes
        return redirect('note')

    # Afficher le formulaire
    return render(request, 'Note/ajouter_note.html', {
        'etudiants': etudiants,
        'matieres': matieres
    })


# Modifier note
def modifier_note(request, id):

    note = Note.objects.get(id=id)

    etudiants = Etudiant.objects.all()
    matieres = Matiere.objects.all()

    if request.method == "POST":

        # Récupérer les données
        etudiant_id = request.POST.get("etudiant")
        matiere_id = request.POST.get("matiere")
        evaluation = request.POST.get("evaluation")
        valeur = request.POST.get("valeur")

        # Récupérer les objets
        etudiant = Etudiant.objects.get(id=etudiant_id)
        matiere = Matiere.objects.get(id=matiere_id)

        # Modifier les attributs
        note.etudiant = etudiant
        note.matiere = matiere
        note.evaluation = evaluation
        note.valeur = valeur

        # Enregistrer
        note.save()

        # Message
        message = f"La note de l'étudiant {note.etudiant.nom} {note.etudiant.prenom} a été modifiée avec succès."

        messages.success(request, message)

        return redirect('note')

    else:
        return render(request, 'Note/modifier_note.html', {
            'etudiants': etudiants,
            'matieres': matieres,
            'note': note
        })


# Supprimer note
def supprimer_note(request, id):

    if request.method == "POST":

        # Récupérer la note
        note = Note.objects.get(id=id)

        # Préparer le message
        message = f"La note de l'étudiant {note.etudiant.nom} {note.etudiant.prenom} a été supprimée avec succès !"

        # Supprimer la note
        note.delete()

        # Afficher le message
        messages.success(request, message)

    return redirect('note')
