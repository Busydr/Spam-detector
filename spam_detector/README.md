# Spam Detector

Un programme Python qui analyse un message et détecte s'il s'agit d'un spam ou non.

## Ce que le programme fait

- Lit un message entré par l'utilisateur
- Analyse le message mot par mot
- Compare chaque mot avec une liste de mots suspects
- Calcule un score de spam en pourcentage
- Affiche le résultat : SPAM ou PAS SPAM
- Sauvegarde chaque analyse dans un fichier historique.txt

## Logique de détection

score = nombre de mots suspects / nombre total de mots x 100

- Score > 20% → SPAM
- Score <= 20% → PAS SPAM

## Technologies utilisées

- Python 3
- Programmation orientée objet (Classes)
- Manipulation de fichiers

## Comment utiliser le programme

1. Clone le dépôt
2. Exécute le programme :
python spam_detector.py
3. Entre ton message quand le programme le demande
4. Le résultat s'affiche dans le terminal
5. L'analyse est sauvegardée dans historique.txt

## Exemple de résultat

Message : Félicitations ! Vous avez gagnez un cadeau gratuit cliquez ici
Résultat : SPAM
Score : 40.0%

## Auteur

Chacour — Étudiant en L1 Génie Informatique
Université Aube Nouvelle, Bobo-Dioulasso
Objectif : Spécialiste NLP + Deep Learning