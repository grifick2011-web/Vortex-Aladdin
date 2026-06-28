import streamlit as st
import pandas as pd
from fpdf import FPDF

# 1. Set up ultra-premium page config
st.set_page_config(
    page_title="Vortex Aladdin: Enterprise Risk Suite",
    page_icon="🦅",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Inject Custom Luxury Tech Styling (CSS)
st.markdown("""
    <style>
        /* Main background and global text styling */
        .stApp {
            background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
            color: #f8fafc;
        }
        
        /* Sidebar styling override */
        [data-testid="stSidebar"] {
            background-color: #0b0f19 !important;
            border-right: 1px solid #1e293b;
        }
        
        /* Beautiful custom glowing metric cards */
        div[data-testid="stMetric"] {
            background: rgba(30, 41, 59, 0.7);
            border: 1px solid rgba(255, 255, 255, 0.1);
            padding: 1.5rem;
            border-radius: 16px;
            box-shadow: 0 4px 30px rgba(0, 0, 0, 0.4);
            backdrop-filter: blur(5px);
            transition: transform 0.3s ease;
        }
        div[data-testid="stMetric"]:hover {
            transform: translateY(-4px);
            border-color: #38bdf8;
        }
        
        /* Premium action buttons */
        .stButton>button {
            background: linear-gradient(90deg, #38bdf8 0%, #3b82f6 100%) !important;
            color: white !important;
            border: none !important;
            padding: 0.6rem 2rem !important;
            border-radius: 50px !important;
            font-weight: 600 !important;
            box-shadow: 0 4px 12px rgba(56, 189, 248, 0.3);
            transition: all 0.2s ease !important;
        }
        .stButton>button:hover {
            box-shadow: 0 6px 20px rgba(56, 189, 248, 0.5) !important;
            transform: scale(1.02);
        }
    </style>
""", unsafe_allow_html=True)

# 3. Main Dashboard Layout Header
st.title("🦅 Vortex Aladdin: Enterprise Risk & Liquidity Suite")
st.caption("Institutional-grade CSV data ingestion and macroeconomic stress-testing engine")

# 4. Sidebar Controls Ingestion
st.sidebar.header("Macro Simulation Controls")
contraction = st.sidebar.slider("Simulated Market Contraction (%)", 0, 100, 35)
rebalance = st.sidebar.button("⚡ Execute Automated Capital Rebalancing")

st.markdown("---")

# 5. Data Pipeline - Ingest Corporate Portfolio
st.subheader("📥 Step 1: Ingest Corporate Financial Portfolio")
uploaded_file = st.file_uploader("Upload corporate financial sheet (.csv format)", type=["csv"])

# Define institutional default fallbacks if no file is uploaded
base_cash = 1420000
base_burn = 220000

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        st.success("Custom corporate portfolio data loaded successfully!")
        if 'Cash' in df.columns:
            base_cash = int(df['Cash'].sum())
        if 'Burn' in df.columns:
            base_burn = int(df['Burn'].sum())
    except Exception as e:
        st.error(f"Error parsing data pipeline sheet: {e}")
else:
    st.info("Running on internal system cache. Upload a corporate CSV file above to evaluate a real business.")

# 6. Stress-Testing Algorithmic Math Engine
stressed_burn = int(base_burn * (1 + (contraction / 100)))
runway = round(base_cash / stressed_burn, 1) if stressed_burn > 0 else 99.0
health_status = "STABLE" if runway >= 4.0 else "CRITICAL RISK"

# 7. Layout Metrics Displays
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Aggregated Cash Assets", value=f"${base_cash:,}")
with col2:
    st.metric(
        label="System Monthly Burn (Stressed)", 
        value=f"${stressed_burn:,}", 
        delta=f"+{contraction}% Risk Exposure", 
        delta_color="inverse"
    )
with col3:
    st.metric(
        label="System Liquidity Health Index", 
        value=health_status, 
        delta=f"↑ {runway} Mo. Total Runway" if health_status == "STABLE" else f"↓ {runway} Mo. Total Runway",
        delta_color="normal"
    )

st.markdown("---")

# 8. Document Generation Architecture (PDF Generator)
st.subheader("📋 Step 2: Generate Audit-Ready Brief")

if st.button("Build Board-Ready PDF Report"):
    pdf = FPDF()
    pdf.add_page()
    
    # Structural Layout Header
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "VORTEX ALADDIN: FINANCIAL RISK ASSESSMENTS BRIEF", ln=True, align='C')
    pdf.ln(10)
    
    # Financial Statement Data Lines
    pdf.set_font("Arial", '', 12)
    pdf.cell(0, 10, f"Macroeconomic Stress Profile: Market Contraction at {contraction}%", ln=True)
    pdf.cell(0, 10, f"Aggregated Liquid Cash Reserves: ${base_cash:,}", ln=True)
    pdf.cell(0, 10, f"Calculated Monthly Operational Burn Rate: ${stressed_burn:,}", ln=True)
    pdf.cell(0, 10, f"System Longevity Forecast Capital Runway: {runway} Months", ln=True)
    pdf.cell(0, 10, f"Institutional Health Risk Classification: {health_status}", ln=True)
    
    pdf_output = pdf.output(dest='S').encode('latin-1')
    
    st.download_button(
        label="📥 Download Executable PDF Report",
        data=pdf_output,
        file_name="vortex_aladdin_risk_report.pdf",
        mime="application/pdf"
    )
