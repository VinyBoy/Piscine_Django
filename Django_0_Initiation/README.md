# Django 0 - Initiation

Ce dépôt regroupe les exercices terminés de la première journée de la formation Python-Django. L’objectif de cette partie est de revoir les bases du développement web avant d’attaquer Django lui-même : HTTP, HTML, CSS, intégration de scripts JavaScript et validation du code.

## Structure

- ex00 - script shell pour résoudre une URL bit.ly
- ex01 - CV en HTML et CSS
- ex02 - formulaire HTML relié à un script JavaScript fourni
- ex03 - reproduction fidèle d’une page web à partir d’une feuille de style imposée
- ex04 - intégration de plusieurs scripts JavaScript avec un ordre d’import précis
- ex05 - correction d’une page HTML pour la rendre conforme au W3C

## Exercices et notions clés

### Exercice 00 - Premier script shell

Cet exercice sert d’introduction au shell et à l’analyse d’une requête HTTP simple. Le script récupère l’en-tête d’une URL bit.ly, repère la redirection et extrait l’adresse finale.

Notions abordées :

- écriture d’un script exécutable en `/bin/sh`
- utilisation de `curl` pour lire des en-têtes HTTP
- filtrage de sortie avec `grep`
- découpe de texte avec `cut`
- compréhension du mécanisme de redirection HTTP

### Exercice 01 - CV en HTML

Ici, le but est de construire une page HTML propre, structurée et sémantique. L’exercice impose plusieurs types de contenus pour apprendre à organiser l’information sans mélanger fond et forme.

Notions abordées :

- structure de base d’un document HTML5
- usage des balises sémantiques pour donner du sens au contenu
- séparation HTML / CSS
- listes ordonnées et non ordonnées
- tableaux HTML et mise en forme des bordures
- utilisation de styles inline et de styles dans la balise `style`
- importance de la hiérarchie des titres et d’un contenu lisible

### Exercice 02 - Formulaire d’envoi d’emails

Cet exercice introduit les formulaires HTML et les types de champs natifs du navigateur. Le formulaire doit fonctionner avec un fichier JavaScript fourni sans le modifier, ce qui oblige à respecter précisément les attributs attendus.

Notions abordées :

- création d’un formulaire HTML
- champs natifs `text`, `number`, `tel`, `email`, `checkbox` et `radio`
- groupement des champs avec `label` et `fieldset`
- exploitation d’un script externe déjà écrit
- respect d’une interface HTML attendue par du JavaScript existant
- compréhension du lien entre structure du DOM et comportement d’un script

### Exercice 03 - Reproduction d’une page web

Le but ici est de reproduire une maquette le plus fidèlement possible à partir d’un screenshot et d’une feuille CSS fournie. L’exercice entraîne à lire une structure HTML existante et à la reconstruire de manière cohérente.

Notions abordées :

- découpage d’une page en zones logiques
- utilisation d’une feuille CSS externe imposée
- respect strict d’une structure sémantique
- gestion de la mise en page, des espacements et de la hiérarchie visuelle
- travail de précision sur le rendu final

### Exercice 04 - Intégration de snippets JavaScript

Cet exercice apprend à charger plusieurs scripts dans un ordre précis pour obtenir un comportement attendu. Le point important n’est pas d’écrire du JavaScript, mais de comprendre les dépendances entre les fichiers fournis.

Notions abordées :

- inclusion de scripts avec la balise `script`
- ordre de chargement des fichiers JavaScript
- dépendances entre fonctions définies dans plusieurs fichiers
- exécution d’un code déjà fourni sans le modifier
- compréhension du chaînage des appels jusqu’au déclenchement d’une alerte

### Exercice 05 - Validation W3C

Dernier exercice : corriger un fichier HTML pour qu’il passe la validation W3C sans erreur ni warning. L’accent est mis sur la qualité du balisage, la cohérence du document et le respect des bonnes pratiques.

Notions abordées :

- correction d’un HTML existant sans le tronquer
- respect des règles de validation W3C
- syntaxe HTML propre et cohérente
- fermeture correcte des balises et structure bien formée
- attention portée à la sémantique et aux attributs

## Ce que ce projet apprend

Cette journée d’initiation pose les bases du web côté front-end. Elle fait travailler la lecture d’un sujet technique, l’intégration de ressources existantes et la rigueur sur la structure d’une page HTML. Le fil conducteur du projet est simple : produire du code lisible, sémantique et conforme aux attentes d’un navigateur comme d’un validateur.