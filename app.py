        hide_index=True,
    )
    st.markdown("### 연구의 의의")
    st.write(
        "이번 탐구는 행동경제학의 심리적 편향을 수학적 모델의 변수로 표현하고, 이를 시장 분석과 결합한 의사결정 지원 구조로 구현했다는 데 의미가 있습니다. 또한 투자 성과를 수익률 하나로 평가하지 않고 최대 낙폭과 함께 살펴보면서 조언의 효과가 수익과 위험에 서로 다르게 나타날 수 있음을 검토했습니다."
    )
    st.markdown("### 연구의 한계")
    st.markdown(
        "- 가상 투자자 모델을 사용했으므로 실제 인간의 의사결정 자료를 통한 검증이 필요합니다.\n"
        "- 시장 방향 일치율은 53.10%로 제한적이므로 다양한 시장 구간에서 추가 검증이 필요합니다.\n"
        "- 개인 행동 예측 성능과 시장 수익률 예측 성능을 분리해 평가해야 합니다.\n"
        "- 누적 수익률 및 최대 낙폭 그래프의 원자료를 함께 제시해야 효과의 크기를 정확히 판단할 수 있습니다."
    )
    st.markdown(
        "<div class='hero' style='margin-top:1.5rem'><div class='eyebrow'>FINAL TAKEAWAY</div><div style='font-size:1.8rem;font-weight:850;line-height:1.35;color:#f4f8fb'>같은 정보를 제공하는 것과,<br>개인의 특성을 고려해 활용을 돕는 것은 다르다.</div><p class='hero-sub' style='margin-top:.8rem'>이번 연구는 AI가 그 차이를 모델링하고 의사결정 지원에 반영할 수 있는지 탐색한 과정이다.</p></div>",
        unsafe_allow_html=True,
    )


with st.sidebar:
    st.markdown("<div class='eyebrow'>DECISION LAB</div>", unsafe_allow_html=True)
    st.markdown("## 연구 탐색 메뉴")
    page = st.radio("페이지 선택", NAV, label_visibility="collapsed")
    st.markdown("---")
    st.markdown("**연구 키워드**")
    st.caption("행동경제학 · 가상 투자자 · 머신러닝 · 워크포워드 검증 · 개인화")
    st.markdown("---")
    st.caption("교육용 연구 전시물 · 실제 투자 조언 아님")

if page == "한눈에 보기":
    page_overview()
elif page == "연구 설계":
    page_design()
elif page == "H1 · 심리 특성과 선택":
    page_h1()
elif page == "H2 · AI 예측 성능":
    page_h2()
elif page == "H3 · 조언 수용률":
    page_h3()
elif page == "H4 · 개인화 효과":
    page_h4()
else:
    page_conclusion()

st.markdown("---")
st.markdown(
    "<div style='display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;color:#8295aa;font-size:.78rem'><span>DECISION LAB · BEHAVIORAL AI RESEARCH</span><span>수치 출처: 최종 탐구 코드 및 사용자가 정리한 최종 실험 결과</span></div>",
    unsafe_allow_html=True,
)
