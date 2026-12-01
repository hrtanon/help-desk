



class Uzivatel():
    def __init__(self,jmeno,prijmeni,heslo,role=None):
        self.jmeno=jmeno
        self.prijmeni=prijmeni
        self.heslo=heslo 
        self.role=role
        


    def vytvoreni_hesla(self,heslo,heslo2):
        """_summary_ vytvori heslo overi ze neni prazne pole a overi ze bylo zadano dvakrat

        Returns:
            _type_: _description_
        """        
        
        if heslo=="":
            print(f"heslo nemuze byt prazdne")
        
        
        heslo2=input("zadej heslo znovu")
        if heslo==heslo2:
            print("heslo bylo ulozeno")
            self.heslo=heslo
            
        else:
            return f"chyba zkuste to znovu"
            
