# **Northwind App**
Proyecto de ejemplo donde se conecta a una base de datos SQL Server y se muestran gráficos dinámicos usando la librería Plotly con base en la información obtenida de la base de datos, en un dashboard web. Además de que se incluyen pruebas unitarias usando la librería Pytest para estas funcionalidades.

## **Ejecución del proyecto**

### **Variables .env**:
- **SERVER** → Nombre del servidor de base de datos
- **DATABASE** → Nombre de la base de datos

### **Instalar dependencias**:
`pip install -r requirements.txt`

### **Ejecutar el dashboard**:
`python -m app.dashboard`

### **Abrir en el navegador**:
`http://127.0.0.1:8050`

## **Diseño del Dashboard**

- **Fila 1** → Título principal.
- **Fila 2** → Gráfico de Ventas por Categoría y Ventas por Empleado (lado a lado).
- **Fila 3** → Gráfico de Clientes por País (ocupa todo el ancho).

## **Ejecución de pruebas unitarias**

### **Ejecutar pruebas unitarias**
`python -m pytest .`

### **Visualizar cobertura**
Carpeta `htmlcov` en la raiz del proyecto, y abrir en el navegador el archivo `index.html`