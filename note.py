class Note:
    def __init__(self, id_etudiant, matiere, valeur):
        self.id_etudiant = id_etudiant
        self.matiere = matiere
        if not 0 <= valeur <= 20:
            raise ValueError("note hors [0, 20]")
        self.valeur = valeur

    def __str__(self):
        return f"Note[{self.id_etudiant}] {self.matiere} : {self.valeur}"
