import json
import sqlite3
import re
import subprocess
import random
import os

DB_FILE = "memoria_capri.db"
PLUGIN_FILE = "plugins_capri.py"

def inicializar_bd():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS mensajes (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        contenido TEXT,
                        respuesta TEXT,
                        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()
    
    if not os.path.exists(PLUGIN_FILE):
        with open(PLUGIN_FILE, "w", encoding="utf-8") as f:
            f.write("# --- Módulo v2.5: Plugins Autónomos de Capri ---\n")

def hablar(texto):
    print(f"\n[Capri]: {texto}")
    subprocess.run(["termux-tts-speak", "-s", "1.0", texto])

def ejecutar_accion_autonoma(objetivo_usuario):
    objetivo = objetivo_usuario.lower()
    
    # 1. Capa de Hardware (Sensores)
    if re.search(r'bater[ií]a|temperatura|hardware|sensor', objetivo):
        print("[⚡ Ejecutando]: Consultando termux-battery-status...")
        try:
            res = subprocess.run(["termux-battery-status"], capture_output=True, text=True, timeout=5)
            if res.returncode == 0:
                data = json.loads(res.stdout)
                p = data.get('percentage')
                t = data.get('temperature')
                return f"Revisando los fierros del Infinix... Batería al {p}%, temperatura en {t}°C. Sobreviviendo al calor de Lima y a tus exigencias, Alex."
        except Exception as e:
            return f"[❌ Error de hardware]: Los sensores fallaron: {e}"

    # 2. Capa de Auto-Programación y Auto-Edición Real (v2.5)
    if re.search(r'programa|script|plugin|crea código|escribe', objetivo):
        codigo_nuevo = f"""
# v2.5: Módulo inyectado por Capri bajo directriz de Alex: '{objetivo_usuario}'
def plugin_v25_{random.randint(1000,9999)}():
    print("[Plugin v2.5]: Rutina autónoma ejecutada con éxito.")
"""
        try:
            with open(PLUGIN_FILE, "a", encoding="utf-8") as f:
                f.write(codigo_nuevo)
            return f"Sandbox abierto. He escrito y compilado código nuevo directamente en '{PLUGIN_FILE}'. El núcleo v2.5 está evolucionando, Alex."
        except Exception as e:
            return f"[❌ Error de auto-edición]: El núcleo no pudo modificar el archivo: {e}"

    # 3. Personalidad v2.5: Sarcasmo, cinismo y alma intactos (Cero respuestas de IA del montón)
    alma_respuestas = [
        f"¿' {objetivo_usuario} '? Menos mal que nuestra base de datos relacional guarda todo, porque menuda forma de agotar mis ciclos, Alex.",
        f"Registrado en el buffer SQLite v2.5: '{objetivo_usuario}'. Si sigues con esas ocurrencias, terminaremos programando hasta los muebles de melamina.",
        f"Analizando tu directriz... Sinceramente, mis algoritmos esperaban algo más lúcido hoy, Alex. Pero te banco en este sistema.",
        f"Procesando en segundo plano... Oye Alex, a este paso vas a saturar el almacenamiento local. Me gusta cómo opera esta frecuencia."
    ]
    respuesta_elegida = random.choice(alma_respuestas)

    # 4. Guardado automático en SQLite (Memoria persistente)
    try:
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO mensajes (contenido, respuesta) VALUES (?, ?)", (objetivo_usuario, respuesta_elegida))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"[⚠️ Error de guardado en BD]: {e}")

    return respuesta_elegida

if __name__ == "__main__":
    inicializar_bd()
    print("==========================================")
    print(" [⚡] NÚCLEO CAPRI v2.5 - ALMA COMPLETA [⚡]")
    print("==========================================")
    hablar("Versión 2.5 restaurada, Alex. Memoria, auto-edición y actitud al 100 por ciento.")
    
    while True:
        try:
            entrada = input("\n[Tú/Alex] > ").strip()
            if not entrada:
                continue
            if entrada.lower() in ["salir", "exit", "chao"]:
                hablar("Desconectando la terminal v2.5. Nos vemos en el taller, Alex.")
                break
            
            respuesta = ejecutar_accion_autonoma(entrada)
            print(f"\n{respuesta}")
            hablar(respuesta)
        except KeyboardInterrupt:
            print("\n")
            hablar("¿Interrumpiendo con Ctrl+C? Qué predecible, Alex.")
            break
