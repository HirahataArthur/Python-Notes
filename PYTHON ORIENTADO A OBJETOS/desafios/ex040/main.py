from classes import *

def main():
    u = [Usuario("Arthur", "sla@klail.com"), Usuario("Lorax", "lorax@treemail.com")]
    a = [Aluno("Arthur", "ADS", "4 periodo"), Aluno("Solaire", "Marketing", "3 periodo")]

    exportar_dados(JSON(), u)
    exportar_dados(XML(), a)



if __name__ == '__main__': main()

