# -*- coding: utf-8 -*-
class Bibliotheque:
    def __init__(self):
        self.livres = []

    def ajouter_livre(self, titre, auteur):
        self.livres.append({"titre": titre, "auteur": auteur})
        print(f"Livre '{titre}' ajouté avec succès !")

    def afficher_livres(self):
        if not self.livres:
            print("La bibliothèque est vide.")
        else:
            print("=== Liste des livres disponibles ===")
            for i, livre in enumerate(self.livres, 1):
                print(f"{i}. {livre['titre']} - {livre['auteur']}")

if __name__ == "__main__":
    biblio = Bibliotheque()
    print("--- Test de la bibliothèque (Partie 1) ---")
    biblio.ajouter_livre("L'Étranger", "Albert Camus")
    biblio.ajouter_livre("Le Petit Prince", "Antoine de Saint-Exupéry")
    biblio.afficher_livres()
