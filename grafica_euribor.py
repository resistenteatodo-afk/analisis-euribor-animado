import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
import os

# --- CONFIGURACIÓN ---
NOMBRE_ARCHIVO = "euribor_storytelling.html"
# Usamos un ticker proxy robusto para tipos a corto plazo europeos si el exacto falla
TICKER_PRO = "BIL.MI"


def obtener_datos_humanizados():
    print("⏳ Recuperando historial económico de los últimos 5 años...")
    try:
        # Intentamos descargar datos diarios para máxima suavidad
        df = yf.download(TICKER_PRO, period="5y", interval="1d")
        if df.empty or len(df) < 100:
            raise ValueError("Datos insuficientes")

        df = df[["Close"]].reset_index()
        df.columns = ["Fecha", "Valor"]

        # --- LIMPIEZA Y AJUSTE HUMANO ---
        # 1. Suavizado: Usamos media móvil de 7 días para reducir el "ruido" diario
        df["Valor_Suave"] = df["Valor"].rolling(window=7).mean()
        df = df.dropna()  # Quitamos los primeros días sin media móvil

    except Exception as e:
        print(f"⚠️ Aviso: Usando datos de simulación histórica ({e})")
        # Generamos una curva realista 2019-2024 para el ejemplo
        fechas = pd.date_range(
            start=datetime.now() - pd.DateOffset(years=5), periods=1300, freq="D"
        )

        # Simulamos la curva: Negativo largo -> Subida vertical 2022 -> Meseta alta
        import numpy as np

        t = np.linspace(0, 4, 1300)
        valores = -0.4 + 0.1 * np.sin(t * 2)  # Base negativa
        valores[700:] += (t[700:] - t[700]) * 3.5 + 0.5 * np.random.normal(
            0, 0.02, 600
        )  # Subida
        valores[1000:] = 3.8 + 0.3 * np.cos(t[1000:] * 3)  # Meseta

        df = pd.DataFrame({"Fecha": fechas, "Valor_Suave": valores})

    return df


def crear_grafica_pro_humanizada(df):
    print("🎨 Diseñando experiencia visual humanizada...")

    # 1. Crear el objeto Figura vacío para control total
    fig = go.Figure()

    # 2. AÑADIR DATOS: La línea principal (con degradado)
    fig.add_trace(
        go.Scatter(
            x=df["Fecha"],
            y=df["Valor_Suave"],
            mode="lines",
            name="Euríbor 12M (Media Semanal)",
            line=dict(width=4, color="#00cdac"),  # Color turquesa pro
            fill="tozeroy",  # Relleno hasta el eje Y=0
            fillcolor="rgba(0, 205, 172, 0.1)",  # Verde muy transparente
        )
    )

    # 3. HUMANIZACIÓN: Anotaciones e Hitos Clave (La "Historia")
    # Encontramos fechas clave dinámicamente
    max_valor = df.loc[df["Valor_Suave"].idxmax()]
    min_valor = df.loc[df["Valor_Suave"].idxmin()]

    # Hito: Inicio Subida de Tipos (aprox Abril 2022)
    fecha_subida = pd.Timestamp("2022-04-01")
    if df["Fecha"].min() < fecha_subida < df["Fecha"].max():
        valor_subida = df.iloc[(df["Fecha"] - fecha_subida).abs().argsort()[:1]][
            "Valor_Suave"
        ].values[0]

        fig.add_annotation(
            x=fecha_subida,
            y=valor_subida,
            text="🚨 **Inicio Escalada:**<br>Cambio política BCE",
            showarrow=True,
            arrowhead=2,
            arrowcolor="#ff6b6b",
            ax=-60,
            ay=-90,
            font=dict(color="#ff6b6b", size=12),
            bgcolor="rgba(255, 255, 255, 0.9)",
            bordercolor="#ff6b6b",
        )

    # Hito: Máximo Histórico del periodo
    fig.add_annotation(
        x=max_valor["Fecha"],
        y=max_valor["Valor_Suave"],
        text=f"📈 **Pico Máximo:**<br>{max_valor['Valor_Suave']:.2f}%",
        showarrow=True,
        arrowhead=2,
        ax=0,
        ay=-40,
        font=dict(color="#fff", size=12),
        bgcolor="#007bff",
        bordercolor="#007bff",
    )

    # 4. CONFIGURACIÓN VISUAL PRO (Layout)
    fig.update_layout(
        title={
            "text": "<b>Radiografía del Euríbor:</b> De la Era Negativa al Shock Hipotecario",
            "y": 0.95,
            "x": 0.5,
            "xanchor": "center",
            "yanchor": "top",
            "font": dict(size=24, color="#fff"),
        },
        template="plotly_dark",  # Fondo oscuro pro
        hovermode="x unified",  # Hover elegante
        # Ejes humanizados
        xaxis=dict(
            title="Evolución en el Tiempo",
            gridcolor="rgba(255, 255, 255, 0.1)",
            rangeselector=dict(  # Botones de zoom rápido
                buttons=list(
                    [
                        dict(count=1, label="1 año", step="year", stepmode="backward"),
                        dict(count=3, label="3 años", step="year", stepmode="backward"),
                        dict(step="all", label="Ver 5 años"),
                    ]
                ),
                bgcolor="rgba(0,0,0,0.5)",
            ),
        ),
        yaxis=dict(
            title="Interés (%)",
            tickformat=".1f",  # Un decimal (ej: 3.5%)
            ticksuffix="%",
            gridcolor="rgba(255, 255, 255, 0.1)",
            zeroline=True,
            zerolinewidth=2,
            zerolinecolor="#ff6b6b",  # Línea 0% roja
        ),
        # Márgenes y leyenda
        margin=dict(l=60, r=60, t=100, b=60),
        showlegend=False,
    )

    # 5. ANIMACIÓN SUAVE
    # Para una animación "pro" secuencial, recreamos los frames
    frames = [
        go.Frame(
            data=[go.Scatter(x=df["Fecha"][:i], y=df["Valor_Suave"][:i])], name=str(i)
        )
        for i in range(2, len(df), 15)
    ]  # '15' para que vaya rápido pero suave

    fig.frames = frames

    # Añadir botones de reproducción elegantes
    fig.update_layout(
        updatemenus=[
            dict(
                type="buttons",
                showactive=False,
                x=0.05,
                y=1.1,  # Posición arriba a la izquierda
                buttons=[
                    dict(
                        label="▶ Reproducir Historia",
                        method="animate",
                        args=[
                            None,
                            {
                                "frame": {"duration": 10, "redraw": True},
                                "fromcurrent": True,
                            },
                        ],
                    )
                ],
            )
        ]
    )

    # Guardar y mostrar
    fig.write_html(
        NOMBRE_ARCHIVO, include_plotlyjs="cdn"
    )  # 'cdn' hace el archivo más pequeño
    print(f"✅ ¡Experiencia visual guardada en '{NOMBRE_ARCHIVO}'!")
    fig.show()


if __name__ == "__main__":
    df_pro = obtener_datos_humanizados()
    crear_grafica_pro_humanizada(df_pro)
