#  Proyecto de Análisis de Ventas con Pandas

Proyecto académico desarrollado en **Python y Pandas** para cargar, validar, explorar y analizar información de clientes, productos y ventas.

##  Objetivo

Desarrollar un sistema de análisis de datos que permita:

- Leer archivos CSV y Excel utilizando Pandas.
- Validar que la información se haya cargado correctamente.
- Explorar la estructura y calidad de los datos.
- Analizar las ventas, clientes y productos.
- Aplicar diferentes funciones y métodos de Pandas.
- Generar un reporte final en formato Excel.
- Documentar técnicamente el proyecto.

---

## 📁 Estructura del proyecto

```text
proyecto-pandas/
│
├── analisis_ventas.py
├── clientes.csv
├── productos.xlsx
├── ventas.csv
├── reporte_final.xlsx
├── manual_tecnico.pdf
└── README.md
```

### Descripción de archivos

| Archivo | Descripción |
|---|---|
| `analisis_ventas.py` | Código fuente principal del proyecto |
| `clientes.csv` | Información de 30 clientes |
| `productos.xlsx` | Información de 60 productos |
| `ventas.csv` | Registro de 100 ventas |
| `reporte_final.xlsx` | Reporte generado automáticamente |
| `manual_tecnico.pdf` | Documentación técnica del proyecto |
| `README.md` | Información general y guía de instalación |

---

## 📊 Datos utilizados

El proyecto trabaja con:

- **30 clientes**
- **60 productos**
- **100 ventas**

Las ventas están relacionadas con los clientes mediante `id_cliente` y con los productos mediante `id_producto`.

### Clientes

El archivo `clientes.csv` contiene información como:

- ID del cliente
- Nombres
- Apellidos
- Correo electrónico
- Teléfono
- Ciudad

### Productos

El archivo `productos.xlsx` contiene:

- ID del producto
- Nombre del producto
- Categoría
- Precio
- Stock

### Ventas

El archivo `ventas.csv` contiene:

- ID de venta
- Fecha
- ID del cliente
- ID del producto
- Cantidad
- Precio unitario
- Total

---

## 🛠️ Tecnologías utilizadas

- **Python 3**
- **Pandas**
- **OpenPyXL**
- **ReportLab**
- **CSV**
- **Microsoft Excel**

---

##  Instalación

### 1. Verificar Python

Se recomienda tener instalado Python 3.x.

Comprobar la versión:

```bash
python --version
```

En Windows también puede utilizarse:

```bash
py --version
```

### 2. Instalar las dependencias

Ejecutar:

```bash
pip install pandas openpyxl reportlab
```

Si utilizas `pip3`:

```bash
pip3 install pandas openpyxl reportlab
```

---

## ▶ Ejecución

Todos los archivos deben encontrarse en la misma carpeta:

```text
analisis_ventas.py
clientes.csv
productos.xlsx
ventas.csv
```

Después ejecutar:

```bash
python analisis_ventas.py
```

En Windows también puede utilizarse:

```bash
py analisis_ventas.py
```

El programa leerá los tres archivos, realizará las validaciones y análisis y generará:

```text
reporte_final.xlsx
```

---

##  Funcionalidades

### 1. Carga de información

El programa utiliza:

```python
pd.read_csv()
```

para cargar los archivos CSV y:

```python
pd.read_excel()
```

para cargar el archivo Excel.

También se convierten algunos campos al tipo de dato correspondiente utilizando `astype()`.

---

### 2. Exploración de datos

Para cada DataFrame se obtiene:

- Cantidad de registros.
- Número de columnas.
- Nombres de columnas.
- Tipos de datos.
- Primeros cinco registros.
- Últimos cinco registros.
- Cantidad de valores nulos.
- Cantidad de valores únicos.
- Registros duplicados.

---

### 3. Análisis de ventas

Se calculan:

- Total de ventas.
- Promedio por venta.
- Venta máxima.
- Venta mínima.
- Número de transacciones.

---

### 4. Análisis de clientes

Se identifica:

- Cliente con mayor número de compras.
- Cliente que más dinero ha gastado.
- Ciudad con mayor número de clientes.
- Promedio de compra por cliente.

---

### 5. Análisis de productos

Se identifica:

- Producto más vendido.
- Producto menos vendido.
- Producto con mayor ingreso.
- Producto con menor ingreso.

---

##  Métodos de Pandas utilizados

Durante el proyecto se investigaron y utilizaron los siguientes métodos:

### `value_counts()`

Cuenta la frecuencia de los valores.

Ejemplo:

```python
clientes["ciudad"].value_counts()
```

Se utiliza para conocer cuántos clientes existen en cada ciudad.

### `nunique()`

Obtiene la cantidad de valores únicos.

```python
ventas["id_venta"].nunique()
```

Se utiliza para calcular el número de transacciones.

### `drop_duplicates()`

Elimina registros duplicados.

```python
df.drop_duplicates()
```

Se utiliza como parte de la validación y limpieza de datos.

### `rename()`

Permite cambiar nombres de columnas.

```python
ventas.rename(columns={"total": "valor_total"})
```

Se utiliza para hacer más descriptivo el nombre de una columna.

### `astype()`

Permite convertir una columna a un tipo de dato determinado.

```python
ventas["cantidad"].astype(int)
```

Se utiliza para garantizar que determinados campos sean numéricos.

### `query()`

Permite filtrar registros utilizando una expresión.

```python
ventas.query("valor_total >= 1000000")
```

Se utiliza para encontrar ventas de alto valor.

### `merge()`

Permite unir DataFrames mediante columnas relacionadas.

```python
ventas.merge(clientes, on="id_cliente")
```

Se utiliza para relacionar ventas con clientes y productos.

### `concat()`

Permite concatenar DataFrames.

```python
pd.concat([df1, df2], ignore_index=True)
```

Se utiliza para combinar conjuntos de datos con estructuras compatibles.

### `pivot_table()`

Genera una tabla dinámica.

```python
pd.pivot_table(
    ventas_detalle,
    values="total",
    index="ciudad",
    columns="categoria",
    aggfunc="sum"
)
```

Se utiliza para resumir los ingresos por ciudad y categoría.

### `groupby()`

Agrupa información para realizar cálculos.

```python
ventas.groupby("id_producto")["cantidad"].sum()
```

Se utiliza para calcular unidades vendidas e ingresos por producto.

---

##  Reporte final

El archivo `reporte_final.xlsx` contiene cuatro hojas principales:

### `Resumen`

Contiene los indicadores generales del proyecto:

- Total de ventas.
- Promedio.
- Venta máxima.
- Venta mínima.
- Número de transacciones.
- Indicadores de clientes.
- Indicadores de productos.
- Validaciones.

### `Ventas`

Contiene las transacciones y análisis complementarios.

### `Clientes`

Contiene los clientes junto con:

- Número de compras.
- Dinero gastado.
- Promedio de compra.

### `Productos`

Contiene los productos junto con:

- Unidades vendidas.
- Número de transacciones.
- Ingresos generados.

---

##  Resultados obtenidos

Con los datos actuales del proyecto:

| Indicador | Resultado |
|---|---:|
| Total de ventas | $146.124.000 |
| Promedio por venta | $1.461.240 |
| Venta máxima | $15.500.000 |
| Venta mínima | $22.000 |
| Número de transacciones | 100 |
| Cliente con más compras | Juan Pérez |
| Cliente que más gastó | Santiago Rojas |
| Ciudad con más clientes | Bogotá |
| Producto más vendido | Laptop ASUS |
| Producto menos vendido | Laptop Lenovo |

---

##  Organización del código

El código está dividido en funciones para facilitar su mantenimiento:

```text
cargar_datos()
        ↓
validar_carga()
        ↓
explorar_datos()
        ↓
analizar_ventas()
        ↓
analizar_clientes()
        ↓
analizar_productos()
        ↓
generar_tablas_adicionales()
        ↓
generar_reporte()
```

Esta organización permite separar la carga, validación, análisis y generación del reporte.

---

## Requisitos cumplidos

- [x] Utilizar Python.
- [x] Utilizar Pandas.
- [x] Utilizar Series y DataFrames.
- [x] Leer archivos CSV.
- [x] Leer archivos Excel.
- [x] Generar archivo Excel.
- [x] Validar información cargada.
- [x] Utilizar funciones para modularizar el código.
- [x] Utilizar nombres descriptivos.
- [x] Comentar el código cuando es necesario.
- [x] Aplicar buenas prácticas de programación.
- [x] Mínimo 30 clientes.
- [x] Mínimo 20 productos.
- [x] Mínimo 100 ventas.
- [x] Investigar y utilizar más de cinco métodos de Pandas.
- [x] Generar `reporte_final.xlsx`.
- [x] Generar manual técnico en PDF.

---


**Proyecto académico de análisis de datos con Python y Pandas.**

Desarrollado como actividad de formación.
