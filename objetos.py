

from funciones import *
import matplotlib.pyplot as plt
class Jugador():
    def __init__(self, nombre, preguntasdeporte= 0, preguntasarte= 0, preguntasmates= 0, preguntasciencias= 0, q_deporte= 0, q_arte= 0, q_mates= 0, q_ciencias= 0,posicion = 0, preguntas_falladas = 0,turno = 1):
        self.nombre = nombre
        self.deporte = preguntasdeporte
        self.arte = preguntasarte
        self.mates = preguntasmates
        self.ciencias = preguntasciencias
        self.q_deporte = q_deporte
        self.q_arte = q_arte
        self.q_mates = q_mates
        self.q_ciencias = q_ciencias
        self.posicion = posicion
        self.preguntas_falladas = preguntas_falladas
        self.turno = turno

    def __str__(self):
        str=(f"""
        El jugador {self.nombre} lleva:

         
        Preguntas correctas

        -Preguntas de arte: {self.arte}
        -Preguntas de deportes: {self.deporte}
        -Preguntas de mates: {self.mates}
        -Preguntas de ciencias : {self.ciencias}

        Quesitos

        -arte: {self.q_arte}
        -deportes: {self.q_deporte}
        -mates: {self.q_mates}
        -Ciencias : {self.q_ciencias}

        -Posicion : {self.posicion}

        """)        
        return str
    
    def setSiguiente(self, next): 
        self.next=next
    
    def getSiguiente(self):  
        return self.next
        

class ListaEnlazada:
    def __init__(self):
        self.head = None
        self.tail = None

    def AnadirJugador(self,nodo):  
        if (self.head==None) and self.tail== None:
            self.head = nodo
            self.tail = nodo    
            self.tail.setSiguiente(self.head) #para hacerla circular 
        else:   
            self.tail.setSiguiente(nodo)
            self.tail=nodo   
            self.tail.setSiguiente(self.head) #para hacerla circular 
    
    def Turno(self):
        finalizado = False
        actual = self.head
        while finalizado == False: 
        
            print("\n")
            print(f"Es el turno {actual.turno} de {actual.nombre}, que está en la casilla {actual.posicion} del tablero ")
            numero = Dado()
            print(f"Has tirado el dado y ha salido {numero}")
            print("\n")
            actual.posicion += numero
            if actual.posicion > 20:
                actual.posicion -= 20
            posicion = actual.posicion
            tema = Tema(posicion)
            
            pregunta,opciones,solucion = Preguntas(tema)
            
            print(pregunta)
            print(opciones)

            respuesta = input("¿Cúal es tu respuesta (a,b,c,d)? ")
            while respuesta not in ["a", "b", "c", "d"]:
                respuesta = input("Tienes que elegir solo una de estas opciones (a,b,c,d)? ")
            
            if respuesta == solucion:
                print("CORRECTO")
                if tema == "arte":
                    actual.arte += 1
                    if actual.arte == 3:
                        actual.q_arte += 1
                elif tema == "deporte":
                    actual.deporte += 1
                    if actual.deporte == 3:
                        actual.q_deporte += 1
                elif tema == "mates":
                    actual.mates += 1
                    if actual.mates == 3:
                        actual.q_mates += 1

                elif tema == "ciencias":
                    actual.ciencias += 1
                    if actual.ciencias == 3:
                        actual.q_ciencias += 1       
            else:
                print("Pregunta incorrecta")
            
            if actual.q_arte + actual.q_ciencias + actual.q_deporte + actual.q_mates == 4:
                
                print(f"El jugador {actual.nombre} ha ganado, ¡Enhorabuena!")
                finalizado = True
            else:
                print("Siguente turno")
                actual = actual.getSiguiente()
            
                
        
    
   

        
    def Estadísticas(self,num):
        actual = self.head
        for i in range(num):
            actual = actual.getSiguiente()
            print(f"""Estadísticas de  {actual.nombre}:

            
            Preguntas correctas

            -Preguntas de arte: {actual.arte}
            -Preguntas de deportes: {actual.deporte}
            -Preguntas de mates: {actual.mates}
            -Preguntas de ciencias : {actual.ciencias}

            Quesitos

            -arte: {actual.q_arte}
            -deportes: {actual.q_deporte}
            -mates: {actual.q_mates}
            -Ciencias : {actual.q_ciencias}""")


    def Grafica(self,num):
        dic = {}
        actual = self.head
        for i in range(num):
            actual = actual.getSiguiente()
            dic[actual.nombre] = [("mates",actual.mates),("ciencias", actual.ciencias),("deporte", actual.deporte),("arte",actual.arte)]
        
        
        colores = ['r', 'g', 'b', 'y']  
        jugadores = list(dic.keys())  
        temas = [tema for tema, _ in dic[jugadores[0]]]  

        fig, ax = plt.subplots()  
        width = 0.35  
        bar_width = width / len(jugadores)  

        for i, jugador in enumerate(jugadores):
            jugador_data = [valor for _, valor in dic[jugador]]
            x = range(len(temas))
            x = [xi + i * bar_width for xi in x]

            ax.bar(x, jugador_data, width=bar_width, color=colores[i], label=jugador)

        ax.set_xticks([xi + width / 2 for xi in range(len(temas))])
        ax.set_xticklabels(temas)
        ax.legend()

        plt.show()


