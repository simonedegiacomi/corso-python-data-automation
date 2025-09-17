import streamlit as st
import pandas as pd
import re
import plotly.express as px

@st.cache_data
def load_and_parse_logs():
    with open("Full_log.txt", "r", encoding='latin-1') as f:
        lines = f.readlines()
    
    log_pattern = re.compile(
        r"^(?P<host>\S+) "            # host (IP or domain)
        r"\S+ \S+ "                   # ignored fields (usually '- -')
        r"\[(?P<datetime>[^\]]+)\] "  # datetime inside brackets
        r'"(?P<request>[^"]+)" '      # request inside double quotes
        r"(?P<status>\d{3}) "         # status code
        r"(?P<bytes>\d+|-)$"          # size in bytes or '-'
    )
    
    parsed = []
    for line in lines:
        m = log_pattern.match(line)
        if m:
            parsed.append(m.groupdict())
    
    df = pd.DataFrame(parsed)
    
    # Data preprocessing
    df['datetime'] = pd.to_datetime(df['datetime'], format="%d/%b/%Y:%H:%M:%S %z")
    df[["method", "path", "protocol"]] = df["request"].str.extract(r"(\w+)\s+(\S+)\s+(\S+)")
    df["method"] = df["method"].astype('category')
    df["status"] = df["status"].astype('category')
    df["path"] = df["path"].astype('string')
    df["bytes"] = pd.to_numeric(df["bytes"], errors='coerce')
    df["date"] = df["datetime"].dt.date
    
    return df



_df = load_and_parse_logs()
df = _df.copy()

# Trovo gli intervalli di date del dataset dei log
min_date = df['datetime'].min().date()
max_date = df['datetime'].max().date()

st.markdown("""
# Dashboard LOG Web
## Filtri
""")

# Renderizzo due campi di input: uno per il range delle date e uno per il tipo di aggregazione
col1, col2 = st.columns(2)
with col1:
    date_range = st.date_input(
        "Range di date",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

with col2:
    aggregation_options = {
        "Ora": "H",
        "Giorno": "D", 
        "Settimana": "W",
    }
    selected_aggregation = st.selectbox(
        "Aggrega per",
        options=aggregation_options.keys(),
        index=1
    )


# Se il range di date è selezionato, allora filtro di dati
if len(date_range) == 2:
    start_date, end_date = date_range
    df_filtered = df[(df['datetime'].dt.date >= start_date) & (df['datetime'].dt.date <= end_date)]
else:
    df_filtered = None

st.markdown("""
---
## Analisi
""")

if df_filtered is None:
    st.markdown("Seleziona un intervallo di date")
else:
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Numero richieste totali", len(df))
    with col2:
        st.metric("Numero di giorni", (max_date - min_date).days + 1)
    with col3:
        st.metric("Numero richieste filtrate", len(df_filtered))

    col1, col2, col3 = st.columns(3)
    with col1:
        unique_hosts = df_filtered['host'].nunique()
        st.metric("Numero Host", unique_hosts)
    with col2:
        avg_response_size = df_filtered['bytes'].mean()
        st.metric("Dimensione media risposta", f"{avg_response_size:.0f} bytes" if pd.notna(avg_response_size) else "N/A")
    with col3:
        n_errori = len(df_filtered[df_filtered['status'].astype(int) >= 400])
        error_rate = n_errori / len(df_filtered) * 100
        st.metric("Error Rate", f"{error_rate:.1f}%")


    # Aggrego i dati per il periodo selezionato
    freq = aggregation_options[selected_aggregation]
    time_series = df_filtered.set_index('datetime').resample(freq).size()

    fig_time = px.line(
        x=time_series.index,
        y=time_series.values,
        title=f"Numero di richieste",
        labels={'x': 'Data', 'y': 'Numero di richieste'}
    )
    fig_time.update_layout(height=600)
    st.plotly_chart(fig_time, use_container_width=True)

    
    st.markdown("### Richieste per giorno")
    df_counts = df_filtered.groupby(['date', 'method'], observed=False) \
                .agg(n=('request', 'count')) \
                .reset_index() \
                .pivot(index='date', columns='method', values='n')

    st.write(df_counts)
