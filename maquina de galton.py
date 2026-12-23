"""
Proyecto: Simulación de la Máquina de Galton
Autor: Jose Murillo
Fecha: 22/12/2026
Descripción: Este programa simula el comportamiento de una máquina de Galton,
utilizando números aleatorios para simular el recorrido de canicas a través de 
niveles de clavos y generando un histograma con los resultados obtenidos.
"""

# Importar los módulos necesarios
import random
import matplotlib.pyplot as plt


def simular_canicas(numero_canicas, numero_niveles):
    """
    Simula el recorrido de cada canica a través de los niveles de clavos.
    
    Parámetros:
        numero_canicas: Cantidad de canicas que se lanzarán en la simulación
        numero_niveles: Cantidad de niveles de clavos por los que pasan las canicas
    
    Retorno:
        Una lista con la posición final de cada canica en los contenedores inferiores
    """
    # Lista para almacenar la posición final de cada canica
    resultados = []
    
    # Simular el recorrido de cada canica
    for _ in range(numero_canicas):
        posicion = 0  # Cada canica empieza en el centro
        
        # En cada nivel, la canica puede ir a la izquierda o a la derecha
        for _ in range(numero_niveles):
            # Decisión aleatoria: 50% izquierda, 50% derecha
            direccion = random.choice(["izquierda", "derecha"])
            if direccion == "derecha":
                posicion += 1
        
        # Guardar la posición final de esta canica
        resultados.append(posicion)
    
    return resultados


def graficar_resultados(datos):
    """
    Recibe la lista de posiciones finales y genera un histograma.
    
    Parámetros:
        datos: Lista con la posición final de cada canica
    """
    # Crear la figura del gráfico
    plt.figure(figsize=(10, 6))
    
    # Generar el histograma
    plt.hist(
        datos,
        bins=range(min(datos), max(datos) + 2),
        edgecolor="black",
        color="#4CAF50"
    )
    
    # Elementos de identificación del gráfico
    plt.title("Distribución de canicas", fontsize=16)
    plt.xlabel("Posición final", fontsize=12)
    plt.ylabel("Cantidad de canicas", fontsize=12)
    
    # Líneas de fondo para mejor lectura
    plt.grid(axis="y", alpha=0.3)
    
    # Mostrar el gráfico
    plt.show()


# Ejecutar el programa principal
if __name__ == "_main_":
    print("🎯 Iniciando simulación de la Máquina de Galton...")
    
    # Parámetros de la simulación
    cantidad_canicas = 3000
    niveles = 12
    
    # Ejecutar simulación
    resultados = simular_canicas(cantidad_canicas, niveles)
    
    # Generar el gráfico
    graficar_resultados(resultados)
    
    print("✅ ¡Simulación completada con éxito!")