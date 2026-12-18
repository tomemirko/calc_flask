from calcolatrice import Calcolatrice

calcolatrice = Calcolatrice()



while True:
    
    try:
        calcolatrice.menu()
        scelta = int(input("Inserisci il numero dell'operazione desiderata: "))
        
        if scelta == 0:
            break
        
        elif scelta == 1:
                calcolatrice.menu()
                a = int(input("Inserisci il primo numero: "))
                b = int(input("Inserisci il secondo numero: "))
                calcolatrice.somma(a, b)
        elif scelta == 2:
                calcolatrice.menu()
                a = int(input("Inserisci il primo numero: "))
                b = int(input("Inserisci il secondo numero: "))
                calcolatrice.sottrazione(a, b)
        elif scelta == 3:
                calcolatrice.menu()
                a = int(input("Inserisci il primo numero: "))
                b = int(input("Inserisci il secondo numero: "))
                calcolatrice.moltiplicazione(a, b)
        elif scelta == 4:
                calcolatrice.menu()
                a = int(input("Inserisci il primo numero: "))
                b = int(input("Inserisci il secondo numero: "))
                calcolatrice.divisione(a, b)
        elif scelta == 5:
                calcolatrice.menu()
                a = int(input("Inserisci il primo numero: "))
                b = int(input("Inserisci il secondo numero: "))
                calcolatrice.resto(a, b)
        scelta = int(input("Inserisci il numero dell'operazione desiderata: "))
        
        
    except ValueError:
        print("Errore!! Inserisci un numero valido.")
        
print("Grazie per aver usato la calcolatrice!")
calcolatrice.lista_storico()

