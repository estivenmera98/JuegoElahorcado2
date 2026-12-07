# Juego del Ahorcado · Parte 2

Proyecto de Lógica de Programación. El jugador tiene seis vidas para descubrir una palabra elegida al azar. En esta versión, cada error añade una parte al dibujo y, al finalizar, el jugador puede iniciar otra partida.

## Cómo ejecutar

Se necesita Python 3. El programa usa la biblioteca estándar.

### En Windows

1. En GitHub, abre **Code** y elige **Download ZIP**.
2. Extrae todo el ZIP y abre la carpeta que contiene `main.py`.
3. Haz doble clic en `Abrir-Ahorcado.cmd`.

### Desde la terminal

Abre una terminal en la carpeta que contiene `main.py` y ejecuta:

```powershell
python main.py
```

Si en Windows usas el lanzador de Python, ejecuta `py -3 main.py`.

## Cómo jugar

Cada turno acepta una letra de la A a la Z o la Ñ, en mayúscula o minúscula. Las entradas inválidas y las letras repetidas conservan las vidas. Una letra ausente y nueva consume una vida. Al acertar, se revelan todas las apariciones de la letra. Al perder, se muestra la palabra secreta.

Pulsa **Enter** después de cada letra. Cuando aparezca **Fin de juego**, escribe `s` para empezar otra partida o `n` para salir.

## Cómo está organizado

| Archivo | Responsabilidad |
| --- | --- |
| [main.py](main.py) | Ejecuta el ciclo de turnos, dibuja el ahorcado y permite jugar otra vez. |
| [juego.py](juego.py) | Conserva el estado de la partida y valida cada jugada. |
| [palabras.py](palabras.py) | Contiene el banco de palabras. |

Los condicionales de `Partida.intentar()` distinguen una entrada inválida, una letra repetida, un acierto y un fallo. El bucle de `jugar_partida()` repite los turnos hasta la victoria o la derrota. El bucle de `main()` permite iniciar otra partida con seis vidas.
