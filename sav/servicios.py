# servicios.py
from datetime import datetime, date
from supabase import create_client, Client

# ==========================================
# 1. CONEXIÓN A SUPABASE
# ==========================================
URL = "https://wbtriyvylqiikownzwam.supabase.co"
KEY = "sb_publishable_NXyAdkR0t3FjSEQ7QjLKOw_nq9-rEYx"

db: Client = create_client(URL, KEY)


# ==========================================
# 2. VALIDACIONES DE ENTRADA
# ==========================================
def pedir_texto(mensaje, obligatorio=True):
    """Pide un texto; si es obligatorio no permite vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor != "" or not obligatorio:
            return valor if valor != "" else None
        print("❌ Error: Este campo no puede estar vacío.")


def pedir_entero(mensaje, minimo=None, maximo=None):
    """Pide un número entero y opcionalmente valida un rango."""
    while True:
        try:
            numero = int(input(mensaje))
            if minimo is not None and numero < minimo:
                print(f"❌ Error: El valor debe ser mayor o igual a {minimo}.")
                continue
            if maximo is not None and numero > maximo:
                print(f"❌ Error: El valor debe ser menor o igual a {maximo}.")
                continue
            return numero
        except ValueError:
            print("❌ Error: Ingresa un número entero válido.")


def pedir_float(mensaje, minimo=0.0):
    """Pide un número decimal mayor o igual al mínimo."""
    while True:
        try:
            numero = float(input(mensaje))
            if numero < minimo:
                print(f"❌ Error: El valor no puede ser menor a {minimo}.")
                continue
            return numero
        except ValueError:
            print("❌ Error: Ingresa un número decimal válido (Ej. 120.00).")


def pedir_fecha(mensaje) -> date:
    """Pide una fecha en formato YYYY-MM-DD y devuelve un objeto date."""
    while True:
        texto = input(mensaje).strip()
        try:
            return datetime.strptime(texto, "%Y-%m-%d").date()
        except ValueError:
            print("❌ Error: Usa el formato AAAA-MM-DD (Ej. 2026-12-01).")


# ==========================================
# 3. SELECTOR DIDÁCTICO DE LISTAS
# ==========================================
def seleccionar_de_lista(titulo, registros, texto_item):
    """
    Muestra una lista numerada de registros de Supabase y devuelve
    el diccionario completo del elemento elegido por el usuario.
    """
    if not registros:
        print(f"⚠️ No hay registros disponibles en: {titulo}")
        return None

    print(f"\n--- {titulo} ---")
    for indice, item in enumerate(registros, start=1):
        print(f"{indice}. {texto_item(item)}")

    eleccion = pedir_entero("Elige un número de la lista: ", minimo=1, maximo=len(registros))
    return registros[eleccion - 1]