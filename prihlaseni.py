



class Uzivatel():
    def __init__(self,jmeno,prijmeni,heslo,role=None):
        self.jmeno=jmeno
        self.prijmeni=prijmeni
        self.heslo=heslo 
        self.role=role
        

    @staticmethod
    def vytvoreni_hesla(heslo,heslo2):
        """_summary_ vytvori heslo overi ze neni prazne pole a overi ze bylo zadano dvakrat

        Returns:
            _type_: _description_
        """        
        
        if heslo=="":
            raise ValueError("prazne heslo")
        
        
        
        if heslo==heslo2:
            
            return heslo
            
        else:
            raise ValueError("chyba zkuste to znovu")
            
