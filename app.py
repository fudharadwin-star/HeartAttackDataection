import streamlit as st
import numpy as np
from sklearn.ensemble import IsolationForest

# --- 1. معالجة البيانات (الخوارزمية) ---
# توليد بيانات طبيعية
normal_data = np.random.normal(loc=80, scale=5, size=(100, 1))
# إضافة هجمات
attack_data = np.array([[180], [190], [20], [5]])
all_data = np.vstack((normal_data, attack_data))

# تدريب الموديل
model = IsolationForest(contamination=0.04)
model.fit(all_data)

# --- 2. تصميم الواجهة (Streamlit) ---
st.set_page_config(page_title="mHealth Security System", layout="centered")
st.title("🛡️ mHealth Cyber-Security Monitor")
st.write("---")

# السلايدر الذي يتحكم في النبض
pulse = st.slider("Simulate Patient Pulse (BPM)", 50, 200, 80, key="pulse_input")

# استخدام الموديل للتنبؤ (الربط بين السلايدر والخوارزمية)
# نحول النبض الذي اختاره المستخدم إلى شكل يفهمه الموديل
input_data = np.array([[pulse]])
prediction = model.predict(input_data)

# عرض النتيجة
if prediction[0] == -1:
    st.error(f"⚠️ SECURITY ALERT: Anomaly Detected! (Pulse: {pulse})")
else:
    st.success(f"✅ Status: Normal (Pulse: {pulse})")

st.write("---")
st.info("System Status: Active | Algorithms: Isolation Forest | Protection: Zero-Trust")




