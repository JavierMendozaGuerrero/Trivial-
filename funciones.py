import random
from constantes import *
def Menu():
   print("""
              ¡BIENVENIDO AL MUNDO DEL TRIVIAL!
CONTESTA TODAS LAS PREGUNTAS Y GANA CUANDO CONSIGAS TODOS LOS QUESOS
   AL CONTESTAR BIEN 3 PREGUNTAS DEL MISMO TEMA GANARÁS UN QUESO
                   ¡QUE GANE EL MEJOR!
  
        
      """)


def Tema(posicion):
    if posicion == 1 or posicion == 6 or posicion == 11 or posicion == 16:
        return "arte"
    elif posicion == 2 or posicion == 7 or posicion == 12 or posicion == 17:
        return "deporte"
    elif posicion == 3 or posicion == 8 or posicion == 13 or posicion == 18:
        return "mates"
    elif posicion == 4 or posicion == 9 or posicion == 14 or posicion == 19:
        return "ciencias"
    elif posicion == 5 or posicion == 10  or posicion == 15  or posicion == 20:
        print("CASILLA MULTITEMA, puedes elegir el tema de la pregunta")
        tema = input("elige arte, deporte, mates o ciencias; ")
        while tema not in ["arte", "deporte", "ciencias", "mates"]:
            tema = input(" Debe introducir exactamente 'arte', 'deporte', 'mates' o 'ciencias' : ")
        return tema
        


def Dado():
    return random.randint(1, 6)

def Preguntas(tema):
    numero = random.randint(0,9)

    if tema == "deporte":
        
        pregunta = preguntas_deporte[numero]
        opciones = opciones_deporte[numero]
        respuesta = respuestas_correctas_deporte[numero]


    elif tema == "arte":
        
        pregunta = preguntas_arte[numero]
        opciones = opciones_arte[numero]
        respuesta = respuestas_correctas_arte[numero]

    elif tema == "mates":
        
        pregunta = preguntas_mates[numero]
        opciones = opciones_mates[numero]
        respuesta = respuestas_correctas_mates[numero]
 
    elif tema == "ciencias":
        
        pregunta = preguntas_ciencias[numero]
        opciones = opciones_ciencias[numero]
        respuesta = respuestas_correctas_ciencias[numero]

    return pregunta, opciones, respuesta 