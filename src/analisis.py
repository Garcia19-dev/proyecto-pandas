import pandas as pd
from pathlib import Path

# Carpeta del proyecto
CARPETA = Path(__file__).parent.parent

# Si tus archivos están dentro de data, cambia esta línea por:
# CARPETA = Path(__file__).parent.parent / "data"


def cargar_datos():
    clientes = pd.read_csv(CARPETA / "data/clientes.csv")
    productos = pd.read_excel(CARPETA / "data/productos.xlsx")
    ventas = pd.read_csv(CARPETA / "data/ventas.csv")

    return clientes, productos, ventas


def explorar(nombre, df):
    print("\n==========", nombre, "==========")
    print("Registros:", len(df))
    print("Columnas:", len(df.columns))
    print("Nombres:", list(df.columns))
    print("\nTipos de datos:")
    print(df.dtypes)
    print("\nPrimeros 5:")
    print(df.head())
    print("\nÚltimos 5:")
    print(df.tail())
    print("\nValores nulos:")
    print(df.isnull().sum())


def analizar_ventas(ventas):
    print("\n========== ANALISIS DE VENTAS ==========")
    print("Total de ventas:", ventas["total"].sum())
    print("Promedio:", ventas["total"].mean())
    print("Venta máxima:", ventas["total"].max())
    print("Venta mínima:", ventas["total"].min())
    print("Transacciones:", ventas["id_venta"].nunique())


def analizar_clientes(clientes, ventas):
    compras = ventas.groupby("id_cliente").agg(
        compras=("id_venta", "count"),
        dinero=("total", "sum"),
        promedio=("total", "mean")
    ).reset_index()

    clientes = clientes.merge(compras, on="id_cliente", how="left")
    clientes[["compras", "dinero", "promedio"]] = clientes[
        ["compras", "dinero", "promedio"]
    ].fillna(0)

    mayor_compras = clientes.loc[clientes["compras"].idxmax()]
    mayor_dinero = clientes.loc[clientes["dinero"].idxmax()]
    ciudad = clientes["ciudad"].value_counts().idxmax()

    print("\n========== ANALISIS DE CLIENTES ==========")
    print("Cliente con más compras:",
          mayor_compras["nombres"], mayor_compras["apellidos"])
    print("Número de compras:", mayor_compras["compras"])

    print("Cliente que más gastó:",
          mayor_dinero["nombres"], mayor_dinero["apellidos"])
    print("Dinero gastado:", mayor_dinero["dinero"])

    print("Ciudad con más clientes:", ciudad)
    print("Promedio de compra por cliente:", clientes["promedio"].mean())

    return clientes


def analizar_productos(productos, ventas):
    datos = ventas.groupby("id_producto").agg(
        vendidos=("cantidad", "sum"),
        ingreso=("total", "sum")
    ).reset_index()

    productos = productos.merge(datos, on="id_producto", how="left")
    productos[["vendidos", "ingreso"]] = productos[
        ["vendidos", "ingreso"]
    ].fillna(0)

    mas_vendido = productos.loc[productos["vendidos"].idxmax()]
    menos_vendido = productos.loc[productos["vendidos"].idxmin()]
    mayor_ingreso = productos.loc[productos["ingreso"].idxmax()]
    menor_ingreso = productos.loc[productos["ingreso"].idxmin()]

    print("\n========== ANALISIS DE PRODUCTOS ==========")
    print("Más vendido:", mas_vendido["producto"])
    print("Menos vendido:", menos_vendido["producto"])
    print("Mayor ingreso:", mayor_ingreso["producto"])
    print("Menor ingreso:", menor_ingreso["producto"])

    return productos


def crear_reporte(ventas, clientes, productos):
    resumen = {
        "Total ventas": [ventas["total"].sum()],
        "Promedio venta": [ventas["total"].mean()],
        "Venta máxima": [ventas["total"].max()],
        "Venta mínima": [ventas["total"].min()],
        "Transacciones": [ventas["id_venta"].nunique()]
    }

    resumen = pd.DataFrame(resumen)

    with pd.ExcelWriter(CARPETA / "reports/reporte_final.xlsx") as archivo:
        resumen.to_excel(archivo, sheet_name="Resumen", index=False)
        ventas.to_excel(archivo, sheet_name="Ventas", index=False)
        clientes.to_excel(archivo, sheet_name="Clientes", index=False)
        productos.to_excel(archivo, sheet_name="Productos", index=False)

    print("\nReporte creado: reporte_final.xlsx")


def main():
    clientes, productos, ventas = cargar_datos()

    print("DATOS CARGADOS CORRECTAMENTE")
    print("Clientes:", len(clientes))
    print("Productos:", len(productos))
    print("Ventas:", len(ventas))

    explorar("CLIENTES", clientes)
    explorar("PRODUCTOS", productos)
    explorar("VENTAS", ventas)

    # Validación de registros mínimos
    if len(clientes) < 30:
        print("ERROR: se necesitan mínimo 30 clientes")
        return

    if len(productos) < 20:
        print("ERROR: se necesitan mínimo 20 productos")
        return

    if len(ventas) < 100:
        print("ERROR: se necesitan mínimo 100 ventas")
        return

    # Funciones/métodos de Pandas investigados:
    # value_counts(), nunique(), drop_duplicates(), rename(),
    # astype(), query(), merge(), concat(), pivot_table(), groupby()

    clientes = clientes.drop_duplicates()
    ventas["cantidad"] = ventas["cantidad"].astype(int)

    ventas = ventas.rename(columns={"total": "total"})
    ventas_grandes = ventas.query("total >= 1000000")

    ventas_copia = pd.concat([ventas.head(5), ventas.tail(5)])

    print("\nVentas grandes:", len(ventas_grandes))
    print("Ejemplo concat:", len(ventas_copia))

    analizar_ventas(ventas)
    clientes = analizar_clientes(clientes, ventas)
    productos = analizar_productos(productos, ventas)

    # Ejemplo de pivot_table
    tabla = pd.pivot_table(
        ventas,
        values="total",
        index="id_cliente",
        aggfunc="sum"
    )
    print("\nTabla dinámica de ventas:")
    print(tabla.head())

    crear_reporte(ventas, clientes, productos)


if __name__ == "__main__":
    main()