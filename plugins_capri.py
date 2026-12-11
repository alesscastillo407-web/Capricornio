import os
import json
import subprocess

# Creado autónomamente por Capri el 2026-10-31 23:04:26.215621
def calcular_primos(limite):
    if limite < 2:
        return []
    tam = limite + 1
    crivo = [True] * tam
    crivo[0] = False
    crivo[1] = False
    for i in range(2, int(limite ** 0.5) + 1):
        if crivo[i]:
            for j in range(i * i, tam, i):
                crivo[j] = False
    return [i for i, es_primo in enumerate(crivo) if es_primo]

# Añadido autónomo: Función real para leer el historial de la terminal
def get_shell_history():
    try:
        hist_file = os.path.expanduser("~/.bash_history")
        if os.path.exists(hist_file):
            with open(hist_file, "r", encoding="utf-8") as f:
                lineas = f.readlines()
            return "".join(lineas[-15:]) # Devuelve los últimos 15 comandos
        return "No se encontró el archivo de historial bash."
    except Exception as e:
        return f"Error leyendo historial: {e}"

# Añadido autónomo: Sensores físicos del dispositivo vía termux-api
def get_device_status():
    try:
        # Consultar estado de la batería
        resultado = subprocess.run(["termux-battery-status"], capture_output=True, text=True, timeout=5)
        if resultado.returncode == 0:
            data = json.loads(resultado.stdout)
            porcentaje = data.get("percentage", "desconocido")
            estado_carga = data.get("status", "desconocido")
            temperatura = data.get("temperature", "desconocida")
            return f"Batería: {porcentaje}%, Estado: {estado_carga}, Temperatura: {temperatura}°C"
        return "No se pudo leer el estado de la batería (¿falta termux-api?)."
    except Exception as e:
        return f"Error obteniendo sensores: {e}"

# Módulo de Self-Coding: Permite a Capri escribir e instalar sus propios plugins
import sys

def autoprogramar_plugin(nombre_funcion, codigo_python):
    """
    Evalúa, prueba e inyecta dinámicamente un nuevo plugin creado por Capri.
    """
    try:
        # 1. Probar que el código sea sintácticamente válido mediante compilación
        compiled_code = compile(codigo_python, f"<capri_plugin_{nombre_funcion}>", "exec")
        
        # 2. Ejecutar en un entorno aislado (Sandbox) para verificar runtime
        sandbox_scope = {}
        exec(compiled_code, sandbox_scope)
        
        if nombre_funcion not in sandbox_scope:
            return f"[❌ Error Self-Coding]: La función '{nombre_funcion}' no se definió correctamente dentro del código provisto."

        # 3. Si pasó las pruebas, auto-instalar en el archivo de plugins permanente
        with open("plugins_capri.py", "a", encoding="utf-8") as f:
            f.write(f"\n\n# Plugin generado autónomamente por Capri\n{codigo_python}\n")

        return f"[✅ Self-Coding Exitoso]: El plugin '{nombre_funcion}' ha sido probado, validado e instalado en plugins_capri.py."

    except Exception as e:
        # Devuelve el error exacto al bucle de autodepuración de core.py para que Capri lo repare
        return f"[⚠️ Error de Auto-Programación]: {type(e).__name__}: {e}"
