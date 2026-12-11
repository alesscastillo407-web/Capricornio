# Capri

Asistente personal de terminal hecho en Python, pensado para correr en el celular con Termux.

## Qué hace

- Guarda cada conversación en una base de datos SQLite (memoria persistente).
- Habla en voz alta con `termux-tts-speak`.
- Lee la batería y la temperatura del teléfono con `termux-battery-status`.
- Interpreta órdenes con expresiones regulares.
- Puede agregar funciones nuevas a su archivo de plugins (`plugins_capri.py`).

## Requisitos

- Termux y Termux:API (la app y `pkg install termux-api`)
- Python 3 (`pkg install python`)

## Cómo usarlo

```
python capri_agent.py
```

Escribe `salir` para cerrar el programa.

## Archivos

- `capri_agent.py`: programa principal.
- `plugins_capri.py`: funciones extra (números primos, historial de la terminal, sensores y autoprogramación).

## Estado

Proyecto personal de aprendizaje, hecho completamente desde un celular. Sigue en construcción.
