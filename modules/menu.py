from sprava_uzivatelu import Sprava_uzivatelu
sprava = Sprava_uzivatelu()


def prihlaseni(helpdesk, sprava):
    while True:
        print("\n--- PŘIHLÁŠENÍ ---")
        print("1. Přihlášení")
        print("2. Registrace")
        print("3. Konec")

        volba1 = input("Zadej volbu: ")

        try:
            if volba1 == "1":
                jmeno = input("Zadej jméno: ")
                prijmeni = input("Zadej příjmení: ")
                heslo = input("Zadej heslo: ")
                prihlaseny = sprava.prihlaseni(jmeno, prijmeni, heslo)
                spust_menu(helpdesk, sprava, prihlaseny)

            elif volba1 == "2":
                jmeno = input("Zadej jméno: ")
                prijmeni = input("Zadej příjmení: ")
                heslo = input("Zadej heslo: ")
                heslo2 = input("Zadej heslo znovu: ")
                sprava.zalozeni_uzivatele(jmeno, prijmeni, heslo, heslo2)

            elif volba1 == "3":
                print("Ukončuji program.")
                return

            else:
                print("Neplatná volba.")

        except ValueError as e:
            print(f"Chyba: {e}")




def spust_menu(helpdesk):
    
    while True:
        print("\n--- HELP DESK ---")
        print("1. Nový úkol")
        print("2. Seznam úkolů")
        print("3. Vyhledat úkol")
        print("4. Smazat úkol")
        print("5. Konec")

        volba = input("Vyber možnost: ")

        if volba == "1":
            
            title = input("Zadej název úkolu: ")
            popis = input("Zadej popis: ")
            coment = input("Zadej komentář (nepovinný): ")
            uzivatel="x"
            helpdesk.novy_task(title, popis,uzivatel,coment)

        elif volba == "2":
            helpdesk.seznam()

        elif volba == "3":
            try:
                id = int(input("Zadej ID úkolu: "))
                task = helpdesk.najdi_dle_id(id)

                if task is None:
                    print("Task nebyl nalezen.")
                else:
                    print(task.info())

            except ValueError:
                print("ID musí být číslo.")

        elif volba == "4":
            try:
                id = int(input("Zadej ID úkolu ke smazání: "))
                helpdesk.delete_dle_id(id)

            except ValueError:
                print("ID musí být číslo.")

        elif volba == "5":
            print("Ukončuji HelpDesk.")
            break

        else:
            print("Neplatná volba.")

