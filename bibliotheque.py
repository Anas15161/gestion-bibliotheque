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
            print("=== CATALOGUE - Livres Disponibles ===")
            for i, livre in enumerate(self.livres, 1):
                print(f"{i}. {livre['titre']} - {livre['auteur']}")

    def rechercher_livre(self, titre):
        print(f"\n--- Recherche du livre : '{titre}' ---")
        trouve = False
        for livre in self.livres:
            if titre.lower() in livre['titre'].lower():
                print(f"Trouvé : {livre['titre']} par {livre['auteur']}")
                trouve = True
        if not trouve:
            print(f"Aucun livre trouvé avec le titre '{titre}'.")

    def compter_livres(self):
        total = len(self.livres)
        print(f"\nNombre total de livres dans la bibliothèque : {total}")
        return total

    def supprimer_livre(self, titre):
        print(f"\n--- Suppression du livre : '{titre}' ---")
        initial_count = len(self.livres)
        self.livres = [l for l in self.livres if l['titre'].lower() != titre.lower()]
        if len(self.livres) < initial_count:
            print(f"Livre '{titre}' supprimé avec succès !")
        else:
            print(f"Livre '{titre}' non trouvé dans la bibliothèque.")

if __name__ == "__main__":
    biblio = Bibliotheque()
    print("--- Test de la bibliothèque (Partie 6 - Collab) ---")
    biblio.ajouter_livre("L'Étranger", "Albert Camus")
    biblio.ajouter_livre("Le Petit Prince", "Antoine de Saint-Exupéry")
    biblio.afficher_livres()
    biblio.rechercher_livre("Étranger")
    biblio.compter_livres()
    biblio.supprimer_livre("L'Étranger")
    biblio.afficher_livres()
    biblio.compter_livres()
