class DetecteurSpam:

    def __init__(self):
        self.mots_suspects = ["gratuit", "urgent", "gagnez", "cliquez",
                              "offre", "promotion", "argent", "cadeau",
                              "gagne", "felicitations", "exclusif"]
        self.dernier_message = ""
        self.dernier_resultat = ""
        self.dernier_score = 0

    def analyser(self, message):
        self.dernier_message = message
        mots = message.lower().split()
        total = len(mots)

        # compter les mots suspects
        nbr_suspects = 0
        for mot in mots:
            if mot in self.mots_suspects:
                nbr_suspects += 1

        # calculer le score
        score = round(nbr_suspects / total * 100, 2)
        self.dernier_score = score

        # décider
        if score > 20:
            self.dernier_resultat = "SPAM"
        else:
            self.dernier_resultat = "PAS SPAM"

        print("Résultat :", self.dernier_resultat)
        print("Score :", score, "%")

    def sauvegarder(self):
        with open("historique.txt", "a" , encoding="utf-8") as f:
            f.write("Message : " + self.dernier_message + "\n")
            f.write("Résultat : " + self.dernier_resultat + "\n")
            f.write("Score : " + str(self.dernier_score) + "%\n")
            f.write("---\n")
        print("Sauvegardé dans historique.txt")

# Programme principal
detecteur = DetecteurSpam()
message = input("Entrez votre message : ")
detecteur.analyser(message)
detecteur.sauvegarder()