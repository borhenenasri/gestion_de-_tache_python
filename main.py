from datetime import datetime
 
FORMAT_DATE = "%d/%m/%Y"
 
 
# ----------------------------------------------------------------------
# Saisies controlees
# ----------------------------------------------------------------------
def saisir_texte(message):
    """Demande un texte non vide."""
    while True:
        texte = input(message).strip()
        if texte:
            return texte
        print("  Erreur : ce champ ne peut pas etre vide.")
 
 
def saisir_entier_positif(message):
    """Demande un entier strictement positif."""
    while True:
        try:
            valeur = int(input(message))
            if valeur > 0:
                return valeur
            print("  Erreur : la valeur doit etre superieure a 0.")
        except ValueError:
            print("  Erreur : veuillez entrer un nombre entier.")
 
 
def saisir_flottant_positif(message):
    """Demande un nombre reel strictement positif."""
    while True:
        try:
            valeur = float(input(message).replace(",", "."))
            if valeur > 0:
                return valeur
            print("  Erreur : la valeur doit etre superieure a 0.")
        except ValueError:
            print("  Erreur : veuillez entrer un nombre (ex. 12.5).")
 
 
def saisir_date(message):
    """Demande une date valide au format JJ/MM/AAAA."""
    while True:
        texte = input(message).strip()
        try:
            datetime.strptime(texte, FORMAT_DATE)
            return texte
        except ValueError:
            print("  Erreur : date invalide. Format attendu : JJ/MM/AAAA.")
 
 
# ----------------------------------------------------------------------
# Fonctions de gestion des ventes
# ----------------------------------------------------------------------
def generer_id(ventes):
    """Retourne un identifiant unique (max + 1)."""
    if not ventes:
        return 1
    return max(v["id"] for v in ventes) + 1
 
 
def trouver_vente(ventes, id_vente):
    """Retourne la vente d'identifiant donne, ou None."""
    for vente in ventes:
        if vente["id"] == id_vente:
            return vente
    return None
 
 
def ajouter_vente(ventes):
    """Saisit une nouvelle vente et l'ajoute a la liste."""
    print("\n--- Ajouter une vente ---")
    vente = {
        "id": generer_id(ventes),
        "produit": saisir_texte("Produit : "),
        "categorie": saisir_texte("Categorie : "),
        "quantite": saisir_entier_positif("Quantite : "),
        "prix_unitaire": saisir_flottant_positif("Prix unitaire : "),
        "date": saisir_date("Date (JJ/MM/AAAA) : "),
    }
    ventes.append(vente)
    print(f"Vente ajoutee (ID {vente['id']}).")
 
 
def afficher_ventes(liste):
    """Affiche une liste de ventes sous forme de tableau."""
    if not liste:
        print("Aucune vente a afficher.")
        return
    print(f"\n{'ID':<4}{'Produit':<18}{'Categorie':<16}{'Qte':>5}"
          f"{'Prix unit.':>12}{'Date':>13}")
    print("-" * 68)
    for v in liste:
        print(f"{v['id']:<4}{v['produit']:<18}{v['categorie']:<16}"
              f"{v['quantite']:>5}{v['prix_unitaire']:>12.2f}{v['date']:>13}")
    print(f"\n{len(liste)} vente(s).")
 
 
def rechercher_ventes(ventes):
    """Recherche par produit ou par categorie (sans tenir compte de la casse)."""
    print("\n--- Rechercher ---")
    print("1. Par produit")
    print("2. Par categorie")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        champ = "produit"
    elif choix == "2":
        champ = "categorie"
    else:
        print("Choix invalide.")
        return
    terme = saisir_texte("Terme recherche : ").lower()
    resultats = [v for v in ventes if terme in v[champ].lower()]
    afficher_ventes(resultats)
 
 
def modifier_vente(ventes):
    """Modifie une vente existante (Entree = garder l'ancienne valeur)."""
    print("\n--- Modifier une vente ---")
    if not ventes:
        print("Aucune vente enregistree.")
        return
    vente = trouver_vente(ventes, saisir_entier_positif("ID de la vente : "))
    if vente is None:
        print("Vente introuvable.")
        return
    print("Laissez vide (Entree) pour conserver la valeur actuelle.")
 
    nouveau = input(f"Produit [{vente['produit']}] : ").strip()
    if nouveau:
        vente["produit"] = nouveau
 
    nouveau = input(f"Categorie [{vente['categorie']}] : ").strip()
    if nouveau:
        vente["categorie"] = nouveau
 
    nouveau = input(f"Quantite [{vente['quantite']}] : ").strip()
    if nouveau:
        try:
            quantite = int(nouveau)
            if quantite > 0:
                vente["quantite"] = quantite
            else:
                print("  Quantite ignoree (doit etre > 0).")
        except ValueError:
            print("  Quantite ignoree (entier attendu).")
 
    nouveau = input(f"Prix unitaire [{vente['prix_unitaire']}] : ").strip()
    if nouveau:
        try:
            prix = float(nouveau.replace(",", "."))
            if prix > 0:
                vente["prix_unitaire"] = prix
            else:
                print("  Prix ignore (doit etre > 0).")
        except ValueError:
            print("  Prix ignore (nombre attendu).")
 
    nouveau = input(f"Date [{vente['date']}] : ").strip()
    if nouveau:
        try:
            datetime.strptime(nouveau, FORMAT_DATE)
            vente["date"] = nouveau
        except ValueError:
            print("  Date ignoree (format JJ/MM/AAAA attendu).")
 
    print("Vente modifiee.")
 
 
def supprimer_vente(ventes):
    """Supprime une vente apres confirmation."""
    print("\n--- Supprimer une vente ---")
    if not ventes:
        print("Aucune vente enregistree.")
        return
    vente = trouver_vente(ventes, saisir_entier_positif("ID de la vente : "))
    if vente is None:
        print("Vente introuvable.")
        return
    afficher_ventes([vente])
    confirmation = input("Confirmer la suppression (o/n) ? ").strip().lower()
    if confirmation == "o":
        ventes.remove(vente)
        print("Vente supprimee.")
    else:
        print("Suppression annulee.")
 
 
# ----------------------------------------------------------------------
# Menu et programme principal
# ----------------------------------------------------------------------
def afficher_menu():
    print("\n========== GESTION DES VENTES ==========")
    print("1. Ajouter une vente")
    print("2. Afficher les ventes")
    print("3. Rechercher une vente")
    print("4. Modifier une vente")
    print("5. Supprimer une vente")
    print("0. Quitter")
 
 
def main():
    ventes = []  # liste de dictionnaires (donnees en memoire)
    try:
        while True:
            afficher_menu()
            choix = input("Votre choix : ").strip()
            if choix == "1":
                ajouter_vente(ventes)
            elif choix == "2":
                afficher_ventes(ventes)
            elif choix == "3":
                rechercher_ventes(ventes)
            elif choix == "4":
                modifier_vente(ventes)
            elif choix == "5":
                supprimer_vente(ventes)
            elif choix == "0":
                print("Au revoir !")
                break
            else:
                print("Choix invalide, veuillez recommencer.")
    except (KeyboardInterrupt, EOFError):
        print("\nProgramme interrompu. Au revoir !")