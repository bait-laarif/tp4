from abc import ABC, abstractmethod


class Paiement(ABC):
    """Interface commune à tous les moyens de paiement."""

    def __init__(self, montant: float):
        if not isinstance(montant, (int, float)) or montant <= 0:
            raise ValueError("Le montant doit être strictement positif.")
        self._montant = float(montant)  # attribut protégé

    @property
    def montant(self):
        return self._montant

    @abstractmethod
    def payer(self) -> str:
        """Retourne une chaîne de confirmation."""


def luhn_valide(numero: str) -> bool:
    """Vérification de Luhn : un chiffre sur deux est doublé en partant de la droite."""
    chiffres = numero.replace(" ", "")
    if not chiffres.isdigit() or len(chiffres) < 13:
        return False
    total = 0
    for i, c in enumerate(reversed(chiffres)):
        n = int(c)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


class CarteBancaire(Paiement):
    def __init__(self, montant, numero: str, cvv: str):
        super().__init__(montant)
        if not luhn_valide(numero):
            raise ValueError("Numéro de carte invalide.")
        if not (cvv.isdigit() and len(cvv) == 3):
            raise ValueError("Le CVV doit contenir 3 chiffres.")
        self._numero = numero.replace(" ", "")
        self._cvv = cvv

    def payer(self) -> str:
        return (f"Paiement par carte bancaire de {self._montant:.2f} € "
                f"effectué (carte ****{self._numero[-4:]})")


class PayPal(Paiement):
    def __init__(self, montant, email: str, token: str):
        super().__init__(montant)
        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("Adresse e-mail invalide.")
        if not token:
            raise ValueError("Le token API est obligatoire.")
        self._email = email
        self._token = token

    def payer(self) -> str:
        return f"Paiement PayPal de {self._montant:.2f} € effectué ({self._email})"


class Crypto(Paiement):
    RESEAUX = {"BTC", "ETH", "SOL", "LTC"}

    def __init__(self, montant, wallet_id: str, reseau: str):
        super().__init__(montant)
        if not wallet_id:
            raise ValueError("Identifiant de portefeuille obligatoire.")
        if reseau.upper() not in self.RESEAUX:
            raise ValueError(f"Réseau non supporté : {reseau}")
        self._wallet_id = wallet_id
        self._reseau = reseau.upper()

    def payer(self) -> str:
        return (f"Paiement Crypto de {self._montant:.2f} € effectué "
                f"sur le réseau {self._reseau}")


def traiter_paiements(liste):
    """Polymorphisme : aucun isinstance, chaque objet sait payer."""
    for p in liste:
        print(p.payer())


if __name__ == "__main__":
    paiements = [
        CarteBancaire(120, "4539 5787 6362 1486", "123"),
        CarteBancaire(35.5, "4111111111111111", "456"),
        PayPal(80, "ali@example.com", "tok_abc123"),
        PayPal(15.99, "sara@example.com", "tok_xyz789"),
        Crypto(250, "0xA1B2C3D4", "ETH"),
        Crypto(90, "bc1qexample", "BTC"),
    ]
    traiter_paiements(paiements)