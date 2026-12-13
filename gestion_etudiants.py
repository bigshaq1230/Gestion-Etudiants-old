from etudiant import Etudiant

etudiants = []


def ajouter_etudiant(id, nom, prenom):
    e = Etudiant(id, nom, prenom)
    etudiants.append(e)
    return e


def supprimer_etudiant(id):
    for e in etudiants:
        if e.id == id:
            etudiants.remove(e)
            return True
    return False


def afficher_etudiants():
    for e in etudiants:
        print(e)


def rechercher_etudiant(id):
    return next((e for e in etudiants if e.id == id), None)
