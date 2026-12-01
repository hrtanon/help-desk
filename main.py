from modules import menu
from modules.help_desk import Help_desk



if __name__ == "__main__":
    helpdesk = Help_desk()
    menu.spust_menu(helpdesk)