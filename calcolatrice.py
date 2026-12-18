class Calcolatrice:
    def __init__(self, storico="storico.txt"):
        self.storico = storico

    def lista_storico(self):
        print("\nStorico delle operazioni:")
        for operazione in self.leggi_storico():
            print(operazione)

    def leggi_storico(self):
            with open(self.storico, "r") as file:
                return file.readlines()

    def salva_operazione(self, operazione):
        with open(self.storico, "a") as file:
            file.write(operazione)

    def cancella_storico(self):
        with open(self.storico, "w") as file:
            file.truncate()

    def somma(self, a, b):
        risultato = a + b
        print(f"\nLa somma é: {risultato}")
        self.salva_operazione(f"{a} + {b} = {risultato}\n")
        return risultato

    def sottrazione(self, a, b):
        risultato = a - b
        print(f"\nLa sottrazione é: {risultato}")
        self.salva_operazione(f"{a} - {b} = {risultato}\n")
        return risultato

    def moltiplicazione(self, a, b):
        risultato = a * b
        print(f"\nLa moltiplicazione é: {risultato}")
        self.salva_operazione(f"{a} * {b} = {risultato}\n")
        return risultato

    def divisione(self, a, b):
        risultato = a / b
        print(f"\nLa divisione é: {risultato}")
        self.salva_operazione(f"{a} / {b} = {risultato}\n")
        return risultato

    def resto(self, a, b):
        risultato = a % b
        print(f"Il resto é: {risultato}")
        self.salva_operazione(f"{a} % {b} = {risultato}\n")
        return risultato

    def menu(self):
        print("Benvenuto nella calcolatrice\n")
        print("1. Somma")
        print("2. Sottrazione")
        print("3. Moltiplicazione")
        print("4. Divisione")
        print("5. Resto")
        print("0. Esci\n")