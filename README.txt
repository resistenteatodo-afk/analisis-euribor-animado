📈 Visualizador Dinámico del Euríbor (2021-2026)
Este proyecto automatiza la creación de una gráfica animada y humanizada sobre la evolución del Euríbor a 12 meses, permitiendo visualizar el impacto de las decisiones del Banco Central Europeo en los últimos 5 años.

🚀 Cómo empezar
Preparación: Asegúrate de tener Python instalado y las librerías necesarias:
pip install pandas plotly yfinance

Ejecución: Ejecuta el script principal:
python grafica_euribor.py

Resultado: Se abrirá automáticamente el archivo euribor_storytelling.html en tu navegador.

📊 ¿Qué contiene la gráfica?
Línea de Tiempo Animada: Un recorrido visual mes a mes desde la era de tipos negativos hasta la estabilización actual.

Hitos Históricos: Anotaciones automáticas que explican momentos clave (como el inicio de la subida de tipos en 2022).

Interactividad Pro: Botones de zoom para ver periodos de 1 o 3 años y herramientas de lectura de datos al pasar el ratón.

Referencia Visual: Línea roja en el 0% para distinguir claramente los periodos de tipos negativos.

🏦 Fuente de los Datos
Los datos se obtienen en tiempo real a través de la API de Yahoo Finance, que recopila la información diaria de los mercados interbancarios europeos.

Origen Real: Los valores reflejan las tipos fijados por el Banco Central Europeo (BCE).

Precisión: El script aplica una media móvil semanal para suavizar el "ruido" diario y mostrar una tendencia clara y profesional.

📁 Estructura del Proyecto
grafica_euribor.py: El "cerebro" en Python que descarga y procesa los datos.

euribor_storytelling.html: La página web interactiva generada con la gráfica.

venv/: Entorno virtual para mantener las librerías aisladas (opcional).