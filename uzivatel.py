from werkzeug.security import generate_password_hash, check_password_hash



class Uzivatel():
    """Reprezentuje jednoho uživatele systému Help Desk (zákazníka, technika nebo admina).

    Třída zapouzdřuje veškerou práci s heslem (hashování a ověřování), aby se nikde
    v ostatních částech aplikace nepracovalo s hesly v čitelné podobě.
    """

    def __init__(self, jmeno, prijmeni, heslo, role="zakaznik",id=None,zaheshovane=False):
        """Vytvoří instanci uživatele, očistí vstupní texty a bezpečně uloží heslo.

        Proč to tak funguje:
            - Kontrola přes `not` a `.strip()` zabrání vzniku uživatele s prázdným
              jménem, mezerami nebo hodnotou `None` (např. z poškozeného formuláře).
            - Zavolání `self.nastav_heslo(heslo)` zajistí, že žádný objekt `Uzivatel`
              nemůže vzniknout s nezašifrovaným heslem.

        Args:
            jmeno (str): Křestní jméno uživatele.
            prijmeni (str): Příjmení uživatele.
            heslo (str): Heslo v původní podobě (při vzniku se ihned zahashuje).
            role (str | None): Oprávnění uživatele v systému (např. 'zakaznik', 'technik', 'admin').

        Raises:
            ValueError: Pokud je jméno nebo příjmení prázdné.
        """
        if not jmeno or not prijmeni or jmeno.strip() == "" or prijmeni.strip() == "":
            raise ValueError("Jméno a příjmení nesmí být prázdné.")
        self.jmeno = jmeno.strip()
        self.prijmeni = prijmeni.strip()
        
        self.role = role
        self.id=id
        if zaheshovane==False:
                    self.nastav_heslo(heslo)
                    
        else:
            self.heslo=heslo

    @staticmethod
    def vytvoreni_hesla(heslo, heslo2):
        """Ověří platnost a shodu dvou zadaných hesel před vytvořením nebo změnou účtu.

        Proč je to @staticmethod a proč nehashuje:
            - Validace probíhá ještě předtím, než objekt `Uzivatel` vůbec vznikne,
              proto nepotřebuje přístup k `self`.
            - Vrací nezašifrované heslo, protože o samotný hash se postará až `__init__`
              nebo `nastav_heslo` (jinak by se heslo zahashovalo dvakrát a nešlo by se přihlásit).

        Args:
            heslo (str): První zadané heslo.
            heslo2 (str): Potvrzení hesla z druhého pole formuláře.

        Returns:
            str: Ověřené heslo v původní podobě.

        Raises:
            ValueError: Pokud je heslo prázdné nebo se obě hesla neshodují.
        """
        if heslo == "":
            raise ValueError("prazne heslo")

        if heslo == heslo2:
            return heslo
        else:
            raise ValueError("chyba zkuste to znovu")

    @staticmethod
    def hashovani_hesla(heslo):
        """Převede čitelné heslo na jednosměrný kryptografický otisk (hash) se solí.

        Proč to tak funguje:
            Knihovna `werkzeug.security` automaticky přidá náhodnou sůl (salt), takže
            dva uživatelé se stejným heslem mají v systému úplně jiný řetězec
            a původní heslo nelze zpětně dešifrovat.

        Args:
            heslo (str): Čitelné heslo k zašifrování.

        Returns:
            str: Výsledný hash bezpečný pro uložení do paměti nebo databáze.
        """
        hashe = generate_password_hash(heslo)
        return hashe

    def overeni_hesla(self, zadane_heslo):
        """Porovná heslo zadané při přihlášení s uloženým hashem uživatele.

        Proč to tak funguje:
            Funkce `check_password_hash` si z `self.heslo` vytáhne původní sůl,
            zahashuje s ní `zadane_heslo` a bezpečně porovná oba otisky.

        Args:
            zadane_heslo (str): Heslo zadané uživatelem do přihlašovacího formuláře.

        Returns:
            bool: `True`, pokud heslo souhlasí, jinak `False`.
        """
        if check_password_hash(self.heslo, zadane_heslo) == True:
            return True
        else:
            return False

    def nastav_heslo(self, heslo):
        """Zahashuje nové heslo a uloží ho do atributu `self.heslo`.

        Proč existuje jako samostatná metoda:
            Metoda `__init__` se spustí jen jednou při vzniku uživatele. Tato metoda
            umožňuje bezpečně nastavit a přepsat heslo nejen při registraci, ale
            kdykoliv později při změně hesla.

        Args:
            heslo (str): Nové heslo v původní podobě.

        Returns:
            str: Nově uložený hash hesla.
        """
        self.heslo = self.hashovani_hesla(heslo)
        return self.heslo