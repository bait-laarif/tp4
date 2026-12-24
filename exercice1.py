class Animal:
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie")


class Chien(Animal):
    def parler(self):
        return "Ouaf !"


class Chat(Animal):
    def parler(self):
        return "Miaou !"


class Vache(Animal):
    def parler(self):
        return "Meuh !"


class Robot:
    """N'hérite pas d'Animal : duck typing, il suffit d'avoir parler()."""
    def parler(self):
        return "Bip boup !"


def faire_parler(etre):
    print(etre.parler())


if __name__ == "__main__":
    animaux = [Chien(), Chat(), Chien(), Vache(), Robot()]
    for a in animaux:
        faire_parler(a)