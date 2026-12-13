from etudiant import Etudiant

etudiants = []


def ajouter_etudiant(id, nom, prenom):
    e = Etudiant(id, nom, prenom)
    etudiants.append(e)
    return e
