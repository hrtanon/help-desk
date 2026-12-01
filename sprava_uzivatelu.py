import random
from prihlaseni import Uzivatel



class Sprava_uzivatelu():
    def __init__(self):
        self.uzivatele=[]



    # cilem je ted vytvorit fuknci pro administratory kdy vygeneruje nahodne heslo pro techniky podle ktreho se se poprve prihlasi abych je odlisil od uzivatele







    def zalozeni_uzivatele(self,jmeno,prijmeni):
            """_summary_ zalozi uzivatele a prida ho do seznamu uzivatelu 
                pouziti fuknce vytvoreni hesla
            """  
            
            heslo=self.vytvoreni_hesla()
            uzivatel=Uzivatel(jmeno,prijmeni,heslo,"zakaznik")
            self.uzivatele.append(uzivatel)
            print("uzivatel zaregistrovan")
    
    
    def prihlaseni(self,jmeno,prijmeni,heslo):
        """_summary_ overuje zda zadavane udaje se nachazi v listu uzivatele
        pokud ano vrati true jinak cykli
    
        Returns:
            _type_: _description_
            """        
        
        for uzivatel in self.uzivatele:
            if uzivatel.jmeno==jmeno and uzivatel.prijmeni==prijmeni:
                
                if uzivatel.heslo==heslo:
                        print("jste prihlaseni")
                        return True
                else:
                    print("spatne heslo")
            else:
                print("spatne jmeno nebo prijmeni")
                



    def generace_hesla(self):
        """_summary_ vytvori nahodne heslo ktera pak zada technik od hesla technika ktrery ho tam pak zada

        Returns:
            _type_: _description_
        """        
        
        if self.role=="admin":
            for i in range(0,5):

                a=random.randint(0,99)
                nahodne_heslo+=a
            print (nahodne_heslo)
            return nahodne_heslo

        else: 
            print("nemate opravneni")




    def prihlaseni_technika(self,jmeno,prijmeni,heslo):
            """_summary_ overuje zda zadavane udaje se nachazi v listu technika
            pokud ano vrati true jinak cykli
        
            Returns:
                _type_: _description_
                """ 
            
                
                
            for uzivatel in self.uzivatele:
                if uzivatel.jmeno==jmeno and uzivatel.prijmeni==prijmeni:
                    
                    if uzivatel.heslo==heslo:
                            print("jste prihlaseni")
                            self.role="technik"
                            return True
                    else:
                                print("spatne heslo")

                else:
                    print("spatne jmeno nebo spatne prijmeni")
