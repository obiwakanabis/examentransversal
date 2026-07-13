
def validar_codigo(codigo, peliculas):

    if not codigo or codigo.strip() == "":
        return False
    if codigo.upper() in [k.upper() for k in peliculas.keys()]:
        return False
    return True

def validar_titulo(titulo):
    if not titulo or titulo.strip() == "":
        return False
    return True

def validar_genero(genero):
    if not genero or genero.strip() == "":
        return False
    return True

def validar_duracion(duracion_str):
    try:
        duracion = int(duracion_str)
        if duracion > 0:
            return True
        return False
    except ValueError:
        return False

def validar_clasificacion(clasificacion):
    if clasificacion in ['a', 'b', 'c']:
        return True
    return False

def validar_idioma(idioma):
    if not idioma or idioma.strip() == "":
        return False
    return True

def validar_es_3d(es_3d_str):
    if es_3d_str.lower() in ['s', 'n']:
        return True
    return False

def validar_precio(precio_str):
    try:
        precio = int(precio_str)
        if precio > 0:
            return True
        return False
    except ValueError:
        return False

def validar_cupos(cupos_str):
    try:
        cupos = int(cupos_str)
        if cupos >= 0:
            return True
        return False
    except ValueError:
        return False


def leer_opcion():
    while True:
        try:
            opc = input("ingrese opción: ")
            opc_int = int(opc)
            if 1 <= opc_int <= 6:
                return opc_int
            else:
                print("debe seleccionar una opción válida")
        except ValueError:
            print("debe seleccionar una opción válida")


def cupos_genero(genero, peliculas, cartelera):
    total_cupos = 0
   
    genero_buscado = genero.lower()
    
    for cod, datos in peliculas.items():
        if datos[1].lower() == genero_buscado:
       
            for cod_cartelera in cartelera.keys():
                if cod_cartelera.upper() == cod.upper():
                    total_cupos += cartelera[cod_cartelera][1]
                    
    print(f"el total de cupos disponibles es: {total_cupos}")


def busqueda_precio(p_min, p_max, peliculas, cartelera):
    resultados = []
    
    for cod, datos_cartelera in cartelera.items():
        precio = datos_cartelera[0]
        cupos = datos_cartelera[1]
        
        if p_min <= precio <= p_max and cupos > 0:
            
            titulo = ""
            for cod_p, datos_p in peliculas.items():
                if cod_p.upper() == cod.upper():
                    titulo = datos_p[0]
                    break
            
            resultados.append(f"{titulo}--{cod}")
            
    if len(resultados) == 0:
        print("no hay películas en ese rango de precios")
    else:
        resultados.sort() 
        print(f"lass películas encontradas son: {resultados}")


def buscar_codigo(codigo, diccionario):

    for k in diccionario.keys():
        if k.upper() == codigo.upper():
            return True
    return False


def actualizar_precio(codigo, nuevo_precio, cartelera):
   
    if buscar_codigo(codigo, cartelera):
        for k in cartelera.keys():
            if k.upper() == codigo.upper():
                cartelera[k][0] = nuevo_precio
                return True
    return False


def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d_str, precio, cupos, peliculas, cartelera):
    
    if buscar_codigo(codigo, peliculas):
        return False
        

    bol_3d = True if es_3d_str.lower() == 's' else False
    
   
    peliculas[codigo] = [titulo, genero, int(duracion), clasificacion, idioma, bol_3d]
    cartelera[codigo] = [int(precio), int(cupos)]
    return True


def eliminar_pelicula(codigo, peliculas, cartelera):
    if buscar_codigo(codigo, peliculas):
       
        clave_original = None
        for i in peliculas.keys():
            if k.upper() == codigo.upper():
                clave_original = i
                break
        
        if clave_original:
            del peliculas[clave_original]
            if clave_original in cartelera:
                del cartelera[clave_original]
            return True
    return False


def main():
    
    peliculas = {
        'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
        'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
        'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
        'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
        'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
        'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False]
    }

    cartelera = {
        'P101': [5990, 40],
        'P102': [7990, 0],
        'P103': [4990, 25],
        'P104': [6990, 12],
        'P105': [8990, 8],
        'P106': [7490, 3]
    }

    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por género")
        print("2. Búsqueda de películas por rango de precio")
        print("3. Actualizar precio de película")
        print("4. Agregar película")
        print("5. Eliminar película")
        print("6. Salir")

        
        opcion = leer_opcion()
        
        if opcion == 1:
            gene = input("ingrese genero a consultar: ")
            cupos_genero(gene, peliculas, cartelera)
            
        elif opcion == 2:
            while True:
                try:
                    p_minimo_str = input("ingrese el precio minimo: ")
                    
                    p_minimo = int(p_minimo_str)
                    
                    p_maximo_str = input("ingrese el precio máximo: ")
                    p_maximo = int(p_maximo_str)
                    
                    if p_minimo >= 0 and p_maximo >= 0 and p_minimo <= p_maximo:
                        busqueda_precio(p_minimo, p_maximo, peliculas, cartelera)
                        break
                    else:
                        
                        print("debe ingresar valores enteros válidos")
                except ValueError:
                    print("debe ingresar valores enteros")
                    
        elif opcion == 3:
            control_opc3 = 's'
            while control_opc3.lower() == 's':
                codigo_act = input("Ingrese código de película: ")
                
                
                while True:
                    nuevo_precio_str = input("ingrese el nuevo precio: ")
                    if validar_precio(nuevo_precio_str):
                        nuevo_precio = int(nuevo_precio_str)
                        break
                    else:
                        print("precio invalido")
                
                if actualizar_precio(codigo_act, nuevo_precio, cartelera):
                    print("precios actualizados")
                else:
                    print("codigo inexitnte")
                    
                control_opc3 = input("desea actualizar otro precio (s/n): ")
                
        elif opcion == 4:
codigo = input("ingrese codigo: ")
titulo = input("ingrese el titulo: ")
genero = input("ingrese el género: ")
duracion = input("ingrese duración: ")
clasificaciom = input("ingrese clasificación: ")
idioma = input("ingrese idioma: ")
d_str = input("Es 3D (s/n): ")
precio = input("Ingrese precio: ")
cupo = input("Ingrese cupos: ")
elif opcion == 5:
 cod_eliminar = input("Ingrese código de película: ")
if eliminar_pelicula(cod_eliminar, peliculas, cartelera):
                print("Película eliminada")
            else:
                print("El código no existe")
                
        elif opcion == 6:
            print("Programa finalizado.")
            break

