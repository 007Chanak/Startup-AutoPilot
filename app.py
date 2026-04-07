import streamlit as st
import pandas as pd
# --- 1. IMPORTS FROM YOUR ENGINE ---
from engine import RunwayModel, UnitEconomicsModel, IntelligenceLayer, PredictiveLayer, AdvisorLayer
from data_store import STARTUP_DATA

# --- PAGE CONFIG ---
st.set_page_config(page_title="Startup Autopilot", layout="wide")
st.title("🚀 Startup Autopilot: Strategic Intelligence Layer")

# --- SIDEBAR: SIMULATION INPUTS ---
st.sidebar.header("🕹️ Scenario Simulator")
new_hire_salary = st.sidebar.number_input("Add a New Hire (Annual $)", 0, 200000, 0)
extra_marketing = st.sidebar.slider("Increase Marketing Spend ($/mo)", 0, 5000, 0)
rev_boost = st.sidebar.slider("Projected Monthly Revenue Boost ($)", 0, 10000, 0)

# --- THE DATA BRIDGE (MILESTONE: REAL-WORLD CONTINUITY) ---
st.sidebar.markdown("---")
uploaded_file = st.sidebar.file_uploader("📂 Step 1: Upload Real Data (CSV)", type="csv")

# Default values if no file is uploaded
leaks = [] 

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    # Calculate real monthly burn from the average of weekly transactions * 4
    real_monthly_burn = df['Amount'].mean() * 4
    # RECALIBRATE the engine baseline with real data
    STARTUP_DATA["monthly_fixed_costs"] = real_monthly_burn
    st.sidebar.success(f"✅ Real Baseline: ${real_monthly_burn:,.2f}/mo")

# --- 2. CALCULATION ENGINE (PART 1 - 25%) ---
simulated_burn = (new_hire_salary / 12) + extra_marketing
simulated_cac = STARTUP_DATA["cac"] + (extra_marketing / 10)
simulated_arpu = STARTUP_DATA["arpu"] + (rev_boost / 500)

# Baseline Logic (for Delta calculation)
baseline_eng = RunwayModel(STARTUP_DATA["cash_balance"], STARTUP_DATA["monthly_fixed_costs"], STARTUP_DATA["current_revenue"])
original_runway = baseline_eng.calculate_runway()

baseline_health = UnitEconomicsModel(STARTUP_DATA["cac"], STARTUP_DATA["arpu"], STARTUP_DATA["gross_margin"], STARTUP_DATA["monthly_churn"])
original_ltv_cac = baseline_health.get_ltv_cac_ratio()

# Simulation Models
runway_engine = RunwayModel(
    STARTUP_DATA["cash_balance"], 
    STARTUP_DATA["monthly_fixed_costs"] + simulated_burn,
    STARTUP_DATA["current_revenue"] + rev_boost
)
health_engine = UnitEconomicsModel(
    simulated_cac, simulated_arpu, 
    STARTUP_DATA["gross_margin"], STARTUP_DATA["monthly_churn"]
)

runway_months = runway_engine.calculate_runway()
ltv_cac = health_engine.get_ltv_cac_ratio()

# --- 3. UI: METRICS & AI ADVISOR (PART 4 - 100%) ---
col1, col2, col3 = st.columns(3)
col1.metric("Total Cash", f"${STARTUP_DATA['cash_balance']:,}")
col2.metric("Runway (Months)", f"{runway_months}", delta=f"{round(runway_months - original_runway, 1)} Mo")
col3.metric("LTV/CAC Ratio", f"{ltv_cac}x", delta=f"{round(ltv_cac - original_ltv_cac, 2)}")

# THE FINAL ADVISOR VERDICT
st.divider()
verdict = AdvisorLayer.get_strategic_verdict(runway_months, ltv_cac, leaks)
if "🔴" in verdict:
    st.error(f"### AI CFO Strategy: {verdict}")
elif "🟡" in verdict or "🟠" in verdict:
    st.warning(f"### AI CFO Strategy: {verdict}")
else:
    st.success(f"### AI CFO Strategy: {verdict}")

# --- 4. VISUALIZATION (PART 1 - 25%) ---
st.subheader("📉 Cash Flow Projection")
months = list(range(13))
cash_over_time = []
temp_cash = STARTUP_DATA["cash_balance"]
monthly_net_burn = (STARTUP_DATA["monthly_fixed_costs"] + simulated_burn) - (STARTUP_DATA["current_revenue"] + rev_boost)

for m in months:
    cash_over_time.append(max(0, temp_cash))
    temp_cash -= monthly_net_burn

chart_data = pd.DataFrame({"Month": months, "Cash Balance": cash_over_time})
st.area_chart(chart_data.set_index("Month"))

# --- 5. AI INTELLIGENCE & PREDICTION (PART 2 & 3 - 50% & 75%) ---
if uploaded_file is not None:
    st.divider()
    st.subheader("🕵️ AI Intelligence Layer: Anomaly Detection")
    
    # ML Audit
    intel = IntelligenceLayer(df['Amount'].tolist())
    leaks = intel.detect_leaky_buckets()
    
    df['Status'] = df['Amount'].apply(lambda x: 'Anomaly' if x in leaks else 'Normal')
    df['Color'] = df['Status'].apply(lambda x: '#FF4B4B' if x == 'Anomaly' else '#0068C9')
    
    st.write("Financial Pulse (Red = Detected Anomaly)")
    st.scatter_chart(df, x='Date', y='Amount', color='Color', size=150)

     # --- 6. AI INTELLIGENCE & PREDICTION (REACTIVE VERSION) ---
    st.divider()
    st.subheader("🔮 AI Predictive Growth Analysis")
    
    history = df['Amount'].tolist()
    predictor = PredictiveLayer(history)
    
    # AI BASELINE (What the trend says)
    ai_predicted_revenue = predictor.forecast_next_month()
    
    # REACTIVE FORECAST (AI Baseline + Your Manual Boost Slider)
    total_forecasted_revenue = ai_predicted_revenue + rev_boost
    
    f_col1, f_col2 = st.columns(2)
    
    with f_col1:
        current_avg = sum(history) / len(history)
        # Compare the TOTAL forecast (AI + You) against the past average
        trend_pct = round(((total_forecasted_revenue / current_avg) - 1) * 100, 1)
        
        st.metric("Total Next Month Forecast", 
                  f"${total_forecasted_revenue:,.2f}", 
                  delta=f"{trend_pct}% Predicted Trend")
        st.caption(f"AI Baseline: ${ai_predicted_revenue:,.2f} + Your Boost: ${rev_boost:,.2f}")
    
    with f_col2:
        # THE SMART RUNWAY (Now reacts to simulated_burn AND total_forecasted_revenue)
        smart_runway_eng = RunwayModel(
            STARTUP_DATA["cash_balance"], 
            STARTUP_DATA["monthly_fixed_costs"] + simulated_burn, 
            total_forecasted_revenue
        )
        st.metric("Smart Projected Runway", f"{smart_runway_eng.calculate_runway()} Months")
        st.info("💡 AI Insight: This runway reacts to both historical trends AND your slider adjustments.")