import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker('es_MX')
random.seed(42)
np.random.seed(42)

# Configuración básica
num_registros = 200
fecha_inicio = datetime(2025, 1, 1)
fecha_fin = datetime(2025, 12, 31)

# 1. Generar datos de Proveedores
proveedores = []
categorias_proveedores = {
    301: "Equipo de cómputo",
    302: "Periféricos",
    303: "Monitores",
    304: "Equipo gaming",
    305: "Discos duros",
    306: "Dispositivos móviles",
    307: "Teléfonos",
    308: "Audio",
    309: "Accesorios",
    310: "Cargadores"
}

for id_prov in categorias_proveedores.keys():
    proveedores.append({
        'ID_Proveedor': id_prov,
        'Nombre_Empresa': fake.company(),
        'Contacto': fake.name(),
        'Email': fake.company_email(),
        'Telefono': fake.phone_number(),
        'Direccion': fake.street_address(),
        'Ciudad': fake.city(),
        'Estado': fake.state(),
        'Codigo_Postal': fake.postcode(),
        'Tipo_Productos': categorias_proveedores[id_prov],
        'Tiempo_Entrega_Dias': random.randint(2, 7)
    })

# Agregar más proveedores hasta alcanzar 30
for i in range(311, 331):
    proveedores.append({
        'ID_Proveedor': i,
        'Nombre_Empresa': fake.company(),
        'Contacto': fake.name(),
        'Email': fake.company_email(),
        'Telefono': fake.phone_number(),
        'Direccion': fake.street_address(),
        'Ciudad': fake.city(),
        'Estado': fake.state(),
        'Codigo_Postal': fake.postcode(),
        'Tipo_Productos': random.choice(list(categorias_proveedores.values())),
        'Tiempo_Entrega_Dias': random.randint(2, 7)
    })

df_proveedores = pd.DataFrame(proveedores)
df_proveedores.to_csv('proveedores.csv', index=False)

# 2. Generar datos de Productos/Inventario
categorias = ['Electrónica', 'Cómputo', 'Oficina', 'Hogar']
subcategorias = {
    'Electrónica': ['TV', 'Audio', 'Smartphones', 'Tablets', 'Wearables'],
    'Cómputo': ['Laptops', 'Periféricos', 'Impresoras', 'Componentes', 'Redes'],
    'Oficina': ['Muebles', 'Suministros', 'Papelería'],
    'Hogar': ['Electrodomésticos', 'Decoración', 'Iluminación']
}

marcas = {
    'Electrónica': ['Sony', 'Samsung', 'LG', 'Xiaomi', 'Huawei'],
    'Cómputo': ['HP', 'Dell', 'Lenovo', 'Asus', 'Acer'],
    'Oficina': ['OfficeMax', 'Fellowes', '3M', 'Swingline'],
    'Hogar': ['Mabe', 'Oster', 'Philips', 'Teka']
}

inventario = []
for i in range(1001, 1001 + num_registros):
    categoria = random.choice(categorias)
    subcategoria = random.choice(subcategorias[categoria])
    marca = random.choice(marcas[categoria])
    
    precio_compra = round(random.uniform(10, 2000), 2)
    precio_venta = round(precio_compra * random.uniform(1.2, 2.0), 2)
    
    inventario.append({
        'ID_Producto': i,
        'Nombre_Producto': f"{marca} {fake.word().capitalize()} {random.randint(1, 20)}",
        'Categoria': categoria,
        'Subcategoria': subcategoria,
        'Marca': marca,
        'Unidad_Medida': 'Unidad',
        'Precio_Compra': precio_compra,
        'Precio_Venta': precio_venta,
        'Stock_Actual': random.randint(0, 500),
        'Stock_Minimo': random.randint(5, 50),
        'Proveedor_ID': random.choice(df_proveedores['ID_Proveedor'].tolist()),
        'Fecha_Ultima_Entrada': fake.date_between(fecha_inicio, fecha_fin),
        'Fecha_Ultima_Salida': fake.date_between(fecha_inicio, fecha_fin)
    })

df_inventario = pd.DataFrame(inventario)
df_inventario.to_csv('inventario.csv', index=False)

# 3. Generar datos de Clientes
tipos_cliente = ['Regular', 'Premium', 'Oro', 'Platino']
clientes = []

for i in range(2001, 2001 + num_registros):
    clientes.append({
        'ID_Cliente': i,
        'Nombre': fake.first_name(),
        'Apellido': fake.last_name(),
        'Email': fake.email(),
        'Telefono': fake.phone_number(),
        'Direccion': fake.street_address(),
        'Ciudad': fake.city(),
        'Estado': fake.state(),
        'Codigo_Postal': fake.postcode(),
        'Tipo_Cliente': random.choice(tipos_cliente),
        'Fecha_Registro': fake.date_between(datetime(2024, 1, 1), fecha_inicio)
    })

df_clientes = pd.DataFrame(clientes)
df_clientes.to_csv('clientes.csv', index=False)

# 4. Generar datos de Compras
metodos_pago = ['Efectivo', 'Transferencia', 'Crédito 30 días', 'Crédito 60 días']
compras = []

for i in range(5001, 5001 + num_registros):
    producto = random.choice(inventario)
    cantidad = random.randint(1, 100)
    precio = producto['Precio_Compra']
    
    compras.append({
        'ID_Compra': i,
        'Fecha_Compra': fake.date_between(fecha_inicio, fecha_fin),
        'Proveedor_ID': producto['Proveedor_ID'],
        'Producto_ID': producto['ID_Producto'],
        'Cantidad': cantidad,
        'Precio_Unitario': precio,
        'Total_Compra': cantidad * precio,
        'Metodo_Pago': random.choice(metodos_pago),
        'Empleado_Responsable': f"EMP{random.randint(100, 120)}",
        'Almacen_ID': random.choice(['ALM01', 'ALM02', 'ALM03'])
    })

df_compras = pd.DataFrame(compras)
df_compras.to_csv('compras.csv', index=False)

# 5. Generar datos de Ventas
metodos_pago_venta = ['Efectivo', 'Tarjeta Crédito', 'Tarjeta Débito', 'Transferencia']
sucursales = ['SUC01', 'SUC02', 'SUC03', 'SUC04']
ventas = []

for i in range(6001, 6001 + num_registros * 2):  # Doble de registros para ventas
    producto = random.choice(inventario)
    cantidad = random.randint(1, 20)
    precio = producto['Precio_Venta']
    descuento = random.choice([0, 0, 0, 0, 5, 10, 15])  # Más probabilidad de 0 descuento
    
    ventas.append({
        'ID_Venta': i,
        'Fecha_Venta': fake.date_between(fecha_inicio, fecha_fin),
        'Cliente_ID': random.choice(df_clientes['ID_Cliente'].tolist()),
        'Producto_ID': producto['ID_Producto'],
        'Cantidad': cantidad,
        'Precio_Unitario': precio,
        'Total_Venta': cantidad * precio * (1 - descuento/100),
        'Descuento': descuento,
        'Metodo_Pago': random.choice(metodos_pago_venta),
        'Vendedor_ID': f"VND{random.randint(100, 110)}",
        'Sucursal': random.choice(sucursales)
    })

df_ventas = pd.DataFrame(ventas)
df_ventas.to_csv('ventas.csv', index=False)

print("Archivos CSV generados exitosamente!")
