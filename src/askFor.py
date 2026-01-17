def AName(question: str) -> str:
    """
    Fait saisir un nom tant que l'entrée utilisateur n'est pas conforme.
    Un nom doit contenir uniquement des lettres.
    """
    while True:
        try:
            reponse = input(question)
            if not reponse.isalpha():
                raise Exception("Le nom ne doit contenir que des lettres.")
        except Exception as E:
            print(E)
        else:
            return reponse


def ANumber(question: str) -> int:
    """
    Fait saisir un nombre tant que l'entrée utilisateur n'est pas conforme.
    Un nombre doit contenir uniquement des chiffres.
    """
    while True:
        try:
            reponse = int(input(question))
        except ValueError:
            print("Vous n'avez pas entré un nombre.")
        except Exception as E:
            print(E)
        else:
            return reponse


def ABoundedNumber(question: str, nbMin: int, nbMax: int) -> int:
    """
    Fait saisir un nombre tant que l'entrée utilisateur n'est pas conforme.
    Un nombre doit contenir uniquement des chiffres.
    Le nombre doit être compris entre nbMin et nbMax.
    """
    while True:
        try:
            reponse = int(input(question))
            if reponse < nbMin or reponse > nbMax:
                raise Exception(
                    f"Le nombre doit être compris entre {nbMin} et {nbMax}."
                )
        except ValueError:
            print("Vous n'avez pas entré un nombre.")
        except Exception as E:
            print(E)
        else:
            return reponse


def APositiveNumber(question: str) -> int:
    """
    Fait saisir un nombre tant que l'entrée utilisateur n'est pas conforme.
    Le nombre doit contenir uniquement des chiffres.
    Le nombre doit être positif.
    """
    while True:
        try:
            reponse = int(input(question))
            if reponse < 0:
                raise Exception("Le nombre doit être positif.")
        except ValueError:
            print("Vous n'avez pas entré un nombre.")
        except Exception as E:
            print(E)
        else:
            return reponse


def ABornDate(question: str) -> str:
    """
    Fait saisir un date de naissance tant que l'entrée utilisateur n'est pas conforme.
    Une date de naissance doit contenir uniquement des chiffres et des '/'.
    La date de naissance doit correspondre à une personne majeure.
    """
    while True:
        try:
            date = input(f"{question} (jj/mm/aaaa) : ")
            jour, mois, annee = date.split("/")
            if (
                int(jour) < 1
                or int(jour) > 31
                or int(mois) < 1
                or int(mois) > 12
                or int(annee) < 1930
                or int(annee) > 2025
            ):
                raise Exception("La date n'est pas valide.")
            if 2025 - int(annee) < 18:
                raise Exception("Vous devez avoir plus de 18 ans.")
        except ValueError:
            print("Vous n'avez pas entré une date.")
        except Exception as E:
            print(E)
        else:
            return date


def ADate(question: str) -> str:
    """
    Fait saisir un date tant que l'entrée utilisateur n'est pas conforme.
    Une date  doit contenir uniquement des chiffres et des '-'.
    La date doit être de l'année en cours (2024 ou 2025 ou 2026).
    """
    while True:
        try:
            date = input(f"{question} (jj-mm-aaaa) : ")
            jour, mois, annee = date.split("-")
            if (
                int(jour) < 1
                or int(jour) > 31
                or int(mois) < 1
                or int(mois) > 12
                or int(annee) < 2024
                or int(annee) > 2026
            ):
                raise Exception("La date n'est pas valide.")
        except ValueError:
            print("Vous n'avez pas entré une date.")
        except Exception as E:
            print(E)
        else:
            return date


def APassword(question: str) -> str:
    """
    Fait saisir un mot de passe tant que l'entrée utilisateur n'est pas conforme.
    Un mot de passe doit contenir uniquement des chiffres et des lettres.
    Un mot de passe doit contenir 8 caractères.
    """
    while True:
        try:
            reponse = input(question)
            if len(reponse) < 8:
                raise Exception("Le mot de passe doit contenir au moins 8 caractères.")
        except Exception as E:
            print(E)
        else:
            return reponse


def AEmail(question: str) -> str:
    """
    Fait saisir une adresse email tant que l'entrée utilisateur n'est pas conforme.
    Une adresse email doit contenir au minimum un '@' et un '.' après le '@'.
    """
    while True:
        try:
            reponse = input(question)
            if "@" not in reponse or "." not in reponse:
                raise Exception("L'email n'est pas valide.")
            if reponse.count("@") > 1 or reponse.count(".") > 1:
                raise Exception("L'email n'est pas valide.")
            if reponse.index("@") > reponse.index("."):
                raise Exception("L'email n'est pas valide.")
            if len(reponse) < 5:
                raise Exception("L'email n'est pas valide.")
        except Exception as E:
            print(E)
        else:
            return reponse


def APhoneNumber(question: str) -> str:
    """
    Fait saisir un numéro de téléphone tant que l'entrée utilisateur n'est pas conforme.
    Un numéro de téléphone doit être composé de 10 chiffres.
    """
    while True:
        try:
            reponse = input(question)
            if len(reponse) != 10:
                raise Exception("Le numéro de téléphone doit contenir 10 chiffres.")
            if not reponse.isdigit():
                raise Exception(
                    "Le numéro de téléphone doit contenir que des chiffres."
                )
            if reponse[0] != "0":
                raise Exception("Le numéro de téléphone doit commencer par 0.")
        except Exception as E:
            print(E)
        else:
            return reponse
