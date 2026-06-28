import streamlit as st
import pandas as pd
import time
from fpdf import FPDF

# =====================================================================
# 1. APPLICATION ARCHITECTURE & UI SETUP
# =====================================================================
st.set_page_config(page_title="Vortex Aladdin Risk Suite", page_icon="🦅", layout="wide")

st.title("🦅 Vortex Aladdin: Enterprise Risk & Liquidity Suite")
st.caption("Institutional-grade CSV data ingestion and macroeconomic stress-testing engine")
st.markdown("---")

# =====================================================================
# 2. DATA INGESTION PIPELINE (CSV UPLOADER)
# =====================================================================
st.subheader("📥 Step 1: Ingest Corporate Financial Portfolio")
uploaded_file = st.file_uploader("Upload corporate financial sheet (.csv format)", type=["csv"])

def load_default_cache():
    return pd.DataFrame({
        "Division": ["Retail Outlets", "Logistics & Fleet", "Cloud Software (SaaS)"],
        "Cash_Reserves": [450000, 120000, 850000],
        "Monthly_Burn_Rate": [85000, 95000, 40000],
        "Risk_Category": ["Consumer Discretionary", "Supply Chain", "Tech Infrastructure"]
    })

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        st.success("✅ Secure Data Ingestion Success: Parsing custom enterprise profiles.")
    except Exception as e:
        st.error(f"❌ File parsing error: {e}")
        df = load_default_cache()
else:
    st.info("ℹ️ Running on internal system cache. Upload a corporate CSV file above to evaluate a real business.")
    df = load_default_cache()

# =====================================================================
# 3. CONTROL PARAMETERS (SIDEBAR)
# =====================================================================
st.sidebar.header("Macro Simulation Controls")
market_drop = st.sidebar.slider("Simulated Market Contraction (%)", 0, 75, 35)
rebalance_trigger = st.sidebar.button("⚡ Execute Automated Capital Rebalancing")

# =====================================================================
# 4. ALGORITHMIC MATHEMATICS ENGINE
# =====================================================================
df['Stressed_Burn_Rate'] = df['Monthly_Burn_Rate'] * (1 + (market_drop / 100))
df['Stressed_Runway_Months'] = df['Cash_Reserves'] / df['Stressed_Burn_Rate']

total_cash = int(df['Cash_Reserves'].sum())
total_stressed_burn = int(df['Stressed_Burn_Rate'].sum())
system_runway = total_cash / total_stressed_burn

# =====================================================================
# 5. EXECUTIVE METRICS DASHBOARD
# =====================================================================
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Aggregated Cash Assets", value=f"${total_cash:,}")
with col2:
    st.metric(label="System Monthly Burn (Stressed)", value=f"${total_stressed_burn:,}", delta=f"+{market_drop}% Risk Exposure", delta_color="inverse")
with col3:
    status_string = "CRITICAL" if system_runway < 4.0 else "STABLE"
    st.metric(label="System Liquidity Health Index", value=status_string, delta=f"{system_runway:.1f} Mo. Total Runway")

st.markdown("---")

# =====================================================================
# 6. VISUAL FORECASTING RADAR (LINE CHART)
# =====================================================================
st.subheader("📊 12-Month Cash Depletion Runway Projection")
months_projections = [f"Month {i}" for i in range(13)]
chart_data = {"Timeline": months_projections}

for index, row in df.iterrows():
    balances = []
    current_bal = row['Cash_Reserves']
    for m in range(13):
        balances.append(max(0, int(current_bal)))
        current_bal -= row['Stressed_Burn_Rate']
    chart_data[row['Division']] = balances

chart_df = pd.DataFrame(chart_data).set_index("Timeline")
st.line_chart(chart_df)

# =====================================================================
# 7. PORTFOLIO AUDIT GRID (CARDS)
# =====================================================================
st.subheader("🏢 Ingested Portfolio Vulnerability Audit")
cols = st.columns(len(df))

for idx, row in df.iterrows():
    with cols[idx]:
        st.write(f"### {row['Division']}")
        st.caption(f"Category: {row['Risk_Category']}")
        st.write(f"• **Available Liquid Capital:** ${int(row['Cash_Reserves']):,}")
        st.write(f"• **Stressed Attrition Cost:** ${int(row['Stressed_Burn_Rate']):,}/mo")
        
        runway = row['Stressed_Runway_Months']
        if runway < 2.0:
            st.error(f"🚨 Insolvency Risk: {runway:.1f} Months Buffer")
        elif runway < 5.0:
            st.warning(f"⚠️ Low Liquidity: {runway:.1f} Months Buffer")
        else:
            st.success(f"✅ Safe Runway: {runway:.1f} Months Buffer")

# =====================================================================
# 8. AUTOMATED PDF REPORT GENERATION ENGINE
# =====================================================================
st.markdown("---")
st.subheader("📄 Institutional Reporting Terminal")

def build_pdf_report(dataframe, contraction, total_assets, total_burn, total_runway):
    """Compiles financial telemetry data into a structured PDF document byte array."""
    pdf = FPDF()
    pdf.add_page()
    
    # Header Banner
    pdf.set_fill_color(22, 32, 42)
    pdf.rect(0, 0, 210, 40, 'F')
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Arial", 'B', 18)
    pdf.cell(0, 10, "VORTEX ALADDIN: ENTERPRISE RISK AUDIT", 0, 1, 'C')
    pdf.set_font("Arial", 'I', 10)
    pdf.cell(0, 5, "CONFIDENTIAL BOARDROOM BRIEFING REPORT", 0, 1, 'C')
    pdf.ln(20)
    
    # Body Content Setup
    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, f"Executive Risk Parameters (At {contraction}% Market Contraction)", 0, 1, 'L')
    pdf.set_font("Arial", '', 12)
    pdf.cell(0, 8, f"Total System Liquid Cash Assets: ${total_assets:,}", 0, 1, 'L')
    pdf.cell(0, 8, f"Stressed Monthly Attrition Rate: ${total_burn:,} / month", 0, 1, 'L')
    pdf.cell(0, 8, f"Calculated System Liquidity Runway: {total_runway:.2f} Months", 0, 1, 'L')
    pdf.ln(10)
    
    # Detailed Data Breakdown Table Header
    pdf.set_font("Arial", 'B', 12)
    pdf.set_fill_color(200, 200, 200)
    pdf.cell(50, 10, "Division", 1, 0, 'C', True)
    pdf.cell(50, 10, "Cash Assets", 1, 0, 'C', True)
    pdf.cell(50, 10, "Stressed Burn", 1, 0, 'C', True)
    pdf.cell(40, 10, "Runway (Mo)", 1, 1, 'C', True)
    
    # Populating Table Rows
    pdf.set_font("Arial", '', 11)
    for _, row in dataframe.iterrows():
        pdf.cell(50, 10, str(row['Division']), 1, 0, 'L')
        pdf.cell(50, 10, f"${int(row['Cash_Reserves']):,}", 1, 0, 'R')
        pdf.cell(50, 10, f"${int(row['Stressed_Burn_Rate']):,}", 1, 0, 'R')
        pdf.cell(40, 10, f"{row['Stressed_Runway_Months']:.1f} Mo", 1, 1, 'C')
        
    pdf.ln(15)
    pdf.set_font("Arial", 'I', 9)
    pdf.cell(0, 10, "Report generated automatically via Vortex Aladdin Security Core Engine.", 0, 0, 'C')
    
    return pdf.output(dest='S').encode('latin-1')

# Generate the PDF file data vectors
pdf_data = build_pdf_report(df, market_drop, total_cash, total_stressed_burn, system_runway)

# Streamlit Download Trigger Button
st.download_button(
    label="📥 Download Executive Risk Brief (PDF)",
    data=pdf_data,
    file_name=f"Vortex_Aladdin_Risk_Report_{market_drop}pct.pdf",
    mime="application/pdf"
)

# =====================================================================
# 9. CORPORATE INTERVENTION ENGINE (ACTION LOGIC)
# =====================================================================
if rebalance_trigger:
    st.markdown("---")
    with st.spinner("Aladdin Optimization Engine analyzing risk weight distributions..."):
        time.sleep(1.2)
    st.balloons()
    
    highest_cash_row = df.loc[df['Cash_Reserves'].idxmax()]
    lowest_runway_row = df.loc[df['Stressed_Runway_Months'].idxmin()]
    
    st.success(f"💻 **AUTOMATED REBALANCING SIGNAL SENT:** Recommend shifting liquidity allocation from **{highest_cash_row['Division']}** to stabilize operations at **{lowest_runway_row['Division']}** nodes.")