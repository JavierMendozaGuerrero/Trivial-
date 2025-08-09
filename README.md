# Trivial - Juego de Preguntas

**Autores:** Javier Mendoza Guerrero  
**Asignatura:** Algoritmos y Estructura de Datos – 1er curso  
**Grado:** Ingeniería Matemática e Inteligencia Artificial  

---

## 📜 Descripción

Este proyecto consiste en un juego de preguntas tipo TRIVIAL, desarrollado para la asignatura de Algoritmos y Estructura de Datos. El juego permite que hasta 4 jugadores compitan respondiendo preguntas de distintas categorías mientras avanzan en un tablero.

---

## 🎯 Funcionalidades principales

- Estructura personalizada para cada jugador que registra:
  - Número de preguntas correctas por categoría.
  - Cantidad de quesitos obtenidos.
  - Posición actual en el tablero.
- Uso de una **Lista Circular Enlazada** para gestionar el orden y turno de los jugadores.
- Al finalizar la partida, muestra estadísticas detalladas de cada jugador:
  - Preguntas respondidas correctamente.
  - Quesitos obtenidos por categoría.
- Tablero con 20 casillas, cada una asignada a una categoría: Arte, Deporte, Ciencia, Matemáticas y Multitema.
- Los jugadores pueden elegir la categoría de la pregunta al caer en una casilla.

---

## 📚 Desarrollo

- **390 líneas de código**  
- **13 funciones**  
- **2 clases principales** (Jugador y ListaEnlazada)  
- **4 ficheros de datos** (preguntas por categoría)  
- **Librerías usadas:**  
  - `random`  
  - `matplotlib`  

---

## 🧩 Estructuras clave

### Lista Circular Enlazada  
Gestiona el turno de los jugadores, representando cada nodo un jugador con su información y estadísticas. Permite avanzar de manera cíclica en el orden de juego.

### Clase Jugador  
Contiene atributos para el nombre, posición en el tablero, preguntas respondidas por categoría, quesitos obtenidos y número de turnos jugados. Incluye métodos para actualizar y mostrar la información del jugador.

---

## 🎮 Dinámica del juego

1. Se solicita el número de jugadores (máximo 4) y el nombre de cada uno.  
2. Los jugadores comienzan en la posición inicial del tablero.  
3. En cada turno, el jugador lanza un dado para avanzar casillas.  
4. Según la casilla, el jugador responde una pregunta de la categoría correspondiente.  
5. Responder correctamente acumula preguntas correctas y eventualmente quesitos.  
6. La lista enlazada rota los turnos para que los jugadores jueguen en orden circular.  
7. El juego termina cuando un jugador obtiene un quesito en cada categoría.  

---

## 📊 Estadísticas finales

Al concluir la partida se muestran para cada jugador:

- Preguntas respondidas por categoría.  
- Quesitos obtenidos.  
- Posición final en el tablero.  

---

## 🚀 Ejecución

Para jugar, clona este repositorio y ejecuta el archivo principal:

```bash
git clone https://github.com/tu_usuario/trivial.git
cd trivial
python main.py
