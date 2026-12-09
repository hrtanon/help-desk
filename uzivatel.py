from werkzeug.security import generate_password_hash, check_password_hash


class Uzivatel:
    """Reprezentuje uživatele systému Help Desk a bezpečně spravuje jeho heslo."""

    def __init__(self, jmeno, prijmeni, heslo, role="zakaznik", id=None, zaheshovane=False):
        """Vytvoří instanci uživatele, očistí texty a uloží zahashované heslo."""
        if not jmeno or not prijmeni or jmeno.strip() == "" or prijmeni.strip() == "":
            raise ValueError("Jméno a příjmení nesmí být prázdné.")
        self.jmeno = jmeno.strip()
        self.prijmeni = prijmeni.strip()
        self.role = role
        self.id = id

        if not zaheshovane:
            self.nastav_heslo(heslo)
        else:
            self.heslo = heslo

    @staticmethod
    def vytvoreni_hesla(heslo, heslo2):
        """Ověří, že heslo není prázdné a obě zadaná hesla se shodují."""
        if heslo == "":
            raise ValueError("prazne heslo")
        if heslo == heslo2:
            return heslo
        raise ValueError("chyba zkuste to znovu")

    @staticmethod
    def hashovani_hesla(heslo):
        """Převede čitelné heslo na jednosměrný kryptografický hash se solí."""
        return generate_password_hash(heslo)

    def overeni_hesla(self, zadane_heslo):
        """Porovná heslo zadané při přihlášení s uloženým hashem (vrací True/False)."""
        return check_password_hash(self.heslo, zadane_heslo)

    def nastav_heslo(self, heslo):
        """Zahashuje nové heslo a uloží ho do atributu self.heslo."""
        self.heslo = self.hashovani_hesla(heslo)
        return self.heslo