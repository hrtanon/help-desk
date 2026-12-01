from modules import menu
from modules.help_desk import Help_desk
from sprava_uzivatelu import Sprava_uzivatelu



if __name__ == "__main__":
    sprava = Sprava_uzivatelu()
    helpdesk = Help_desk()
    menu.spust_menu(helpdesk,sprava)