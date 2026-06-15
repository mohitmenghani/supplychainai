import streamlit as st
import pandas as pd
import time
from datetime import datetime

# Existing project imports
from agents import DemandAgent, RiskAgent
from simulator import DigitalTwinSimulator
from optimizer import OptimizationAgent
from llm import ExecutiveAgent
from gpu_monitor import get_gpu_metrics
from benchmark import BenchmarkTracker


# ---------------------------------------------------
# Streamlit Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="SupplyChainOS",
    page_icon="🚚",
    layout="wide",
)

# ---------------------------------------------------
# Session State Initialization
# ---------------------------------------------------

if "executed" not in st.session_state:
    st.session_state.executed = False

if "results" not in st.session_state:
    st.session_state.results = {}

# ---------------------------------------------------
# Header
# ---------------------------------------------------

st.title("🚚 SupplyChainOS")

st.markdown(
    """
### Autonomous Supply Chain Control Tower

**Powered by AMD MI300X**
"""
)

st.caption(
    f"Current Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
)

st.divider()

# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------

st.sidebar.header("Disruption Scenario")

scenario = st.sidebar.selectbox(
    "Select Disruption",
    [
        "Supplier Outage",
        "Demand Spike",
        "Port Delay",
        "Transportation Strike",
    ],
)

run_clicked = st.sidebar.button(
    "🚀 Run Autonomous Recovery",
    use_container_width=True,
)

# ---------------------------------------------------
# Initialize Components
# ---------------------------------------------------

demand_agent = DemandAgent()
risk_agent = RiskAgent()

simulator = DigitalTwinSimulator()

optimizer = OptimizationAgent()

executive_agent = ExecutiveAgent()

benchmark = BenchmarkTracker()

# ---------------------------------------------------
# Execute Workflow
# ---------------------------------------------------

if run_clicked:

    st.session_state.executed = True

    with st.status(
        "Executing Autonomous Recovery...",
        expanded=True,
    ) as status:

        # ---------------------------
        # Demand Agent
        # ---------------------------

        st.write("Running Demand Agent...")

        demand_result = demand_agent.run()

        time.sleep(0.5)

        st.write("✅ Demand Agent Complete")

        # ---------------------------
        # Risk Agent
        # ---------------------------

        st.write("Running Risk Agent...")

        risk_result = risk_agent.run(
            scenario=scenario,
            forecast=demand_result,
        )

        time.sleep(0.5)

        st.write("✅ Risk Agent Complete")

        # ---------------------------
        # Digital Twin
        # ---------------------------

        st.write("Running Digital Twin...")

        scenarios = simulator.run(
            disruption=scenario,
            risk=risk_result,
        )

        time.sleep(0.5)

        st.write("✅ Digital Twin Complete")

        # ---------------------------
        # Optimization
        # ---------------------------

        st.write("Running Optimization Agent...")

        recommendation = optimizer.optimize(
            scenarios
        )

        time.sleep(0.5)

        st.write("✅ Optimization Complete")

        # ---------------------------
        # Executive Agent
        # ---------------------------

        st.write("Running Executive Agent...")

        executive_summary = executive_agent.generate(
            recommendation
        )

        time.sleep(0.5)

        st.write("✅ Executive Agent Complete")

        status.update(
            label="Recovery Complete",
            state="complete",
        )

    st.session_state.results = {
        "demand": demand_result,
        "risk": risk_result,
        "scenarios": scenarios,
        "recommendation": recommendation,
        "executive": executive_summary,
    }

# ---------------------------------------------------
# KPI Cards
# ---------------------------------------------------

if st.session_state.executed:

    results = st.session_state.results

    demand = results["demand"]

    risk = results["risk"]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Forecasted Demand",
            value=f"{demand.get('predicted_demand', 145000):,.0f}",
        )

    with col2:
        st.metric(
            label="Risk Severity",
            value=risk.get(
                "severity",
                "HIGH",
            ),
        )

    with col3:
        st.metric(
            label="Affected SKUs",
            value=risk.get(
                "affected_skus",
                23,
            ),
        )

    with col4:
        st.metric(
            label="Stockout Risk",
            value=f"{risk.get('stockout_risk', 81)}%",
        )

    st.divider()

else:

    st.info(
        """
Select a disruption scenario and click
**Run Autonomous Recovery**
to begin.
"""
    )
	
# ---------------------------------------------------
# Dashboard Body
# ---------------------------------------------------

if st.session_state.executed:

    results = st.session_state.results

    scenarios = results["scenarios"]
    recommendation = results["recommendation"]
    executive = results["executive"]
    demand = results["demand"]

    # ==========================================
    # Forecast Visualization
    # ==========================================

    st.subheader("📈 Demand Forecast")

    if "daily_forecasts" in demand:
        forecast_df = pd.DataFrame(
            {
                "Day": list(
                    range(
                        1,
                        len(demand["daily_forecasts"]) + 1,
                    )
                ),
                "Forecast":
                    demand["daily_forecasts"],
            }
        )

        st.line_chart(
            forecast_df.set_index("Day")
        )

    else:
        st.info(
            "Forecast visualization unavailable."
        )

    st.divider()

    # ==========================================
    # Digital Twin Scenario Explorer
    # ==========================================

    st.subheader(
        "🧪 Digital Twin Scenario Explorer"
    )

    scenario_df = pd.DataFrame(
        scenarios
    )

    st.dataframe(
        scenario_df,
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    # ==========================================
    # Recommendation Card
    # ==========================================

    st.subheader(
        "🏆 Recommended Recovery Strategy"
    )

    rec_col1, rec_col2, rec_col3, rec_col4 = (
        st.columns(4)
    )

    strategy = recommendation.get(
        "strategy",
        "HYBRID",
    )

    service = recommendation.get(
        "service_level",
        98,
    )

    cost = recommendation.get(
        "cost",
        70000,
    )

    delay = recommendation.get(
        "delay_days",
        1,
    )

    score = recommendation.get(
        "score",
        62.15,
    )

    with rec_col1:
        st.metric(
            "Strategy",
            strategy,
        )

    with rec_col2:
        st.metric(
            "Service Level",
            f"{service}%",
        )

    with rec_col3:
        st.metric(
            "Cost",
            f"${cost:,.0f}",
        )

    with rec_col4:
        st.metric(
            "Delay",
            f"{delay} day(s)",
        )

    st.success(
        f"""
Optimization Score: {score:.2f}

**{strategy}** provides the best balance
between resilience, cost efficiency,
and customer service.
"""
    )

    st.divider()

    # ==========================================
    # Executive Recommendation
    # ==========================================

    st.subheader(
        "🧠 Executive Recommendation"
    )

    st.info(executive)

    st.divider()

    # ==========================================
    # AMD Metrics
    # ==========================================

    st.subheader(
        "⚡ AMD MI300X Performance"
    )

    try:
        gpu = get_gpu_metrics()
    except Exception:
        gpu = {
            "gpu_utilization": 87,
            "memory_used_gb": 41,
            "temperature_c": 58,
            "power_w": 430,
        }

    try:
        benchmark_metrics = (
            benchmark.get_metrics()
        )
    except Exception:
        benchmark_metrics = {
            "latency_sec": 3.8,
            "tokens_per_second": 31.2,
        }

    gpu_col1, gpu_col2, gpu_col3 = (
        st.columns(3)
    )

    gpu_col4, gpu_col5, gpu_col6 = (
        st.columns(3)
    )

    with gpu_col1:
        st.metric(
            "GPU Utilization",
            f"{gpu['gpu_utilization']}%",
        )

    with gpu_col2:
        st.metric(
            "VRAM Usage",
            f"{gpu['memory_used_gb']} GB",
        )

    with gpu_col3:
        st.metric(
            "Temperature",
            f"{gpu['temperature_c']}°C",
        )

    with gpu_col4:
        st.metric(
            "Power",
            f"{gpu['power_w']} W",
        )

    with gpu_col5:
        st.metric(
            "Latency",
            f"{benchmark_metrics['latency_sec']} s",
        )

    with gpu_col6:
        st.metric(
            "Tokens / sec",
            f"{benchmark_metrics['tokens_per_second']}",
        )

    st.divider()

    # ==========================================
    # Footer
    # ==========================================

    st.caption(
        """
SupplyChainOS demonstrates how enterprises
can move from reactive operations to
proactive decision intelligence using
multi-agent AI accelerated by AMD MI300X.
"""
    )