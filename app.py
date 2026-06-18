import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(
    page_title="MaintSymph AI",
    page_icon="⚙️",
    layout="wide"
)

# ---------------------------------------------------
# HEADER
# ---------------------------------------------------
st.title("⚙️ MaintSymph AI")
st.subheader(
    "Integrated Maintenance Orchestration Platform for Uptime, Cost Optimization, and Safety"
)

st.markdown("""
MaintSymh AI integrates sensor streams, maintenance logs, and operational data
to orchestrate predictive maintenance activities across machines and production lines.

### Core Capabilities
- Multi-modal data integration
- Asset health monitoring
- Maintenance planning
- Risk assessment
- Intervention orchestration
- Cost optimization
- Uptime maximization
- Safety-first decision support
- Autonomous maintenance recommendations
""")

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------
st.sidebar.header("Simulation Controls")

num_machines = st.sidebar.slider(
    "Number of Machines",
    5,
    50,
    15
)

prediction_horizon = st.sidebar.slider(
    "Prediction Horizon (Days)",
    1,
    30,
    7
)

maintenance_budget = st.sidebar.slider(
    "Maintenance Budget ($)",
    10000,
    100000,
    50000,
    step=5000
)

# ---------------------------------------------------
# SIMULATED DATA
# ---------------------------------------------------
np.random.seed(42)

machines = [f"MCH-{i:03d}" for i in range(1, num_machines + 1)]

sensor_temp = np.random.normal(75, 12, num_machines)
sensor_vibration = np.random.normal(4, 1.2, num_machines)
sensor_pressure = np.random.normal(90, 10, num_machines)

health_score = (
    100
    - (sensor_temp - 70) * 0.5
    - sensor_vibration * 4
    - abs(sensor_pressure - 90) * 0.3
)

health_score = np.clip(health_score, 20, 100)

failure_probability = np.clip(
    (100 - health_score) / 100,
    0,
    1
)

maintenance_cost = np.random.randint(
    500,
    5000,
    num_machines
)

downtime_hours = (
    failure_probability * np.random.randint(5, 50, num_machines)
)

df = pd.DataFrame({
    "Machine": machines,
    "Temperature": sensor_temp.round(2),
    "Vibration": sensor_vibration.round(2),
    "Pressure": sensor_pressure.round(2),
    "Health Score": health_score.round(1),
    "Failure Risk": (failure_probability * 100).round(1),
    "Estimated Cost": maintenance_cost,
    "Potential Downtime": downtime_hours.round(1)
})

# ---------------------------------------------------
# RISK CLASSIFICATION
# ---------------------------------------------------
def classify_risk(score):
    if score >= 80:
        return "Low"
    elif score >= 60:
        return "Medium"
    else:
        return "Critical"

df["Risk Level"] = df["Health Score"].apply(classify_risk)

# ---------------------------------------------------
# KPI SECTION
# ---------------------------------------------------
critical_assets = len(df[df["Risk Level"] == "Critical"])
avg_health = round(df["Health Score"].mean(), 1)
expected_downtime = round(df["Potential Downtime"].sum(), 1)
estimated_cost = int(df["Estimated Cost"].sum())

c1, c2, c3, c4 = st.columns(4)

c1.metric("Average Health", avg_health)
c2.metric("Critical Assets", critical_assets)
c3.metric("Expected Downtime (hrs)", expected_downtime)
c4.metric("Projected Cost ($)", estimated_cost)

# ---------------------------------------------------
# MACHINE HEALTH TABLE
# ---------------------------------------------------
st.header("Machine Health Overview")

st.dataframe(
    df.sort_values(
        "Failure Risk",
        ascending=False
    ),
    use_container_width=True
)

# ---------------------------------------------------
# HEALTH VISUALIZATION
# ---------------------------------------------------
st.header("Asset Health Analytics")

fig1 = px.bar(
    df,
    x="Machine",
    y="Health Score",
    color="Risk Level",
    title="Machine Health Scores"
)

st.plotly_chart(fig1, use_container_width=True)

# ---------------------------------------------------
# FAILURE RISK
# ---------------------------------------------------
fig2 = px.scatter(
    df,
    x="Temperature",
    y="Vibration",
    size="Failure Risk",
    color="Risk Level",
    hover_name="Machine",
    title="Failure Risk Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

# ---------------------------------------------------
# MAINTENANCE PLANNER
# ---------------------------------------------------
st.header("Maintenance Orchestration Planner")

critical_df = df.sort_values(
    "Failure Risk",
    ascending=False
).head(5)

st.write("Recommended Maintenance Priority")

st.dataframe(
    critical_df[
        [
            "Machine",
            "Health Score",
            "Failure Risk",
            "Estimated Cost",
            "Potential Downtime"
        ]
    ],
    use_container_width=True
)

# ---------------------------------------------------
# AUTONOMOUS ACTION ENGINE
# ---------------------------------------------------
st.header("Autonomous Action Recommendations")

actions = []

for _, row in critical_df.iterrows():

    if row["Failure Risk"] > 60:
        action = "Immediate Shutdown Inspection"

    elif row["Failure Risk"] > 40:
        action = "Schedule Maintenance Within 24 Hours"

    else:
        action = "Monitor and Reassess"

    actions.append([
        row["Machine"],
        row["Failure Risk"],
        action
    ])

actions_df = pd.DataFrame(
    actions,
    columns=[
        "Machine",
        "Failure Risk %",
        "Recommended Action"
    ]
)

st.dataframe(
    actions_df,
    use_container_width=True
)

# ---------------------------------------------------
# ORCHESTRATION REPORT
# ---------------------------------------------------
st.header("Maintenance Orchestration Report")

uptime_projection = round(
    99 - (critical_assets * 0.5),
    2
)

cost_saving = round(
    expected_downtime * 120,
    0
)

st.success(f"""
### Executive Summary

• Predicted Fleet Uptime: {uptime_projection}%

• Critical Assets Identified: {critical_assets}

• Estimated Maintenance Spend: ${estimated_cost:,}

• Potential Downtime Avoided: {expected_downtime} hours

• Estimated Savings Through Early Intervention:
${cost_saving:,.0f}

• Safety Status:
All critical assets requiring intervention have been prioritized.

• Recommended Strategy:
Perform coordinated maintenance on highest-risk assets
during the next planned operational window to minimize
production disruption and maximize uptime.
""")

# ---------------------------------------------------
# LINE COORDINATION
# ---------------------------------------------------
st.header("Production Line Coordination")

line_data = pd.DataFrame({
    "Production Line": [
        "Line A",
        "Line B",
        "Line C",
        "Line D"
    ],
    "Machines Assigned": np.random.randint(2, 10, 4),
    "Risk Exposure": np.random.randint(10, 90, 4)
})

fig3 = px.pie(
    line_data,
    values="Risk Exposure",
    names="Production Line",
    title="Line Risk Exposure"
)

st.plotly_chart(fig3, use_container_width=True)

st.caption(
    "MaintSymph AI | Maintenance Orchestration • Predictive Planning • Asset Intelligence"
)