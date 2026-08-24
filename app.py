import streamlit as st
import random
import time

# ---------------------------------------------------------
# PAGE SETTINGS
# ---------------------------------------------------------

st.set_page_config(
    page_title="Coal Mine Safety Monitor",
    page_icon="⛏️",
    layout="wide"
)

# ---------------------------------------------------------
# SENSOR VALUES
# ---------------------------------------------------------
# These are currently DEMO values.
# Later we will replace these with Arduino sensor readings.

temperature = random.randint(26, 35)
humidity = random.randint(55, 80)
gas_level = random.randint(80, 180)
water_level = random.choice(["LOW", "NORMAL", "HIGH"])
vibration = random.choice(["NORMAL", "NORMAL", "NORMAL", "HIGH"])
fire = random.choice(["NOT DETECTED", "NOT DETECTED", "DETECTED"])

# ---------------------------------------------------------
# EMERGENCY LIMITS
# ---------------------------------------------------------

temperature_danger = temperature >= 40
gas_danger = gas_level >= 300
water_danger = water_level == "HIGH"
vibration_danger = vibration == "HIGH"
fire_danger = fire == "DETECTED"

emergency = (
    temperature_danger
    or gas_danger
    or water_danger
    or vibration_danger
    or fire_danger
)

# ---------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #8B0000 0%,
        #D84315 35%,
        #FF6F00 70%,
        #FFB300 100%
    );
    color: white;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

.header {
    background: rgba(80, 0, 0, 0.55);
    padding: 28px;
    border-radius: 20px;
    margin-bottom: 25px;
    border: 1px solid rgba(255,255,255,0.25);
    box-shadow: 0 8px 25px rgba(0,0,0,0.25);
}

.header h1 {
    color: white;
    font-size: 42px;
    margin-bottom: 5px;
}

.header p {
    color: #FFE0B2;
    font-size: 18px;
}

.card {
    background: rgba(255,255,255,0.94);
    color: #222;
    padding: 22px;
    border-radius: 18px;
    margin-bottom: 18px;
    min-height: 155px;
    box-shadow: 0 7px 20px rgba(0,0,0,0.22);
    border: 2px solid rgba(255,255,255,0.5);
}

.card h3 {
    margin: 0;
    font-size: 20px;
}

.value {
    font-size: 34px;
    font-weight: bold;
    margin-top: 12px;
}

.safe {
    color: #008000;
    font-weight: bold;
    margin-top: 8px;
}

.warning {
    color: #E65100;
    font-weight: bold;
    margin-top: 8px;
}

.danger {
    color: #C62828;
    font-weight: bold;
    margin-top: 8px;
}

.normal-banner {
    background: #087F23;
    padding: 22px;
    border-radius: 18px;
    text-align: center;
    font-size: 24px;
    font-weight: bold;
    margin: 20px 0;
    box-shadow: 0 7px 20px rgba(0,0,0,0.25);
}

.emergency-banner {
    background: #B71C1C;
    padding: 25px;
    border-radius: 18px;
    text-align: center;
    font-size: 27px;
    font-weight: bold;
    margin: 20px 0;
    box-shadow: 0 7px 20px rgba(0,0,0,0.35);
    animation: blink 1s infinite;
}

@keyframes blink {
    50% {
        opacity: 0.65;
    }
}

.section {
    background: rgba(80,0,0,0.45);
    padding: 15px 20px;
    border-radius: 15px;
    margin-top: 25px;
    margin-bottom: 18px;
}

.footer {
    text-align: center;
    padding: 25px;
    color: #FFE0B2;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# HEADER
# ---------------------------------------------------------

st.markdown("""
<div class="header">
    <h1>⛏️ Coal Mine Safety Monitor</h1>
    <p>Real-Time Environmental & Emergency Monitoring System</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# SYSTEM STATUS
# ---------------------------------------------------------

if emergency:
    st.markdown("""
    <div class="emergency-banner">
        🚨 EMERGENCY DETECTED 🚨<br>
        IMMEDIATE ATTENTION REQUIRED
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div class="normal-banner">
        🟢 ALL SYSTEMS NORMAL
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# SECTION TITLE
# ---------------------------------------------------------

st.markdown("""
<div class="section">
    <h2>📊 Live Sensor Monitoring</h2>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# FIRST ROW
# ---------------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    status = "DANGER" if temperature_danger else "NORMAL"
    status_class = "danger" if temperature_danger else "safe"

    st.markdown(f"""
    <div class="card">
        <h3>🌡️ Temperature</h3>
        <div class="value">{temperature} °C</div>
        <div class="{status_class}">● {status}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    status = "WARNING" if humidity >= 80 else "SAFE"
    status_class = "warning" if humidity >= 80 else "safe"

    st.markdown(f"""
    <div class="card">
        <h3>💧 Humidity</h3>
        <div class="value">{humidity} %</div>
        <div class="{status_class}">● {status}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    status = "DANGER" if gas_danger else "SAFE"
    status_class = "danger" if gas_danger else "safe"

    st.markdown(f"""
    <div class="card">
        <h3>☁️ Gas Level</h3>
        <div class="value">{gas_level}</div>
        <div class="{status_class}">● {status}</div>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# SECOND ROW
# ---------------------------------------------------------

col4, col5, col6 = st.columns(3)

with col4:
    status_class = "danger" if water_danger else "safe"

    st.markdown(f"""
    <div class="card">
        <h3>💧 Water Level</h3>
        <div class="value">{water_level}</div>
        <div class="{status_class}">
            ● {"DANGER" if water_danger else "MONITOR"}
        </div>
    </div>
    """, unsafe_allow_html=True)

with col5:
    status_class = "danger" if vibration_danger else "safe"

    st.markdown(f"""
    <div class="card">
        <h3>📳 Vibration</h3>
        <div class="value">{vibration}</div>
        <div class="{status_class}">
            ● {"DANGER" if vibration_danger else "NORMAL"}
        </div>
    </div>
    """, unsafe_allow_html=True)

with col6:
    status_class = "danger" if fire_danger else "safe"

    st.markdown(f"""
    <div class="card">
        <h3>🔥 Fire Detection</h3>
        <div class="value">{fire}</div>
        <div class="{status_class}">
            ● {"DANGER" if fire_danger else "SAFE"}
        </div>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# EMERGENCY ALERTS
# ---------------------------------------------------------

st.markdown("""
<div class="section">
    <h2>🚨 Emergency Alerts</h2>
</div>
""", unsafe_allow_html=True)

alerts = []

if temperature_danger:
    alerts.append("🌡️ HIGH TEMPERATURE DETECTED")

if gas_danger:
    alerts.append("☁️ DANGEROUS GAS LEVEL DETECTED")

if water_danger:
    alerts.append("💧 HIGH WATER LEVEL DETECTED")

if vibration_danger:
    alerts.append("📳 ABNORMAL VIBRATION DETECTED")

if fire_danger:
    alerts.append("🔥 FIRE DETECTED")

if len(alerts) == 0:
    st.success("✅ No emergency detected. Mine environment is currently safe.")
else:
    for alert in alerts:
        st.error(alert)

# ---------------------------------------------------------
# SYSTEM INFORMATION
# ---------------------------------------------------------

st.markdown("""
<div class="section">
    <h2>🔧 System Information</h2>
</div>
""", unsafe_allow_html=True)

info1, info2, info3 = st.columns(3)

with info1:
    st.info("⛏️ **System:** Coal Mine Safety Monitor")

with info2:
    st.info("🔌 **Controller:** Arduino Nano")

with info3:
    st.info("📡 **Connection:** USB Serial")

# ---------------------------------------------------------
# REFRESH BUTTON
# ---------------------------------------------------------

st.markdown("<br>", unsafe_allow_html=True)

if st.button("🔄 Refresh Sensor Data", use_container_width=True):
    st.rerun()

# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.markdown("""
<div class="footer">
    Coal Mine Emergency Precautions System<br>
    ECE Hardware Project • Arduino Nano + Environmental Sensors
</div>
""", unsafe_allow_html=True)