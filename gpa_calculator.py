import streamlit as st

st.set_page_config(page_title="GPA Calculator", layout="centered")

st.title("Subject Grades and GPA Calculator")
st.write("Please enter your marks below as text. They will be converted to numbers when you calculate.")

# 1. PSUP (internal, lab, sem)
st.header("1. PSUP")
col1, col2, col3 = st.columns(3)
with col1:
    psup_internal_str = st.text_input("PSUP Internal", key="psup_int")
with col2:
    psup_lab_str = st.text_input("PSUP Lab", key="psup_lab")
with col3:
    psup_sem_str = st.text_input("PSUP Sem", key="psup_sem")

# 2. TEC (internal, lab, sem)
st.header("2. TEC")
col1, col2, col3 = st.columns(3)
with col1:
    tec_internal_str = st.text_input("TEC Internal", key="tec_int")
with col2:
    tec_lab_str = st.text_input("TEC Lab", key="tec_lab")
with col3:
    tec_sem_str = st.text_input("TEC Sem", key="tec_sem")

# 3. EP (internal, lab, sem)
st.header("3. EP")
col1, col2, col3 = st.columns(3)
with col1:
    ep_internal_str = st.text_input("EP Internal", key="ep_int")
with col2:
    ep_lab_str = st.text_input("EP Lab", key="ep_lab")
with col3:
    ep_sem_str = st.text_input("EP Sem", key="ep_sem")

# 4. EGD (internal, lab)
st.header("4. EGD")
col1, col2 = st.columns(2)
with col1:
    egd_internal_str = st.text_input("EGD Internal", key="egd_int")
with col2:
    egd_lab_str = st.text_input("EGD Lab", key="egd_lab")

# 5. ES (internal, lab)
st.header("5. ES")
col1, col2 = st.columns(2)
with col1:
    es_internal_str = st.text_input("ES Internal", key="es_int")
with col2:
    es_lab_str = st.text_input("ES Lab", key="es_lab")

# 6. CS (internal, lab)
st.header("6. CS")
col1, col2 = st.columns(2)
with col1:
    cs_internal_str = st.text_input("CS Internal", key="cs_int")
with col2:
    cs_lab_str = st.text_input("CS Lab", key="cs_lab")

# 7. CODE (internal, sem)
st.header("7. CODE")
col1, col2 = st.columns(2)
with col1:
    code_internal_str = st.text_input("CODE Internal", key="code_int")
with col2:
    code_sem_str = st.text_input("CODE Sem", key="code_sem")

st.markdown("---")

if st.button("Calculate Result", type="primary"):
    try:
        # Convert all inputs to floats (defaulting to 0.0 if empty)
        psup_internal = float(psup_internal_str) if psup_internal_str.strip() else 0.0
        psup_lab = float(psup_lab_str) if psup_lab_str.strip() else 0.0
        psup_sem = float(psup_sem_str) if psup_sem_str.strip() else 0.0

        tec_internal = float(tec_internal_str) if tec_internal_str.strip() else 0.0
        tec_lab = float(tec_lab_str) if tec_lab_str.strip() else 0.0
        tec_sem = float(tec_sem_str) if tec_sem_str.strip() else 0.0

        ep_internal = float(ep_internal_str) if ep_internal_str.strip() else 0.0
        ep_lab = float(ep_lab_str) if ep_lab_str.strip() else 0.0
        ep_sem = float(ep_sem_str) if ep_sem_str.strip() else 0.0

        egd_internal = float(egd_internal_str) if egd_internal_str.strip() else 0.0
        egd_lab = float(egd_lab_str) if egd_lab_str.strip() else 0.0

        es_internal = float(es_internal_str) if es_internal_str.strip() else 0.0
        es_lab = float(es_lab_str) if es_lab_str.strip() else 0.0

        cs_internal = float(cs_internal_str) if cs_internal_str.strip() else 0.0
        cs_lab = float(cs_lab_str) if cs_lab_str.strip() else 0.0

        code_internal = float(code_internal_str) if code_internal_str.strip() else 0.0
        code_sem = float(code_sem_str) if code_sem_str.strip() else 0.0
        
        # -------------------------------------------------------------
        # TODO: Add your calculations here using the float variables above!
        # Example calculation for subject grades:
        psup_grade = (psup_internal + (psup_lab*(16/40))+(psup_sem*(24/60)))
        tec_grade = (tec_internal + (tec_lab*(16/40))+(tec_sem*(24/60)))
        ep_grade = (ep_internal + (ep_lab*(16/40))+(ep_sem*(24/60)))
        egd_grade = (egd_internal + egd_lab)
        es_grade = (es_internal + es_lab)
        cs_grade = (cs_internal + cs_lab)
        code_grade = (code_internal + (code_sem*40/60))
        
        final_grade = (4*(ep_grade + code_grade)) +(3*(psup_grade + es_grade + egd_grade)) + (2*(tec_grade)) + (1*(cs_grade))
        # -------------------------------------------------------------
        
        st.success("Calculations applied successfully!")
        
        st.subheader("Individual Subject Grades")
        st.write(f"**PSUP Grade:** {psup_grade/10}")
        st.write(f"**TEC Grade:** {tec_grade/10}")
        st.write(f"**EP Grade:** {ep_grade/10}")
        st.write(f"**EGD Grade:** {egd_grade/10}")
        st.write(f"**ES Grade:** {es_grade/10}")
        st.write(f"**CS Grade:** {cs_grade/10}")
        st.write(f"**CODE Grade:** {code_grade/10}")
        
        st.subheader("Final Result")
        st.info(f"**Final Grade:** {final_grade}/20 = {final_grade/20}")
        
    except ValueError:
        st.error("Invalid input! Please make sure you have entered valid numbers for the marks.")
