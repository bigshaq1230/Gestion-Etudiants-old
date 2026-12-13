from note import Note

notes = []


def ajouter_note(id_etudiant, matiere, valeur):
    n = Note(id_etudiant, matiere, valeur)
    notes.append(n)
    return n
