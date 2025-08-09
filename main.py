from objetos import *
from funciones import *
if __name__ == "__main__":
    finalizado = False
    Menu()
    lista = ListaEnlazada()
    jugadores = int(input("¿Cuántos jugadores vais a ser (2-4)? "))
    while jugadores > 4 or jugadores < 2:
        jugadores = int(input("¿Cuántos jugadores vais a ser (2-4)? "))

    for i in range(jugadores):
        print(f"JUGADOR {i+1}:")
        nombre = input("Nombre: ")
        print("\n")
        jugador = Jugador(None,0,0,0,0,False,False,False,False,0,0,1)
        jugador.nombre = nombre
        lista.AnadirJugador(jugador)
       
    
    
    lista.Turno()   
    lista.Estadísticas(jugadores)
    lista.Grafica(jugadores)
    
    
