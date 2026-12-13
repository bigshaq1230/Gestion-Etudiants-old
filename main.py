from etudiant import Etudiant
from note import Note


def afficher_message():
    print("Bienvenue")


if __name__ == "__main__":
    afficher_message()
    e = Etudiant(1, "Ben Hamad", "Ahmad")
    n = Note(1, "DevOps", 17)
    print(e)
    print(n)
