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


def spust_menu(helpdesk, sprava, prihlaseny):
    while True:
        print(f"\n--- HELP DESK (Přihlášen: {prihlaseny.jmeno} {prihlaseny.prijmeni}) ---")
        print("1. Nový úkol")
        print("2. Seznam úkolů")
        print("3. Vyhledat úkol")
        print("4. Smazat úkol")
        print("5. Změnit status úkolu")
        print("6. Přidat popis k úkolu")
        print("7. Změna hesla")
        print("8. Odhlásit se")

        volba = input("Vyber možnost: ")

        try:
            if volba == "1":
                title = input("Zadej název úkolu: ")
                popis = input("Zadej popis: ")
                coment = input("Zadej komentář (nepovinný): ")
                helpdesk.novy_task(title, popis, prihlaseny.jmeno, coment)

            elif volba == "2":
                helpdesk.seznam()

            elif volba == "3":
                id = int(input("Zadej ID úkolu: "))
                task = helpdesk.najdi_dle_id(id)
                if task is None:
                    print("Task nebyl nalezen.")
                else:
                    print(task.info())

            elif volba == "4":
                id = int(input("Zadej ID úkolu ke smazání: "))
                helpdesk.delete_dle_id(id)

            elif volba == "5":
                id = int(input("Zadej ID úkolu: "))
                status = input("Nový status (hotovo, probiha, ceka, opravuje se): ")
                vysledek = helpdesk.zmena_statusu(id, status)
                if vysledek:
                    print(vysledek)

            elif volba == "6":
                id = int(input("Zadej ID úkolu: "))
                task = helpdesk.najdi_dle_id(id)
                if task is None:
                    print("Task nebyl nalezen.")
                else:
                    print(task.vypis_popis())
                    novy_popis = input("Zadej doplňující popis: ")
                    print(helpdesk.pridat_popis(id, novy_popis))

            elif volba == "7":
                stare_heslo = input("Zadej současné heslo: ")
                nove_heslo1 = input("Zadej nové heslo: ")
                nove_heslo2 = input("Zadej nové heslo znovu: ")
                sprava.zmena_hesla(prihlaseny.jmeno, stare_heslo, nove_heslo1, nove_heslo2)
                print("Heslo bylo úspěšně změněno.")

            elif volba == "8":
                print("Odhlašuji uživatele.")
                break

            else:
                print("Neplatná volba.")

        except ValueError as e:
            print(f"Chyba: {e}")