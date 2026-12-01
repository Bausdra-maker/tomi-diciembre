import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from conexion import obtener_conexion

motor_db = obtener_conexion()

consulta = """
SELECT nombre, SUM(stock) AS stock_total
FROM productos
GROUP BY nombre
ORDER BY stock_total DESC
LIMIT 15
"""
df = pd.read_sql(consulta, con=motor_db)

print(df)

plt.figure(figsize=(12, 6))
ax = sns.barplot(data=df, x="nombre", y="stock_total", hue="nombre", palette="viridis", legend=False)

for contenedor in ax.containers:
    ax.bar_label(contenedor, padding=3)

plt.title("Top 15 Productos con Mayor Stock - Aurum Curve")
plt.xlabel("Producto")
plt.ylabel("Unidades en stock")
plt.xticks(rotation=35, ha="right")
plt.tight_layout()
plt.show()