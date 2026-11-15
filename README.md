Application Python de gestion des ventes
Présentation
Cette application console permet de gérer une liste de ventes (produit, catégorie, quantité, prix unitaire, date). Le programme est réalisé en Python dans un seul fichier main.py. Les données sont conservées en mémoire pendant l'exécution.
Fonctionnalités
•	Ajouter une vente : saisie du produit, de la catégorie, de la quantité, du prix unitaire et de la date. Chaque vente reçoit un identifiant unique.
•	Afficher les ventes : affichage sous forme de tableau, avec le nombre de ventes. Un message est affiché si la liste est vide.
•	Rechercher une vente : recherche par produit ou par catégorie, sans distinction entre majuscules et minuscules.
•	Modifier une vente : modification d'une vente à partir de son ID. La touche Entrée conserve l'ancienne valeur.
•	Supprimer une vente : suppression après confirmation (o / n).
•	Quitter : fermeture du programme (option 0).
•	Contrôles de saisie : 
o	texte non vide ;
o	quantité entière strictement positive ;
o	prix strictement positif (la virgule est acceptée) ;
o	date valide au format JJ/MM/AAAA.
•	Toute option de menu invalide affiche un message d'erreur.
Étapes réalisées
1.	Création du fichier main.py.
2.	Développement des fonctions de saisie contrôlée (texte, entier, réel, date).
3.	Ajout de la fonctionnalité d'ajout avec génération d'un identifiant unique.
4.	Ajout de l'affichage des ventes sous forme de tableau.
5.	Ajout de la recherche par produit ou par catégorie.
6.	Ajout de la modification et de la suppression (avec confirmation).
7.	Création du menu principal et gestion de l'interruption du programme (Ctrl+C).
8.	Vérification du fonctionnement général.
Exécution dans Visual Studio Code
1.	Ouvrir le dossier du projet dans VS Code.
2.	Ouvrir le fichier main.py.
3.	Cliquer sur le bouton Run Python File (▶) en haut à droite de l'éditeur.
4.	Suivre les choix affichés dans le terminal.
Structure du projet
•	main.py : code source de l'application.
•	README.md : présentation du projet et méthode d'exécution.

