from note import Note

notes = []


def ajouter_note(id_etudiant, matiere, valeur):
    n = Note(id_etudiant, matiere, valeur)
    notes.append(n)
    return n


def afficher_notes():
    for n in notes:
        print(n)


def calculer_moyenne(id_etudiant):
    valeurs = [n.valeur for n in notes if n.id_etudiant == id_etudiant]
    return sum(valeurs) / len(valeurs) if valeurs else 0
