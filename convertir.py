import json
import yaml

def procesar_configuracion():
    try:
        # 1. Leer el archivo JSON original
        print("Leyendo archivo datos.json...")
        with open('datos.json', 'r', encoding='utf-8') as archivo_json:
            datos = json.load(archivo_json)
        
        # 2. Modificar los datos: Agregar el puerto 4 a la lista
        print("Modificando configuración (agregando puerto 4)...")
        if "puertos" in datos and isinstance(datos["puertos"], list):
            datos["puertos"].append(4)
        else:
            raise KeyError("La estructura del JSON no contiene la lista de 'puertos'.")

        # 3. Guardar los datos modificados en un nuevo archivo JSON (con formato limpio)
        print("Guardando datos_modificado.json...")
        with open('datos_modificado.json', 'w', encoding='utf-8') as archivo_json_mod:
            json.dump(datos, archivo_json_mod, indent=4, ensure_ascii=False)

        # 4. Convertir y guardar en formato YAML usando pyyaml
        print("Convirtiendo y guardando datos.yaml...")
        with open('datos.yaml', 'w', encoding='utf-8') as archivo_yaml:
            yaml.dump(datos, archivo_yaml, default_flow_style=False, allow_unicode=True)
            
        print("\n¡Proceso completado con éxito! Todos los archivos fueron creados.")

    except FileNotFoundError:
        print("Error: No se encontró el archivo 'datos.json'. Asegúrate de que esté en la misma carpeta.")
    except json.JSONDecodeError:
        print("Error: El archivo 'datos.json' no tiene un formato JSON válido.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == '__main__':
    procesar_configuracion()