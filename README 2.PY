# 🎱 Máquina de Galton — Proyecto Final

*Autor:* Jose Murillo
*Fecha de entrega:* 22 de diciembre de 2026

---

## 📖 ¿Qué es la Máquina de Galton?

La Máquina de Galton es un dispositivo físico inventado por el científico y matemático Francis Galton. Consiste en un tablero vertical con clavos dispuestos en forma triangular. Al lanzar canicas desde la parte superior, estas chocan con los clavos y tienen la misma probabilidad de caer hacia la izquierda o hacia la derecha en cada nivel. Al final, las canicas se acumulan en contenedores inferiores formando una *distribución en forma de campana*, también conocida como distribución normal.

---

## 💻 ¿Cómo funciona este programa?

Este código simula digitalmente el comportamiento de la máquina de Galton mediante dos funciones principales:

### 🔹 Función simular_canicas()
- Recibe como datos la cantidad de canicas y la cantidad de niveles de clavos.
- Por cada canica, recorre todos los niveles tomando una decisión aleatoria en cada uno: izquierda o derecha.
- Al terminar, devuelve una lista con la posición final donde cayó cada canica.

### 🔹 Función graficar_resultados()
- Recibe la lista de posiciones finales generada por la función anterior.
- Utiliza la librería *Matplotlib* para dibujar un histograma que muestra cuántas canicas llegaron a cada posición.
- El gráfico incluye título y etiquetas en cada eje para su correcta identificación.

---

## 🧩 Reflexión: ¿Por qué usar funciones y módulos?

### ✅ Ventajas de usar funciones:
1. *Organización:* El código queda ordenado por tareas claras — una función simula, otra grafica.
2. *Reutilización:* Si quiero cambiar la cantidad de canicas o niveles, solo modifico los valores al final sin tocar la lógica interna.
3. *Legibilidad:* Al leer el programa principal, se entiende qué hace cada parte sin necesidad de ver todos los detalles.
4. *Mantenimiento:* Si hay un error, sé exactamente en qué función buscarlo.

### ✅ Ventajas de usar módulos (random y matplotlib):
- No necesito programar la lógica de números aleatorios ni la de dibujar gráficos desde cero.
- Los módulos ya están probados y funcionan de manera confiable.
- El programa queda más corto, claro y profesional.

---

## 📊 Resultado esperado

Al ejecutar el programa, se abre una ventana con un histograma que muestra la famosa *curva de campana*: la mayoría de las canicas caen cerca del centro, y pocas en los extremos. Esto demuestra cómo eventos aleatorios independientes se combinan para formar patrones predecibles.

---

## ▶️ Cómo ejecutar el programa

```bash
python Jose_Murillo_proyectoM3.py