from database import menu_principal
from controle import menu_principal
 
def main():
    print("Iniciando sistema...")
    criar_tabelas()
    menu_principal()

if __name__ == "__main__":
    main()
