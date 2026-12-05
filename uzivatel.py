
from werkzeug.security import generate_password_hash, check_password_hash

class Uzivatel():
    def __init__(self,jmeno,prijmeni,heslo,role=None):
        if not jmeno or not prijmeni or jmeno.strip() == "" or prijmeni.strip() == "":
            raise ValueError("Jméno a příjmení nesmí být prázdné.")
        self.jmeno=jmeno.strip()
        self.prijmeni=prijmeni.strip()
        self.heslo=None
        self.role=role
        self.nastav_heslo(heslo)
        
    
    
    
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
    @staticmethod    
    def hashovani_hesla(heslo):
        """_summary_
        zahashuje zadane heslo a vrati hash
        Args:
            heslo (_type_): _description_

        Returns:
            _type_: _description_
        """        
                
        hashe=generate_password_hash(heslo)
                
        return hashe
            
    def overeni_hesla(self,zadane_heslo):
        """_summary_ zkontroluje zda zadane heslo ktere zahashuje
        se stejnou soli jako heslo ulozene je stejne pokud ano vraci true jinak false

        Args:
            zadane_heslo (_type_): _description_

        Returns:
            _type_: _description_
        """        
        if check_password_hash(self.heslo,zadane_heslo)==True:
                    return True
        else:
                    return False
    
    
    def nastav_heslo(self,heslo):
        """_summary_ funkce je zavolana zaheshuje heslo a vraci ho v return

        Args:
            heslo (_type_): int

        Returns:
            _type_: _description_
        """        
        self.heslo=self.hashovani_hesla(heslo)
        return self.heslo
        
        
    