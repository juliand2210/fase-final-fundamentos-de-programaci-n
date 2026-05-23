from datetime import datetime# llamando la libreria para poder usar la fecha actual y usarla mas adelante para una comparacion

def mostrar_lista(videoteca):
    """
    Funcion que muestra la matriz de peliculas al usuario.
    """
    print(f"\n{'TITULO':<30} | {'AÑO':<6} | {'CALIFICACION':<12} | {'GENERO':<15}")# Linea para mostrar en pantalla los titulos reservando cierta cantidad de caractaeres y alineando a la izquierda
    print("-" * 82)
    for pelicula in videoteca:# Ciclo para recorrer y mostrar la matriz de una forma que coincida con los titulos
        titulo, año, calificacion, genero = pelicula
        print(f"{titulo:<30} | {año:<6} | {calificacion:<12} | {genero:<15}")
    print("-" * 82 + "\n")


def pedir_numero(mensaje, tipo_numero):
    """
    Funcion que solicita un numero al usuario y valida que el formato sea correcto
    para evitar que el programa se cierre y no siga por tipos de datos ingresados erroneamente.
    """
    while True:
        try:
            if tipo_numero == float:# Se valida la nota ingresada que sea un float y que el valor este entre los parametros
                valor = float(input(mensaje))
                if valor >= 1.0 and valor <= 10.0:
                    return valor
                print("Por favor, ingresa una calificacion valida entre 1.0 y 10.0 ")
            elif tipo_numero == int: # Si el dato ingresado no es float, valida que sea un int
                año_actual = datetime.now().year # Aqui se guarda el dato del año actual
                valor = int(input(mensaje)) 
                if valor >= 1900 and valor <= año_actual:  # Se realiza la verificacion que el año de la pelicula este entre unos valores reales
                    return valor
                print("Por favor, ingresa un año valido entre 1900 y el año actual).")
        except ValueError: # LLegado el caso no los valores no sean ni float o int sacara el siguiente mensaje y no sigue hasta que el numero este dentro de los parametros
            print("Valor erroneo, favor introducir un numero correcto.")


def contar_peliculas(videoteca, calificacion_minima, año_limite):
    """
    Cuenta cuantas peliculas cumplen con los dos criterios de busqueda tales como la
    calificacion y año de lanzamiento.
    """
    conteo = 0
    print("\n" + "=" * 13 + " PELICULAS QUE CUMPLEN CON LOS CRITERIOS DE BUSQUEDA " + "=" * 13 + "\n")
    for pelicula in videoteca: # asignacion de la lista de peliculas a una variable interna de la funcion para ser usada por esta y dentro de un for para ser recorrida la matriz
        titulo, año, calificacion, _ = pelicula # asigna a la variable pelicula solo las variables que se usaran y se coloca el _ para indicarle que el cuarto valor no se usara 
        if calificacion >= calificacion_minima and año >= año_limite: # En esta linea compara la calificacion y el año las cuales fueron entregadas anteriormente por las otras funciones
            conteo += 1
            print(f"  * Cumple: {titulo} ({año}) - Calificacion: {calificacion}")         
    return conteo

def main():
    # primero definimos la matriz con las peliculas y todos sus datos
    lista_peliculas = [
        ["TITANIC", 1998, 8.0, "DRAMA / ROMANCE"],
        ["INTERESTELAR", 2014, 8.6, "CIENCIA FICCION"],
        ["HACKERS", 1995, 6.2, "ACCION / AVENTURA"],
        ["GLADIADOR", 2000, 8.5, "HISTORIA / ACCION"],
        ["VOLVER AL FUTURO", 1985, 8.5, "CIENCIA FICCION"],
        ["LOS VENGADORES", 2012, 8.0, "SUPER HEROES"],
        ["TIBURON", 1975, 8.1, "SUSPENSO"]
    ]
    print("=" * 30, "LISTA DE PELICULAS", "=" * 30)# se muestra el titulo de la matriz
    mostrar_lista(lista_peliculas) # aqui se llama la funcion que nos organiza y muestra la matriz de una forma ordenada y facil de entender
    
    print("Ingrese los valores de busqueda:")
    calificacion_minima = pedir_numero("=> Introduzca la calificacion minima (1.0 a 10.0): ", float) # se llama a la funcion que solicita el valor de la calificacion y debe ser un float
    año_limite = pedir_numero("=> Introduzca el año minimo (ejemplo. 2018): ", int) # se llama a la funcion que solicita el valor de la calificacion y debe ser un int
    
    # aqui se llama la funcion de contrar_peliculas donde le enviamos los parametros obtenidos anteriormente y nos devuelve el dato del conteo interno
    total_cumplen = contar_peliculas(
        lista_peliculas, 
        calificacion_minima, 
        año_limite
    )
    
    print("=" * 80)
    print(f"RESULTADO FINAL: {total_cumplen} títulos cumplen con ambos criterios  de busqueda.")# Aqui se muestra el numero del conteo que nos devolvio la funcion de contar
    print("=" * 80)
    
    # llamamos de la siguiente forma al main ya que segun investigacion es una buena practica por si mas adelante se necesita usar
# una funcion de este programa desde otro programa importariamos esa funcion desde este programa
if __name__ == "__main__":# al ejecutar el programa se salata todo el codigo anterior y viene hasta aca y si en esta variable name es igual a main se llama a la funcion y empieza el programa
    main()