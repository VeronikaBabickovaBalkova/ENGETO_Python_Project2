"""
main.py: druhý projekt do Engeto Online Python Akademie

author: Veronika Balková
email: veronika.balkova@rohde-schwarz.com
"""

# importy
import random
import time

# definice uvodnich casti
pozdrav = "Hi there!"
rozdelovac_textu = ("_" * 50 , " " * 50)
pokyny = ("I´ve generated a random 4 digit number for you." , "Let´s play a bulls and cows game.")

# print uvodnich casti
print(pozdrav)
print(*rozdelovac_textu, sep = '\n')
print(*pokyny, sep = '\n')
print(*rozdelovac_textu, sep = '\n')

# generuje tajne cislo
def generuj_tajne_cislo():
  """generuje a vraci tajne 4 mistne cislo"""
  while True:
    cislo = random.randint(1000, 9999)
    cislo_str = str(cislo)
    if len(set(cislo_str)) == 4:  # kontrola, zda má číslo 4 unikátní číslice
      return cislo_str

# vynuti si cislo a kontroluje zda je platne
def ziskej_hadani():
  """uzivatel zada cislo, toto je zkontrolovano:
      jen cisla jsou povoleny
      kontroluje zda cisla jsou 4
      kontroluje zda kazde cislo je unikatni
      kontroluje zda NEzacina na nulu"""
  while True:
    hadam = input("Enter a number: ")
    if not hadam.isdigit():
      print("Only numbers are alllowed.")
      continue
    elif len(hadam) != 4:
      print("4 numbers are required.")
      continue
    elif len(set(hadam)) != 4:
      print("Each number has to be unique.")
      continue
    elif hadam[0] == '0':
      print("Zero at start not allowed.")
      continue
    return hadam

# první vyhodnocení hádání
def vyhodnot_hadani(tajne_cislo, hadani):
    """Vyhodnotí hadané číslo a vrátí počet býků a krav:
      pro kazde cislo z tipu uzivatele, for cyklem
        byk se hleda na zaklade shody indexu v tipu
        kravy se hledaji na zaklade vyskytu v tipu"""
    byci = 0
    kravy = 0
    for i in range(4):
        if hadani[i] == tajne_cislo[i]:
            byci += 1
        elif hadani[i] in tajne_cislo:
            kravy += 1
    return byci, kravy       

# druhé vyhodnocení hádání, kde zohledňujeme množné číslo
def tiskni_vysledek(byci, kravy):
    """Řeší zohlednené bull/s a cow/s, respektive množného čísla prostřednictvím podmínky."""
    if byci <= 1:
        byci_text = "bull"
    else:
        byci_text = "bulls"

    if kravy <= 1:
        kravy_text = "cow"
    else:
        kravy_text = "cows"
    print(f"{byci} {byci_text}, {kravy} {kravy_text}")

#hlavni skript který ovládá celou hru
def hraj_hru():
    """Hlavní funkce pro celou hru, využívá výše uvedené funkce:
    - ziska 1x tajne cislo
    - ve while:
      -necha uzivatele hadat cislo, které je zároveň ověřeno
      -kazde hadani je vyhodnoceno
      -pokud je cislo uhodnuto,tak while je ukončeno 
    . navíc má počty pokusů hádání a záznam času"""
      
    tajne_cislo = generuj_tajne_cislo()
    pokusy = 0  # týká se počtu pokusů
    start_time = time.time()  # týká se záznamu času
    #print(f"Tajné číslo: {tajne_cislo}")  # Debugovací záznam pro -> výpis tajného čísla
    while True:
        hadam = ziskej_hadani()
        pokusy += 1
        byci, kravy = vyhodnot_hadani(tajne_cislo, hadam)
        tiskni_vysledek(byci, kravy)
        print(*rozdelovac_textu, sep = '\n')
        if byci == 4:
            end_time = time.time()  # zaznamenam koncovy čas
            duration = end_time - start_time  # Výpočet trvání hry
            print(f"Correct, you've guessed the right number in {pokusy} attempts!")
            print(f"It took you {duration:.2f} seconds.")
            print(*rozdelovac_textu, "That´s amazing!", sep = '\n')
            print(*rozdelovac_textu, sep='\n')
            break

# Main spouštění hry
if __name__ == "__main__":
    hraj_hru()
