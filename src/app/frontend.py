import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pandas as pd
import streamlit as st
from credit_model import load_data, predict_new_clients, predict_single_client, train_and_evaluate

st.set_page_config(page_title="Credit Oracle AI", page_icon="🔮", layout="wide")
# CSS
st.markdown("""
<style>
  .stApp { 
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); 
    margin: 0; 
    padding: 0; 
    overflow-x: hidden; 
  }

  header[data-testid="stHeader"] { 
    display: none !important; 
    height: 0 !important; 
    min-height: 0 !important; 
  }

  [data-testid="stDecoration"] { display: none !important; }
  
  [data-testid="stToolbar"] { display: none !important; }
  
  [data-testid="stStatusWidget"] { display: none !important; }
  
  .main { padding: 0 !important; margin: 0 !important; }

  section[data-testid="stMain"] > div { padding-top: 0 !important; }
  
  .block-container > div[data-testid="stVerticalBlock"] { 
    gap: 2.5rem !important; 
    padding-top: 0 !important; 
  }
  
  div[data-testid="stVerticalBlock"] div[data-testid="stVerticalBlock"] { gap: 1rem !important; }
  
  .element-container:has(style) { 
    display: none !important; 
    height: 0 !important; 
    margin: 0 !important; 
    padding: 0 !important; 
  }

  .block-container {
    max-width: 100% !important;
    padding-top: 0px !important;
    padding-bottom: 0px !important;
    padding-left: 3rem !important;
    padding-right: 3rem !important;
    margin: 0 !important;
  }

  .header {
    display: flex; 
    align-items: center; 
    justify-content: space-between;
    width: calc(100% + 6rem); 
    height: 75px; 
    padding: 0 35px;
    margin-top: 0; margin-bottom: 0; margin-left: -3rem; margin-right: -3rem;
    background: rgba(10, 15, 30, 0.95);
    border-bottom: 2px solid rgba(255,255,255,0.5);
    border-radius: 0; 
    box-sizing: border-box;
  }
  
  .header-left { display: flex; align-items: center; gap: 20px; }
  
  .logo-wrap {
    display: flex; 
    align-items: center; 
    justify-content: center;
    width: 50px; 
    height: 50px; 
    border-radius: 16px;
    background: linear-gradient(135deg, #f59e0b, #22c55e);
    font-size: 26px; 
    box-shadow: 0 0 22px rgba(245,158,11,0.5);
    animation: pulse 2.5s infinite;
  }
  
  .header-title {
    font-size: 21px; 
    font-weight: 900;
    background: linear-gradient(90deg, #fff, #fbbf24);
    -webkit-background-clip: text; 
    -webkit-text-fill-color: transparent;
  }
  
  .header-sub { font-size: 11px; color: #94a3b8; letter-spacing: 1.2px; text-transform: capitalize; }
  
  .header-right { display: flex; align-items: center; gap: 10px; }
  
  .pill {
    font-size: 11px; 
    font-weight: 700; 
    letter-spacing: 0.4px;
    padding: 6px 10px; 
    border-radius: 999px;
    border: 2px solid rgba(255,255,255,0.5);
    background: rgba(255,255,255,0.06); 
    color: #cbd5e1; 
    white-space: nowrap;
  }
  
  .pill-gold { color: #fbbf24; border-color: rgba(245,158,11,0.3); background: rgba(245,158,11,0.2); }
  
  .pill-green { color: #4ade80; border-color: rgba(34,197,94,0.3); background: rgba(34,197,94,0.2); }

  .hero {
    padding: 22px 24px; 
    border-radius: 18px;
    background: linear-gradient(90deg, rgba(245,158,11,0.18), rgba(14,165,233,0.12));
    border: 2px solid rgba(245,158,11,0.5); 
    margin-top: 0; 
    margin-bottom: 0;
  }
  
  .hero h2 { margin: 0; font-size: 26px; color: #fff; }
  
  .hero p { margin: 6px 0 0 0; color: #cbd5e1; font-size: 14px; }
  
  .kpi-row { display: flex; gap: 12px; margin-top: 14px; }
  
  .kpi { 
    flex: 1; 
    padding: 12px; 
    border-radius: 12px; 
    background: rgba(0,0,0,0.2); 
    border: 2px solid rgba(255,255,255,0.5); 
    text-align: center; 
  }
  
  .kpi b { display: block; font-size: 18px; }
  
  .kpi span { font-size: 11px; color: #94a3b8; letter-spacing: 1px; }
  
  .kpi-good b { color: #22c55e; }
  
  .kpi-std b { color: #eab308; }
  
  .kpi-poor b { color: #ef4444; }

  .glass {
    background: rgba(255, 255, 255, 0.3);
    backdrop-filter: blur(12px);
    border: 2px solid rgba(255, 255, 255, 0.5);
    border-radius: 16px;
    padding: 20px;
  }

  .metric-value { font-size: 32px; font-weight: 700; color: #fff; }

  .metric-label { font-size: 13px; color: #cbd5e1; text-transform: uppercase; letter-spacing: 1px; }

  .aprovado { color: #22c55e; font-weight: 700; }

  .analise { color: #eab308; font-weight: 700; }

  .negado { color: #ef4444; font-weight: 700; }

  .footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    width: calc(100% + 6rem);
    padding: 14px 28px;
    margin-top: 28px;
    margin-bottom: 0;
    margin-left: -3rem;
    margin-right: -3rem;
    background: rgba(10, 15, 30, 0.9);
    border-top: 2px solid rgba(255,255,255,0.5);
    border-radius: 0;
    box-sizing: border-box;
    font-size: 12px;
    color: #94a3b8;
  }

  .footer-left h4 { font-size: 14px; font-weight: 700; color: #94a3b8; margin: 0; }

  .footer-right h4 { font-size: 14px; font-weight: 700; color: #94a3b8; margin: 0; }
  
  @keyframes pulse {
    0% { box-shadow: 0 0 12px rgba(245,158,11,0.4); }
    50% { box-shadow: 0 0 28px rgba(245,158,11,0.8); }
    100% { box-shadow: 0 0 12px rgba(245,158,11,0.4); }
  }
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
header_html = ""
header_html += '<div class="header">'
header_html += '<div class="header-left">'
header_html += '<div class="logo-wrap">🔮</div>'
header_html += '<div>'
header_html += '<div class="header-title">Credit Oracle AI</div>'
header_html += '<div class="header-sub">Classificacao de Score de Crédito</div>'
header_html += '</div>'
header_html += '</div>'
header_html += '<div class="header-right">'
header_html += '<div class="pill pill-gold">Streamlit</div>'
header_html += '<div class="pill">Random Forest</div>'
header_html += '<div class="pill pill-green">Python 3</div>'
header_html += '</div>'
header_html += '</div>'
st.markdown(header_html, unsafe_allow_html=True)
st.markdown('<div style="height: 30px;"></div>', unsafe_allow_html=True)

# --- HERO ---
hero_html = ""
hero_html += '<div class="hero">'
hero_html += '<h2>O Oraculo do Credito 🔮</h2>'
hero_html += '<p>Previsao de score com IA: Good , Standard ou Poor + decisao de negócio.</p>'
hero_html += '<div class="kpi-row">'
hero_html += '<div class="kpi kpi-good"><b>GOOD</b><span>APROVADO</span></div>'
hero_html += '<div class="kpi kpi-std"><b>STANDARD</b><span>EM ANALISE</span></div>'
hero_html += '<div class="kpi kpi-poor"><b>POOR</b><span>NEGADO</span></div>'
hero_html += '</div>'
hero_html += '</div>'
st.markdown(hero_html, unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["Simular Cliente", "Novos Clientes", "Treinar Modelo"])

with tab1:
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

with tab2:
  st.subheader("Previsao para novos_clientes.csv")
  if st.button("Prever Novos Clientes"):
    result = predict_new_clients()
    st.dataframe(result, use_container_width=True)
    st.download_button(
      "Baixar resultado CSV", result.to_csv(index=False), "previsao_credito.csv", "text/csv"
    )

with tab3:
  st.subheader("Treinamento do modelo")
  if st.button("Treinar e Avaliar"):
    _, metrics = train_and_evaluate()
    st.metric("Acuracia", f"{metrics['accuracy']:.2%}")
    st.json(metrics["report"])

# --- FOOTER ---
footer_html = ""
footer_html += '<div class="footer">'
footer_html += '<div class="footer-left">'
footer_html += '<h4>© Credit Oracle AI 2026 - Todos os Direitos Reservados</h4>'
footer_html += '</div>'
footer_html += '<div class="footer-right">'
footer_html += '<h4>Python • Streamlit • Scikit-Learn</h4>'
footer_html += '</div>'
footer_html += '</div>'
st.markdown(footer_html, unsafe_allow_html=True)
