def generar_archivo_arboles():
    # Definimos el contenido de los 5 árboles en texto
    contenido = """
=========================================
      TAREA: 5 ARBOLES SINTACTICOS
=========================================

ARBOL 1: Cadena "7"
-------------------
      Lista
     /     \\
  digito  Resto_lista
    |          |
    7          epsilon

=========================================

ARBOL 2: Cadena "5 + 3"
-----------------------
           Lista
         /       \\
     digito    Resto_lista
       |       /    |     \\
       5      +   digito  Resto_lista
                    |          |
                    3          epsilon

=========================================

ARBOL 3: Cadena "9 - 2"
-----------------------
           Lista
         /       \\
     digito    Resto_lista
       |       /    |     \\
       9      -   digito  Resto_lista
                    |          |
                    2          epsilon

=========================================

ARBOL 4: Cadena "4 + 1 - 8"
---------------------------
              Lista
            /       \\
        digito    Resto_lista
          |       /    |     \\
          4      +   digito  Resto_lista
                       |     /    |     \\
                       1    -   digito  Resto_lista
                                  |          |
                                  8          epsilon

=========================================

ARBOL 5: Cadena "6 - 2 + 0"
---------------------------
              Lista
            /       \\
        digito    Resto_lista
          |       /    |     \\
          6      -   digito  Resto_lista
                       |     /    |     \\
                       2    +   digito  Resto_lista
                                  |          |
                                  0          epsilon
"""
    # Creamos y escribimos en el archivo
    nombre_archivo = "arboles_sintacticos.txt"
    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            archivo.write(contenido)
        print(f"Exito: Se ha creado el archivo '{nombre_archivo}' en esta carpeta.")
    except Exception as e:
        print(f"Error al crear el archivo: {e}")

if __name__ == "__main__":
    generar_archivo_arboles()