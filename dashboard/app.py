
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from sqlalchemy import create_engine, text
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Configuración de la página
st.set_page_config(
    page_title="Crypto Monitor Dashboard",
    page_icon="₿",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

body, .stApp {
    background-color: #0e1117;
}

/* Título principal */
.main-title {
    font-size: 3rem;
    font-weight: 800;
    text-align: center;
    background: linear-gradient(90deg, #00d4ff, #007bff);
    -webkit-background-clip: text;
    color: transparent;
    margin-bottom: 1.2rem;
}

/* Tarjetas métricas */
.metric-card {
    background: rgba(255,255,255,0.05);
    padding: 1.2rem;
    border-radius: 1rem;
    backdrop-filter: blur(8px);
    border: 1px solid rgba(255,255,255,0.08);
}

.positive { color: #4cd964; font-weight: 600; }
.negative { color: #ff3b30; font-weight: 600; }

/* Sidebar Glass */
section[data-testid="stSidebar"] {
    background: rgba(20, 20, 20, 0.7) !important;
    backdrop-filter: blur(8px);
    border-right: 1px solid rgba(255,255,255,0.06);
}

/* Tablas */
.dataframe {
    background: rgba(255,255,255,0.05);
}

/* Títulos secundarios */
h2, h3, h4 {
    color: #e0e0e0 !important;
}

/* Div separador */
hr {
    border: 0;
    height: 1px;
    background: rgba(255,255,255,0.09);
    margin: 1.5rem 0;
}

/* Pie de página */
.footer {
    color: #999;
    font-size: 0.9rem;
    margin-top: 2rem;
}

</style>
""", unsafe_allow_html=True)




@st.cache_resource
def get_database_engine():
    """Crea engine de SQLAlchemy para PostgreSQL"""
    try:
        db_host = os.getenv('DB_HOST', 'localhost')
        db_port = os.getenv('DB_PORT', '5432')
        db_name = os.getenv('DB_NAME', 'crypto_db')
        db_user = os.getenv('DB_USER', 'postgres')
        db_password = os.getenv('DB_PASSWORD', 'postgres')
        
        connection_string = f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
        engine = create_engine(connection_string)
        return engine
    except Exception as e:
        st.error(f"Error al crear engine de base de datos: {e}")
        return None


@st.cache_data(ttl=300)  # Cache por 5 minutos
def load_latest_prices():
    """Carga los precios más recientes de todas las criptomonedas"""
    engine = get_database_engine()
    if not engine:
        return pd.DataFrame()
    
    query = """
        SELECT * FROM latest_prices
        ORDER BY market_cap_rank
    """
    
    try:
        df = pd.read_sql(query, engine)
        return df
    except Exception as e:
        st.error(f"Error al cargar datos: {e}")
        return pd.DataFrame()


@st.cache_data(ttl=300)
def load_price_history(crypto_ids=None, hours=24):
    """Carga el historial de precios"""
    engine = get_database_engine()
    if not engine:
        return pd.DataFrame()
    
    try:
        if crypto_ids:
            placeholders = ','.join([f"'{cid}'" for cid in crypto_ids])
            query = f"""
                SELECT 
                    ph.*,
                    c.name,
                    c.symbol
                FROM price_history ph
                JOIN cryptocurrencies c ON ph.crypto_id = c.id
                WHERE ph.crypto_id IN ({placeholders})
                AND ph.recorded_at >= NOW() - INTERVAL '{hours} hours'
                ORDER BY ph.recorded_at
            """
        else:
            query = f"""
                SELECT 
                    ph.*,
                    c.name,
                    c.symbol
                FROM price_history ph
                JOIN cryptocurrencies c ON ph.crypto_id = c.id
                WHERE ph.recorded_at >= NOW() - INTERVAL '{hours} hours'
                ORDER BY ph.recorded_at
            """
        
        df = pd.read_sql(query, engine)
        return df
    except Exception as e:
        st.error(f"Error al cargar historial: {e}")
        return pd.DataFrame()


@st.cache_data(ttl=300)
def get_market_statistics():
    """Obtiene estadísticas generales del mercado"""
    engine = get_database_engine()
    if not engine:
        return {}
    
    query = """
        SELECT 
            COUNT(DISTINCT crypto_id) as total_cryptos,
            SUM(market_cap) as total_market_cap,
            SUM(total_volume) as total_volume_24h,
            AVG(price_change_24h) as avg_change_24h
        FROM latest_prices
    """
    
    try:
        with engine.connect() as conn:
            result = conn.execute(text(query)).fetchone()
        
        stats = {
            'total_cryptos': result[0] or 0,
            'total_market_cap': result[1] or 0,
            'total_volume_24h': result[2] or 0,
            'avg_change_24h': result[3] or 0
        }
        return stats
    except Exception as e:
        st.error(f"Error al obtener estadísticas: {e}")
        return {}


# ============================================================
# HEADER Y TÍTULO
# ============================================================

st.markdown('<h1 class="main-title">₿ Dashboard de Monitoreo de Criptomonedas</h1>', unsafe_allow_html=True)
st.markdown("---")


st.sidebar.title("Filstros y Controles")

# Filtro 1: Selector de criptomonedas
latest_data = load_latest_prices()

if not latest_data.empty:
    crypto_options = latest_data.apply(
        lambda x: f"{x['name']} ({x['symbol']})", axis=1
    ).tolist()
    
    selected_cryptos = st.sidebar.multiselect(
        "Selecciona Criptomonedas",
        options=crypto_options,
        default=crypto_options[:5] if len(crypto_options) >= 5 else crypto_options
    )
    
    # Extraer IDs de las criptomonedas seleccionadas
    selected_indices = [crypto_options.index(crypto) for crypto in selected_cryptos]
    selected_ids = latest_data.iloc[selected_indices]['id'].tolist()
    
    # Filtro 2: Rango de tiempo para historial
    time_range = st.sidebar.selectbox(
        "Período de Tiempo",
        options=[
            ("Últimas 24 horas", 24),
            ("Últimos 7 días", 168),
            ("Últimos 30 días", 720),
            ("Todo el historial", 999999)
        ],
        format_func=lambda x: x[0]
    )
    
    # Filtro 3: Rango de capitalización de mercado
    st.sidebar.subheader("Filtrar por Ranking")
    rank_range = st.sidebar.slider(
        "Rango de ranking por capitalización",
        min_value=1,
        max_value=int(latest_data['market_cap_rank'].max()),
        value=(1, min(50, int(latest_data['market_cap_rank'].max())))
    )
    
    # Aplicar filtro de ranking
    filtered_data = latest_data[
        (latest_data['market_cap_rank'] >= rank_range[0]) & 
        (latest_data['market_cap_rank'] <= rank_range[1])
    ]
    
    # Botón de actualización
    if st.sidebar.button("🔄 Actualizar Datos", type="primary"):
        st.cache_data.clear()
        st.rerun()
    
    st.sidebar.markdown("---")
    st.sidebar.info(f"Última actualización: {datetime.now().strftime('%H:%M:%S')}")
    
else:
    st.error("⚠️ No se pudieron cargar los datos. Verifica la conexión a la base de datos.")
    st.stop()


# ============================================================
# MÉTRICAS PRINCIPALES
# ============================================================

st.subheader(" Métricas Generales del Mercado")

market_stats = get_market_statistics()

if market_stats:
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Total Criptomonedas",
            value=f"{market_stats.get('total_cryptos', 0)}"
        )

    with col2:
        market_cap_trillions = market_stats.get('total_market_cap', 0) / 1_000_000_000_000
        st.metric(
            label="Capitalización Total",
            value=f"${market_cap_trillions:.2f}T"
        )

    with col3:
        volume_billions = market_stats.get('total_volume_24h', 0) / 1_000_000_000
        st.metric(
            label="Volumen 24h",
            value=f"${volume_billions:.2f}B"
        )

    with col4:
        avg_change = market_stats.get('avg_change_24h', 0)
        st.metric(
            label="Cambio Promedio 24h",
            value=f"{avg_change:.2f}%",
            delta=f"{avg_change:.2f}%"
        )
else:
    st.warning("No se pudieron cargar las estadísticas del mercado")

st.markdown("---")


# ============================================================
# VISUALIZACIÓN 1: TABLA INTERACTIVA DE PRECIOS
# ============================================================

st.subheader(" Tabla de Precios")

# Preparar datos para la tabla
table_data = filtered_data[[
    'market_cap_rank', 'name', 'symbol', 'price_usd', 
    'market_cap', 'total_volume', 'price_change_24h', 
    'price_change_7d', 'price_change_30d'
]].copy()

table_data.columns = [
    'Rank', 'Nombre', 'Símbolo', 'Precio (USD)', 
    'Cap. Mercado', 'Volumen 24h', 'Cambio 24h (%)', 
    'Cambio 7d (%)', 'Cambio 30d (%)'
]

# Formatear números
table_data['Precio (USD)'] = table_data['Precio (USD)'].apply(lambda x: f"${x:,.2f}")
table_data['Cap. Mercado'] = table_data['Cap. Mercado'].apply(lambda x: f"${x/1e9:.2f}B")
table_data['Volumen 24h'] = table_data['Volumen 24h'].apply(lambda x: f"${x/1e9:.2f}B")

# Mostrar tabla con styling
st.dataframe(
    table_data,
    use_container_width=True,
    height=400,
    hide_index=True
)

st.markdown("---")


# ============================================================
# VISUALIZACIÓN 2: GRÁFICO DE BARRAS - TOP CRIPTOMONEDAS
# ============================================================

st.subheader(" Top Criptomonedas por Capitalización de Mercado")

col1, col2 = st.columns(2)

with col1:
    # Top 10 por capitalización
    top_10 = filtered_data.nsmallest(10, 'market_cap_rank')
    
    fig_market_cap = px.bar(
        top_10,
        x='symbol',
        y='market_cap',
        color='price_change_24h',
        color_continuous_scale=['red', 'yellow', 'green'],
        title='Capitalización de Mercado',
        labels={'market_cap': 'Cap. Mercado (USD)', 'symbol': 'Criptomoneda'},
        hover_data=['name', 'price_usd']
    )
    
    fig_market_cap.update_layout(
        xaxis_tickangle=-45,
        height=400
    )
    
    st.plotly_chart(fig_market_cap, use_container_width=True)

with col2:
    # Top 10 por volumen
    fig_volume = px.bar(
        top_10,
        x='symbol',
        y='total_volume',
        color='price_change_24h',
        color_continuous_scale=['red', 'yellow', 'green'],
        title='Volumen de Trading (24h)',
        labels={'total_volume': 'Volumen (USD)', 'symbol': 'Criptomoneda'},
        hover_data=['name', 'price_usd']
    )
    
    fig_volume.update_layout(
        xaxis_tickangle=-45,
        height=400
    )
    
    st.plotly_chart(fig_volume, use_container_width=True)

st.markdown("---")


# ============================================================
# VISUALIZACIÓN 3: GRÁFICO DE LÍNEAS - HISTORIAL DE PRECIOS
# ============================================================

st.subheader(" Evolución de Precios")

if selected_ids:
    history_data = load_price_history(selected_ids, time_range[1])
    
    if not history_data.empty:
        fig_history = go.Figure()
        
        for crypto_id in selected_ids:
            crypto_data = history_data[history_data['crypto_id'] == crypto_id]
            if not crypto_data.empty:
                fig_history.add_trace(go.Scatter(
                    x=crypto_data['recorded_at'],
                    y=crypto_data['price_usd'],
                    mode='lines+markers',
                    name=f"{crypto_data['name'].iloc[0]} ({crypto_data['symbol'].iloc[0]})",
                    hovertemplate='<b>%{fullData.name}</b><br>' +
                                  'Precio: $%{y:,.2f}<br>' +
                                  'Fecha: %{x}<br>' +
                                  '<extra></extra>'
                ))
        
        fig_history.update_layout(
            title=f'Evolución de Precios - {time_range[0]}',
            xaxis_title='Fecha',
            yaxis_title='Precio (USD)',
            hovermode='x unified',
            height=500,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )
        
        st.plotly_chart(fig_history, use_container_width=True)
    else:
        st.warning("No hay datos históricos disponibles para el período seleccionado.")
else:
    st.info("Selecciona al menos una criptomoneda en el panel lateral para ver su evolución.")

st.markdown("---")


# ============================================================
# VISUALIZACIÓN 4: ANÁLISIS DE CAMBIOS PORCENTUALES
# ============================================================

st.subheader(" Análisis de Rendimiento")

col1, col2 = st.columns(2)

with col1:
    # Scatter plot: Cambio 24h vs Volumen
    fig_scatter = px.scatter(
        filtered_data,
        x='total_volume',
        y='price_change_24h',
        size='market_cap',
        color='price_change_24h',
        color_continuous_scale=['red', 'yellow', 'green'],
        hover_data=['name', 'symbol', 'price_usd'],
        title='Cambio 24h vs Volumen de Trading',
        labels={
            'total_volume': 'Volumen 24h (USD)',
            'price_change_24h': 'Cambio 24h (%)'
        }
    )
    
    fig_scatter.update_layout(height=400)
    st.plotly_chart(fig_scatter, use_container_width=True)

with col2:
    # Comparación de cambios porcentuales
    change_comparison = filtered_data.nsmallest(10, 'market_cap_rank')[[
        'symbol', 'price_change_24h', 'price_change_7d', 'price_change_30d'
    ]].set_index('symbol')
    
    fig_changes = go.Figure()
    
    fig_changes.add_trace(go.Bar(
        name='24h',
        x=change_comparison.index,
        y=change_comparison['price_change_24h'],
        marker_color='lightblue'
    ))
    
    fig_changes.add_trace(go.Bar(
        name='7d',
        x=change_comparison.index,
        y=change_comparison['price_change_7d'],
        marker_color='royalblue'
    ))
    
    fig_changes.add_trace(go.Bar(
        name='30d',
        x=change_comparison.index,
        y=change_comparison['price_change_30d'],
        marker_color='darkblue'
    ))
    
    fig_changes.update_layout(
        title='Comparación de Cambios Porcentuales',
        xaxis_title='Criptomoneda',
        yaxis_title='Cambio (%)',
        barmode='group',
        height=400
    )
    
    st.plotly_chart(fig_changes, use_container_width=True)

st.markdown("---")


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
    <div style='text-align: center; color: #666; padding: 2rem;'>
        <p>Dashboard de Monitoreo de Criptomonedas | Datos de CoinGecko API</p>
        <p>Proyecto de Ingeniería de Datos - ETL Pipeline</p>
    </div>
""", unsafe_allow_html=True)
