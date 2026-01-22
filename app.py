import streamlit as st
import numpy as np

# ================== Page Config ==================
st.set_page_config(
    page_title="Diabetes Prediction App",
    page_icon="🩺",
    layout="centered"
)

# ================== CSS Styling ==================
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
}

.main {
    background-color: rgba(255,255,255,0.05);
    padding: 30px;
    border-radius: 20px;
    box-shadow: 0 0 30px rgba(0,0,0,0.4);
}

h1 {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
}

h3 {
    color: #00e5ff;
}

label {
    font-size: 16px;
}

div[data-baseweb="spinbutton"] input {
    background-color: #1e1e1e;
    color: white;
    border-radius: 12px;
}

.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #00e5ff, #00c853);
    color: black;
    font-size: 18px;
    border-radius: 14px;
    padding: 10px;
    border: none;
}

.stButton > button:hover {
    transform: scale(1.03);
    transition: 0.2s;
}
</style>
""", unsafe_allow_html=True)

# ================== Functions ==================
def glucose_level(glucose):
    if glucose >= 126:
        return "High Glucose (เสี่ยงเบาหวาน)"
    elif glucose >= 100:
        return "Pre-Diabetes (ก่อนเป็นเบาหวาน)"
    else:
        return "Normal Glucose (ปกติ)"

def bmi_level(bmi):
    if bmi >= 30:
        return "อ้วน"
    elif bmi >= 25:
        return "น้ำหนักเกิน"
    elif bmi >= 18.5:
        return "ปกติ"
    else:
        return "น้ำหนักต่ำกว่าเกณฑ์"

def bp_level(bp):
    if bp >= 90:
        return "ความดันสูง"
    elif bp >= 60:
        return "ปกติ"
    else:
        return "ความดันต่ำ"

# ================== UI ==================
st.title("🩺 เว็บแอปทำนายโรคเบาหวาน")
st.write("กรอกข้อมูลสุขภาพของคุณเพื่อประเมินความเสี่ยง")
st.markdown("---")

# ================== Input Section ==================
col1, col2 = st.columns(2)

with col1:
    pregnancies = st.number_input("🤰 การตั้งครรภ์", 0, 20, 0)
    glucose = st.number_input("🩸 ระดับกลูโคส", 0, 300, 110)
    blood_pressure = st.number_input("❤️ ความดันโลหิต", 0, 200, 80)
    skin_thickness = st.number_input("🧬 ความหนาของผิวหนัง", 0, 100, 20)

with col2:
    insulin = st.number_input("💉 ระดับอินซูลิน", 0, 900, 80)
    bmi = st.number_input("⚖️ ค่า BMI", 0.0, 60.0, 25.0)
    dpf = st.number_input("🧬 ฟังก์ชันสายเลือดเบาหวาน", 0.0, 3.0, 0.5)
    age = st.number_input("🎂 อายุ", 1, 120, 25)

# ================== Show Levels ==================
st.markdown("### 📊 ระดับของค่าที่กรอก")

level = glucose_level(glucose)
if "High" in level:
    st.error("🩸 กลูโคส: " + level)
elif "Pre" in level:
    st.warning("🩸 กลูโคส: " + level)
else:
    st.success("🩸 กลูโคส: " + level)

st.info("❤️ ความดันโลหิต: " + bp_level(blood_pressure))
st.info("⚖️ BMI: " + bmi_level(bmi))

# ================== Prediction Button ==================
st.markdown("---")

if st.button("🔍 ทำนายความเสี่ยง"):
    # ตัวอย่าง Logic ง่าย (แทนโมเดล ML)
    score = 0
    if glucose >= 126:
        score += 2
    if bmi >= 30:
        score += 2
    if age >= 45:
        score += 1
    if insulin >= 150:
        score += 1

    st.markdown("## 📌 ผลการประเมิน")

    if score >= 4:
        st.error("🔴 ความเสี่ยงสูงในการเป็นโรคเบาหวาน")
    elif score >= 2:
        st.warning("🟡 มีความเสี่ยงปานกลาง ควรดูแลสุขภาพ")
    else:
        st.success("🟢 ความเสี่ยงต่ำ")

    st.caption("⚠️ ผลลัพธ์นี้เป็นเพียงการประเมินเบื้องต้น ไม่ใช่การวินิจฉัยทางการแพทย์")
