import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pandas as pd
import streamlit as st

from credit_model import (load_data, predict_new_clients, predict_single_client, train_and_evaluate)
st.set_page_config(page_title="Credit-Oracle | AI Python", page_icon="💳", layout="wide")

# --- CSS Power BI + Glasmorphism ---
st.markdown("""
<style>
  .stApp { background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); }

  .header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    position: fixed;
    top: 0; left: 0; right: 0;
    padding: 12px 28px;
    background: rgba(15, 23, 42, 0.8);
    backdrop-filter: blur(12px);
    border-bottom: 3px solid rgba(255,255,255,0.5);
    z-index: 999;
  }
  
  .header-left { display: flex; align-items: center; gap: 12px; }
  
  .header-logo {
    display: flex; 
    align-items: center; 
    justify-content: center;
    width: 38px; 
    height: 38px;
    background: linear-gradient(135deg, #22c55e, #0ea5e9);
    border-radius: 10px;
    font-size: 20px;
  }
  
  .header-title { font-size: 20px; font-weight: 800; color: #fff; line-height: 1; }
  
  .header-sub { font-size: 12px; color: #94a3b8; letter-spacing: 0.5px; text-transform: uppercase; }
  
  .header-badge {
    font-size: 12px; 
    font-weight: 700;
    color: #22c55e;
    background: rgba(34,197,94,0.15);
    border: 3px solid rgba(34,197,94,0.35);
    padding: 6px 12px; border-radius: 999px;
  }

  header[data-testid="stHeader"] { display: none !important; }

  .block-container { padding-top: 95px !important; padding-bottom: 90px !important; }

  .glass {
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(12px);
    border: 3px solid rgba(255, 255, 255, 0.5);
    border-radius: 16px;
    padding: 20px;
  }
  
  .metric-value { font-size: 32px; font-weight: 700; color: #fff; }
  .metric-label { font-size: 13px; color: #cbd5e1; text-transform: uppercase; letter-spacing: 1px; }
  .aprovado { color: #22c55e; font-weight: 700; }
  .analise { color: #eab308; font-weight: 700; }
  .negado { color: #ef4444; font-weight: 700; }

  .footer {
    position: fixed;
    bottom: 0; left: 0; right: 0;
    z-index: 999;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 10px 28px;
    background: rgba(15, 23, 42, 0.85);
    backdrop-filter: blur(12px);
    border-top: 3px solid rgba(255,255,255,0.5);
    font-size: 12px; color: #94a3b8;
  }
  
  .footer-left h4 { 
    font-size: 14px; 
    font-weight: 700; 
    color: #94a3b8; 
    margin-left: 10px; 
    text-decoration: none; 
  }
  
  .footer-right h4 {
    font-size: 14px; 
    font-weight: 700; 
    color: #94a3b8; 
    margin-right: 10px; 
    text-decoration: none; 
  }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="header">
  <div class="header-left">
    <div class="header-logo">💳</div>
    <div>
      <div class="header-title">Credit-Oracle | AI Python</div>
      <div class="header-sub">Classificacao de Score de Credito</div>
    </div>
  </div>
  <div class="header-badge"> ● ONLINE</div>
</div>
""", unsafe_allow_html=True)

st.caption("Classificacao de score de Credito:")

tab1, tab2, tab3 = st.tabs(["🔮 Simular Cliente", "📊 Novos Clientes", "🧠 Treinar Modelo"])

with tab1:
  st.markdown('<div class="glass">', unsafe_allow_html=True)
  st.subheader("Simulacao Individual")
  df, _ = load_data()
  feature_cols = [c for c in df.columns if c not in ["id_cliente", "score_credito"]]
  client = {}
  col_a, col_b = st.columns(2)
  for i, col_name in enumerate(feature_cols):
    target_col = col_a if i % 2 == 0 else col_b
    if pd.api.types.is_numeric_dtype(df[col_name]):
      client[col_name] = target_col.number_input(col_name, value=float(df[col_name].median()))
    else:
      options = sorted(df[col_name].dropna().unique().tolist())
      client[col_name] = target_col.selectbox(col_name, options)

  if st.button("Analisar Credito", type="primary", use_container_width=True):
    result = predict_single_client(client)
    css_class = result["decisao"].lower()
    probs_txt = " | ".join([f"{k}: {v:.1%}" for k, v in result["probabilidades"].items()])
    st.markdown(f"""
      <div class="glass">
        <div class="metric-label">Score Previsto</div>
        <div class="metric-value">{result['score_credito']}</div>
        <div class="metric-label">{probs_txt}</div>
        <div class="{css_class}">Decisao: {result['decisao']}</div>
      </div>
    """, unsafe_allow_html=True)
  st.markdown('</div>', unsafe_allow_html=True)

with tab2:
  st.subheader("Previsao para novos_clientes.csv")
  if st.button("Prever Novos Clientes"):
    result = predict_new_clients()
    st.dataframe(result, use_container_width=True)
    st.download_button(
      "Baixar resultado CSV",
      result.to_csv(index=False),
      "previsao_credito.csv",
      "text/csv",
    )

with tab3:
  st.subheader("Treinamento do modelo")
  if st.button("Treinar e Avaliar"):
    _, metrics = train_and_evaluate()
    st.metric("Acuracia", f"{metrics['accuracy']:.2%}")
    st.json(metrics["report"])

st.markdown("""
<div class="footer">
  <div class="footer-left">
    <h4> © Credit Oracle AI 2026 - Todos os Direitos Reservados</h4>
  </div>
  <div class="footer-right">
    <h4>Python + Streamlit + Scikit-Learn</h4>
  </div>
</div>
""", unsafe_allow_html=True)
