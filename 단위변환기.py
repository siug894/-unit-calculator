import streamlit as st

st.sidebar.subheader("[단위 선택]")
st.sidebar.write("변환할 단위를 선택하세요")
unit_type = st.sidebar.radio("", ["길이", "온도", "무게"], label_visibility="collapsed")

st.markdown("<h1 style='text-align: center;'>만능 단위 변환기</h1>", unsafe_allow_html=True)
st.markdown("---")

if unit_type == "길이":
    st.write("길이 변환: 인치<->센티미터")
    units = ["인치", "센티미터"]
elif unit_type == "온도":
    st.write("온도 변환: 화씨<->섭씨")
    units = ["화씨", "섭씨"]
else:
    st.write("무게 변환: 킬로그램<->파운드")
    units = ["킬로그램", "파운드"]

val = st.number_input("변환할 값을 입력하세요", value=0.0, step=10.0)

col1, col2 = st.columns(2)

with col1:
    in_unit = st.radio("입력 단위", units, key="input_radio")
with col2:
    out_unit = st.radio("출력 단위", units, key="output_radio", index=1)

if st.button("[변환하기]"):
    result = val
    
    if unit_type == "길이":
        if in_unit == "인치" and out_unit == "센티미터":
            result = val * 2.54
        elif in_unit == "센티미터" and out_unit == "인치":
            result = val / 2.54
            
    elif unit_type == "온도":
        if in_unit == "섭씨" and out_unit == "화씨":
            result = (val * 1.8) + 32
        elif in_unit == "화씨" and out_unit == "섭씨":
            result = (val - 32) / 1.8
            
    elif unit_type == "무게":
        if in_unit == "킬로그램" and out_unit == "파운드":
            result = val * 2.20
        elif in_unit == "파운드" and out_unit == "킬로그램":
            result = val / 2.20
            
    st.success(f"결과 : {val} {in_unit} = {round(result, 2)} {out_unit}")