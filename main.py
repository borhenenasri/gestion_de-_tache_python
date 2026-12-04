taches = []
def afficher_taches(taches):
    if not taches:
        print("Aucune tâche disponible.")
        return
    print("\n--- Liste des tâches ---")
    for idx, tache in enumerate(taches, start=1):
        etat = tache.get("etat", "À faire")
        titre = tache.get("titre", "")
        print(f"{idx}. [{etat}] {titre}")


def ajouter_tache(taches):
    titre = input("Titre de la nouvelle tâche : ").strip()
    if not titre:
        print("Le titre ne peut pas être vide.")
        return
    taches.append({"titre": titre, "etat": "À faire"})
    print("Tâche ajoutée.")


def rechercher_tache(taches):
    mot_cle = input("Mot-clé à rechercher : ").strip().lower()
    if not mot_cle:
        print("Veuillez saisir un mot-clé.")
        return
    resultats = [
        (idx, t)
        for idx, t in enumerate(taches, start=1)
        if mot_cle in t.get("titre", "").lower()
    ]
    if not resultats:
        print("Aucune tâche correspondante.")
        return
    print("\n--- Résultats de recherche ---")
    for idx, tache in resultats:
        print(f"{idx}. [{tache.get('etat', 'À faire')}] {tache.get('titre', '')}")


def demander_numero_valide(taches):
    if not taches:
        print("La liste des tâches est vide.")
        return None
    saisie = input("Numéro de la tâche : ").strip()
    if not saisie.isdigit():
        print("Numéro invalide : veuillez saisir un entier positif.")
        return None
    num = int(saisie)
    if num < 1 or num > len(taches):
        print("Numéro de tâche inexistant.")
        return None
    return num - 1


def supprimer_tache(taches):
    afficher_taches(taches)
    index = demander_numero_valide(taches)
    if index is None:
        return
    titre = taches[index].get("titre", "")
    confirmation = input(f"Confirmer la suppression de '{titre}' ? (o/n) : ").strip().lower()
    if confirmation in ("o", "oui"):
        taches.pop(index)
        print("Tâche supprimée.")
    else:
        print("Suppression annulée.")


def marquer_comme_terminee(taches):
    afficher_taches(taches)
    index = demander_numero_valide(taches)
    if index is None:
        return
    taches[index]["etat"] = "Terminée"
    print("Tâche marquée comme Terminée.")


def afficher_menu():
    print("\n=== Gestionnaire de tâches V2 (Binôme 2) ===")
    print("1. Ajouter")
    print("2. Afficher")
    print("3. Rechercher")
    print("4. Supprimer")
    print("5. Marquer comme terminée")
    print("6. Quitter")


def main():
    taches = []
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            ajouter_tache(taches)
        elif choix == "2":
            afficher_taches(taches)
        elif choix == "3":
            rechercher_tache(taches)
        elif choix == "4":
            supprimer_tache(taches)
        elif choix == "5":
            marquer_comme_terminee(taches)
        elif choix == "6":
            print("Au revoir.")
            break
        else:
            print("Choix invalide. Veuillez choisir entre 1 et 6.")


if __name__ == "__main__":
    main()

