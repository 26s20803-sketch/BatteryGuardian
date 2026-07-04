import streamlit as st

from main import (
    get_system_info,
    get_running_programs,
    calculate_battery_stress,
    save_report
)

st.set_page_config(
    page_title="Battery Guardian AI",
    page_icon="🔋",
    layout="centered"
)

st.title("🔋 Battery Guardian AI")

st.write("배터리 스트레스 분석 프로그램")

st.divider()
# ==========================
# 사용자 입력
# ==========================

st.subheader("사용자 입력")

fast_charge = st.radio(
    "고속충전을 사용했나요?",
    ["예", "아니오"]
)

brightness = st.slider(
    "평균 화면 밝기",
    min_value=0,
    max_value=100,
    value=50
)

charge_count = st.number_input(
    "오늘 충전 횟수",
    min_value=0,
    max_value=20,
    value=1
)

st.divider()

analyze = st.button("🔍 분석 시작")
if analyze:

    system_info = get_system_info()

    categories, process_list = get_running_programs()

    user_input = {
        "fast_charge": "Y" if fast_charge == "예" else "N",
        "brightness": brightness,
        "charge_count": charge_count
    }

    result = calculate_battery_stress(
        system_info,
        user_input,
        categories
    )
    st.divider()

    st.subheader("자동 분석")

    st.write(f"현재 시간 : {system_info['time']}")
    st.write(f"배터리 : {system_info['battery']}%")
    st.write(f"충전 상태 : {system_info['charging']}")
    st.write(f"CPU : {system_info['cpu']}%")
    st.write(f"RAM : {system_info['ram']}%")
    st.divider()

    st.subheader("Battery Stress Index")

    st.metric(
        label="배터리 스트레스 점수",
        value=f"{result['stress']}점",
        delta=result["status"]
    )
    st.subheader("원인")

    if result["reasons"]:

        for reason in result["reasons"]:

            st.write("•", reason)

    else:

        st.success("특별한 문제가 발견되지 않았습니다.")
        st.subheader("AI 추천")

    if result["recommendations"]:

        for recommendation in result["recommendations"]:

            st.info(recommendation)

    else:

        st.success("현재 사용 습관을 유지하세요.")
        save_report(
        system_info,
        user_input,
        categories,
        result
    )

    st.success("report.txt가 저장되었습니다.")
    with open("report.txt", "r", encoding="utf-8") as file:
        report = file.read()

    st.download_button(
        label="📄 보고서 다운로드",
        data=report,
        file_name="BatteryGuardian_Report.txt",
        mime="text/plain"
    )