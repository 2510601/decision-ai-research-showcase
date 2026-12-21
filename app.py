from __future__ import annotations

import streamlit as st
import plotly.graph_objects as go


# ============================================================
# DECISION LAB
# Behavioral-economics-based personalized AI decision research
# Shareable educational exhibition app
# ============================================================

st.set_page_config(
    page_title="Decision Lab | 개인화 AI 의사결정 연구",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------
# 1. Confirmed final-result data
# ----------------------------
# Only figures explicitly available from the user's FINAL experiment summary
# are entered here. Missing exact results are deliberately not fabricated.

MAE_BASELINE = 0.015291
MAE_FINAL = 0.011291
MAE_REDUCTION_PCT = (MAE_BASELINE - MAE_FINAL) / MAE_BASELINE * 100

ADVICE_EVENTS = 113
TOTAL_DECISIONS = 279
DIRECTION_MATCHES = 60
DIRECTION_ACCURACY_PCT = DIRECTION_MATCHES / ADVICE_EVENTS * 100
ADVICE_RATE_PCT = ADVICE_EVENTS / TOTAL_DECISIONS * 100

P03_BEARISH_WEIGHT_RANGE = (0.2118, 0.2200)
P03_BULLISH_WEIGHT_RANGE = (0.6161, 0.6282)

# Exact return and drawdown values confirmed in the final experiment summary.
# Do not add an exact 50% or 100% drawdown because those figures were not provided.
H3_CONFIRMED_RETURNS = {
    "25% 수용": 12.06,
    "100% 수용": 14.11,
}
H3_25_MDD = -6.98
PROFILES = [
    ("P01", "균형형", "특정 편향을 상대적으로 강하게 두지 않은 기준 유형"),
    ("P02", "낮은 손실회피", "손실에 대한 민감도가 상대적으로 낮은 유형"),
    ("P03", "높은 손실회피", "손실에 대한 민감도가 상대적으로 높은 유형"),
    ("P04", "처분효과", "이익·손실 상황에 따라 매도 판단이 달라지는 유형"),
    ("P05", "현상유지 편향", "기존 상태를 유지하려는 경향을 반영한 유형"),
    ("P06", "주의 민감도", "새로운 정보와 주목도 변화에 민감한 유형"),
    ("P07", "확률 가중", "객관적 확률을 주관적으로 다르게 평가하는 유형"),
    ("P08", "복합 편향", "여러 심리적 특성을 함께 반영한 유형"),
]

NAV = [
    "한눈에 보기",
    "연구 설계",
    "H1 · 심리 특성과 선택",
    "H2 · AI의 행동 예측",
    "H3 · 조언 수용률과 성과",
    "H4 · 개인화 전략의 효과",
    "종합 결론",
]

# ----------------------------
# 2. Styling
# ----------------------------

st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Pretendard:wght@400;500;600;700;800;900&display=swap');
      html, body, [class*="css"] {
        font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
      }
      .stApp {
        background:
          radial-gradient(circle at 85% 0%, rgba(33, 93, 133, .20), transparent 28%),
          linear-gradient(180deg, #071321 0%, #0a1726 48%, #0b1929 100%);
        color: #edf4fb;
      }
      [data-testid="stSidebar"] {
        background: #091625;
        border-right: 1px solid rgba(155, 185, 212, .15);
      }
      [data-testid="stSidebar"] * { color: #eaf2fa; }
      .block-container { padding-top: 2.1rem; padding-bottom: 3rem; max-width: 1220px; }
      h1, h2, h3, h4 { color: #f5f8fc !important; letter-spacing: -0.035em; }
      p, li, label, [data-testid="stMarkdownContainer"] { color: #d5e0eb; }
      .eyebrow {
        color: #65d6ca; font-size: .76rem; font-weight: 800;
        letter-spacing: .17em; text-transform: uppercase; margin-bottom: .65rem;
      }
      .hero {
        border: 1px solid rgba(129, 174, 208, .28);
        background: linear-gradient(120deg, rgba(20, 48, 73, .97), rgba(12, 32, 51, .92));
        border-radius: 24px; padding: 2.25rem 2.35rem;
        box-shadow: 0 18px 55px rgba(0,0,0,.22);
      }
      .hero h1 { font-size: clamp(2.0rem, 5vw, 3.55rem); line-height: 1.12; margin: 0 0 .8rem 0; }
      .hero-sub { color: #b9cada; font-size: 1.03rem; line-height: 1.75; max-width: 850px; margin: 0; }
      .pill {
        display: inline-block; border: 1px solid rgba(101,214,202,.38);
        color: #8ce5dc; background: rgba(35,135,128,.13);
        border-radius: 999px; padding: .32rem .72rem; font-size: .76rem;
        font-weight: 700; margin: 0 .35rem .35rem 0;
      }
      .panel {
        background: rgba(16, 35, 54, .82); border: 1px solid rgba(145, 176, 204, .18);
        border-radius: 18px; padding: 1.15rem 1.25rem; height: 100%;
      }
      .panel-kicker { color: #7edbd1; font-size: .76rem; font-weight: 800; letter-spacing: .12em; }
      .panel-title { color: #f3f7fb; font-size: 1.08rem; font-weight: 800; margin: .35rem 0 .55rem; }
      .muted { color: #9fb2c5; font-size: .9rem; line-height: 1.7; }
      .big-number { color: #f4f8fc; font-size: 2rem; font-weight: 900; letter-spacing: -.04em; }
      .good { color: #70ded0; }
      .warning { color: #f3c978; }
      .rule { border: 0; border-top: 1px solid rgba(147,177,202,.18); margin: 1.4rem 0; }
      .callout {
        border-left: 3px solid #62cfc3; background: rgba(43, 116, 117, .13);
        border-radius: 0 12px 12px 0; padding: .9rem 1.05rem; margin: .7rem 0 1rem;
      }
      .caution {
        border-left: 3px solid #e7b95f; background: rgba(143, 100, 27, .13);
        border-radius: 0 12px 12px 0; padding: .9rem 1.05rem; margin: .7rem 0 1rem;
      }
      .profile-id { color: #72d9cf; font-size: .75rem; font-weight: 800; letter-spacing: .1em; }
      .profile-name { color: #f0f5fb; font-size: 1rem; font-weight: 800; margin: .25rem 0; }
      .profile-desc { color: #a8bbcd; font-size: .83rem; line-height: 1.55; }
      .footer {
        color: #8298ad; font-size: .76rem; display:flex; justify-content:space-between;
        gap:1rem; flex-wrap:wrap; border-top:1px solid rgba(147,177,202,.16);
        padding-top:1rem; margin-top:2.2rem;
      }
      div[data-testid="stMetric"] {
        background: rgba(16, 35, 54, .82); border: 1px solid rgba(145,176,204,.18);
        padding: 1rem 1.1rem; border-radius: 16px;
      }
      div[data-testid="stMetricLabel"] p { color: #9fb4c8 !important; }
      div[data-testid="stMetricValue"] { color: #f4f8fc !important; }
      .stTabs [data-baseweb="tab-list"] { gap: .35rem; }
      .stTabs [data-baseweb="tab"] { background: rgba(16,35,54,.7); border-radius: 10px 10px 0 0; }
      .stButton button, .stDownloadButton button {
        border-radius: 10px; border: 1px solid rgba(119,190,190,.35);
      }
      a { color: #7bddd2 !important; }
    </style>
    """,
    unsafe_allow_html=True,
)
# ----------------------------
# 3. Reusable UI helpers
# ----------------------------


def section_title(kicker: str, title: str, subtitle: str | None = None) -> None:
    st.markdown(f'<div class="eyebrow">{kicker}</div>', unsafe_allow_html=True)
    st.title(title)
    if subtitle:
        st.markdown(f'<p class="muted">{subtitle}</p>', unsafe_allow_html=True)


def panel(kicker: str, title: str, body: str) -> None:
    st.markdown(
        f"""
        <div class="panel">
          <div class="panel-kicker">{kicker}</div>
          <div class="panel-title">{title}</div>
          <div class="muted">{body}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def note(text: str, caution: bool = False) -> None:
    cls = "caution" if caution else "callout"
    st.markdown(f'<div class="{cls}">{text}</div>', unsafe_allow_html=True)


def make_bar_chart(title: str, labels: list[str], values: list[float], y_title: str, suffix: str = "") -> go.Figure:
    fig = go.Figure(
        data=[
            go.Bar(
                x=labels,
                y=values,
                text=[f"{v:.5f}{suffix}" if abs(v) < 1 else f"{v:.2f}{suffix}" for v in values],
                textposition="outside",
                marker=dict(color=["#5e9dbb", "#65d6ca", "#8cabc2"][: len(values)]),
                hovertemplate="%{x}<br>%{y:.5f}" + suffix + "<extra></extra>",
            )
        ]
    )
    fig.update_layout(
        title=dict(text=title, font=dict(size=16, color="#eef5fb")),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#d8e4ef"),
        yaxis_title=y_title,
        xaxis=dict(showgrid=False, tickfont=dict(color="#c6d4e1")),
        yaxis=dict(gridcolor="rgba(168,190,210,.13)", zerolinecolor="rgba(168,190,210,.25)"),
        margin=dict(l=20, r=20, t=58, b=35),
        height=340,
        showlegend=False,
    )
    return fig


def show_footer() -> None:
    st.markdown(
        """
        <div class="footer">
          <span>DECISION LAB · BEHAVIORAL AI RESEARCH</span>
          <span>수치 출처: 사용자가 정리한 최종 실험 결과</span>
          <span>교육용 연구 전시물 · 실제 투자 조언 아님</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ----------------------------
# 4. Pages
# ----------------------------
# ----------------------------
# PAGE 1. Overview
# ----------------------------

def page_overview():
    st.markdown(
        """
        <div class="hero">
          <div class="eyebrow">BEHAVIORAL AI · RESEARCH EXHIBITION</div>
          <h1>AI, 인간의 선택을<br>이해하다.</h1>
          <p class="hero-sub">
            행동경제학의 심리적 편향을 수학적으로 모델링하고,
            시장 분석과 결합하여 개인의 특성을 반영하는
            AI 의사결정 지원 모델을 탐구한다.
          </p>
          <br>
          <span class="pill">행동경제학</span>
          <span class="pill">개인화 AI</span>
          <span class="pill">머신러닝</span>
          <span class="pill">투자 시뮬레이션</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("## 연구 질문")
    st.markdown(
        """
        인간은 개인의 심리적 특성에 따라 서로 다른 의사결정을 내린다.
        이러한 차이를 행동경제학 이론을 바탕으로 수학적으로 모델링하고
        AI가 학습한다면, 일반적인 시장 분석 AI보다 개인에게 적합한
        의사결정 조언을 제공할 수 있을까?
        """
    )

    st.markdown("---")
    st.markdown("## 최종 실험에서 확인한 주요 결과")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "시장 예측 MAE",
        f"{MAE_FINAL:.6f}",
        f"{MAE_REDUCTION_PCT:.2f}% 감소",
    )

    c2.metric(
        "방향 일치율",
        f"{DIRECTION_ACCURACY_PCT:.2f}%",
        "조언 발생 113건 중 60건",
    )

    c3.metric(
        "조언 발생 비율",
        f"{ADVICE_RATE_PCT:.2f}%",
        "전체 의사결정 279건 중 113건",
    )

    st.markdown("---")
    st.markdown("## 이 연구에서 확인한 것")

    left, right = st.columns(2)

    with left:
        panel(
            "01 · HUMAN BEHAVIOR",
            "사람마다 다른 의사결정",
            "손실회피, 처분효과, 현상유지 편향 등 "
            "행동경제학의 개념을 개인별 심리 특성으로 모델링했다.",
        )

    with right:
        panel(
            "02 · AI MODEL",
            "시장 정보와 개인 특성의 결합",
            "시장 예측 신호를 개인의 심리적 특성과 결합해 "
            "투자 비중을 조정하는 구조를 설계했다.",
        )

    st.markdown("")
    st.markdown("## 탐구의 네 가지 가설")

    hypotheses = [
        ("H1", "심리 특성과 선택", "심리적 특성에 따라 의사결정 반응이 달라지는가?"),
        ("H2", "AI 예측 성능", "AI는 시장 변화와 개인의 행동을 예측할 수 있는가?"),
        ("H3", "조언 수용률", "조언을 수용하는 정도에 따라 투자 성과가 달라지는가?"),
        ("H4", "개인화 효과", "개인화 AI가 더 적합한 의사결정을 지원하는가?"),
    ]

    for code, title, description in hypotheses:
        with st.container(border=True):
            st.markdown(f"**{code} · {title}**")
            st.write(description)

    note(
        "이 전시물은 실제 투자 추천 서비스가 아니라, "
        "행동경제학 기반 AI 의사결정 모델을 분석한 교육용 연구 결과이다.",
        caution=True,
    )
# ----------------------------
# PAGE 2. Research Design
# ----------------------------

def page_design():
    section_title(
        "RESEARCH DESIGN",
        "연구 설계",
        "행동경제학의 이론을 수학적 변수로 바꾸고 시장 분석과 결합한 과정",
    )

    st.markdown("## 1. 연구 설계의 변화")

    st.markdown(
        """
        초기에는 실제 투자자의 선택을 직접 수집하고,
        개인별 심리적 특성과 의사결정의 관계를 분석하려 했다.

        하지만 실제 인간의 선택 데이터를 충분히 확보하고
        일관된 형태로 학습시키는 데 현실적인 한계가 있었다.

        이에 행동경제학 이론을 바탕으로 심리적 특성이 서로 다른
        가상 투자자 모델을 구성하고, 각 유형의 의사결정 반응을
        수학적으로 표현하는 방식으로 연구를 수정했다.
        """
    )

    left, right = st.columns(2)

    with left:
        panel(
            "INITIAL APPROACH",
            "실제 인간의 선택 수집",
            "실제 투자자의 선택 데이터를 직접 수집하고 "
            "개인별 심리적 특성을 분석하려는 초기 설계",
        )

    with right:
        panel(
            "FINAL APPROACH",
            "가상 투자자 모델링",
            "행동경제학 이론을 바탕으로 심리 특성을 변수화하고 "
            "AI의 학습 및 투자 비중 조정에 활용하는 최종 설계",
        )

    st.markdown("---")
    st.markdown("## 2. 가상 투자자 유형")

    st.write(
        "서로 다른 심리적 특성을 반영하기 위해 "
        "8가지 가상 투자자 유형을 구성했다."
    )

    cols = st.columns(4)

    for i, (profile_id, profile_name, description) in enumerate(PROFILES):
        with cols[i % 4]:
            st.markdown(
                f"""
                <div class="panel" style="margin-bottom:12px; min-height:145px">
                  <div class="profile-id">{profile_id}</div>
                  <div class="profile-name">{profile_name}</div>
                  <div class="profile-desc">{description}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    note(
        "이 유형들은 실제 설문으로 분류한 인간 집단이 아니라, "
        "행동경제학 이론을 바탕으로 구성한 가상 투자자 모델이다.",
        caution=True,
    )

    st.markdown("---")
    st.markdown("## 3. 시장 예측 모델의 입력 변수")

    features = [
        ("1일 수익률", "단기적인 가격 변화"),
        ("5일 수익률", "최근 며칠간의 가격 흐름"),
        ("MA5 대비 가격", "단기 이동평균과 현재 가격의 차이"),
        ("MA20 대비 가격", "중기 이동평균과 현재 가격의 차이"),
        ("MA60 대비 가격", "장기 이동평균과 현재 가격의 차이"),
        ("20일 변동성", "최근 가격 변동의 크기"),
        ("RSI", "가격 상승·하락 압력의 상대적 수준"),
        ("거래량 변화", "거래 활동의 변화"),
    ]

    for i in range(0, len(features), 2):
        c1, c2 = st.columns(2)

        with c1:
            name, desc = features[i]
            panel("INPUT FEATURE", name, desc)

        with c2:
            name, desc = features[i + 1]
            panel("INPUT FEATURE", name, desc)

    st.markdown("---")
    st.markdown("## 4. 최종 모델의 작동 구조")

    stages = [
        ("01", "시장 데이터", "과거 시장 시계열 데이터와 8개 입력 변수"),
        ("02", "시장 예측", "다음 날 위험조정 수익률 예측"),
        ("03", "개인 특성 반영", "가상 투자자의 심리적 특성을 반영"),
        ("04", "투자 비중 조정", "시장 신호와 개인 특성을 결합"),
        ("05", "성과 검증", "수익률과 최대 낙폭 등을 비교"),
    ]

    for number, title, description in stages:
        st.markdown(
            f"""
            <div class="panel" style="margin-bottom:10px; display:flex; gap:18px; align-items:center">
              <div style="font-size:1.5rem;font-weight:900;color:#65d6ca">{number}</div>
              <div>
                <div class="panel-title">{title}</div>
                <div class="muted">{description}</div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")
    st.markdown("## 5. 검증 방법")

    st.write(
        """
        시장 예측 모델은 과거 데이터로 학습한 뒤 다음 달을 예측하는
        월별 확장형 워크포워드 검증을 적용했다.

        전체 검증은 19개월에 걸쳐 시간 순서를 유지하는 방식으로 진행했다.
        이는 미래의 정보를 학습 데이터에 미리 포함시키는 문제를
        방지하기 위한 설계다.
        """
    )

    st.metric("워크포워드 검증 기간", "19개월")

    note(
        "연구의 핵심은 시장 예측만으로 투자 판단을 내리는 것이 아니라, "
        "시장 신호를 개인의 심리적 특성과 결합해 의사결정 지원에 활용하는 것이다."
    )
    # ----------------------------
# PAGE 3. H1 - Psychology and Decisions
# ----------------------------

def page_h1():
    section_title(
        "HYPOTHESIS 01",
        "심리적 특성은 의사결정을 바꾸는가?",
        "동일한 시장 신호에도 개인의 심리적 특성에 따라 투자 비중 조정이 달라질 수 있는지 살펴본다.",
    )

    note(
        "<b>H1 가설</b><br>"
        "투자자의 심리적 특성에 따라 동일한 시장 정보에 대한 "
        "의사결정 반응과 투자 비중이 달라질 것이다."
    )

    st.markdown("## 1. 무엇을 확인했을까?")

    st.write(
        """
        행동경제학에서는 손실회피, 처분효과, 현상유지 편향 등
        개인의 심리적 특성이 선택에 영향을 줄 수 있다고 설명한다.

        이번 탐구에서는 이러한 특성을 가상 투자자 모델의 매개변수로
        표현하고, 시장 예측 신호와 결합했을 때 투자 비중이
        어떻게 조정되는지 살펴보았다.
        """
    )

    st.markdown("---")
    st.markdown("## 2. 최종 코드에서 확인한 결과")

    st.write(
        "P03은 손실에 대한 민감도가 상대적으로 높은 가상 투자자 유형이다. "
        "최종 모델에서 확인된 시장 신호별 투자 비중은 다음과 같다."
    )

    c1, c2 = st.columns(2)

    with c1:
        panel(
            "BEARISH SIGNAL",
            "약세 신호",
            f"투자 비중: {P03_BEARISH_WEIGHT_RANGE[0]:.4f} ~ "
            f"{P03_BEARISH_WEIGHT_RANGE[1]:.4f}",
        )

    with c2:
        panel(
            "BULLISH SIGNAL",
            "강세 신호",
            f"투자 비중: {P03_BULLISH_WEIGHT_RANGE[0]:.4f} ~ "
            f"{P03_BULLISH_WEIGHT_RANGE[1]:.4f}",
        )

    st.markdown("### P03의 시장 신호별 투자 비중")

    st.table(
        [
            {
                "시장 신호": "약세 신호",
                "투자 비중 범위": (
                    f"{P03_BEARISH_WEIGHT_RANGE[0]:.4f} ~ "
                    f"{P03_BEARISH_WEIGHT_RANGE[1]:.4f}"
                ),
            },
            {
                "시장 신호": "강세 신호",
                "투자 비중 범위": (
                    f"{P03_BULLISH_WEIGHT_RANGE[0]:.4f} ~ "
                    f"{P03_BULLISH_WEIGHT_RANGE[1]:.4f}"
                ),
            },
        ]
    )

    st.markdown("---")
    st.markdown("## 3. 결과는 무엇을 의미할까?")

    st.write(
        """
        P03 유형에서는 약세 신호에서 투자 비중이 약 0.21~0.22,
        강세 신호에서는 약 0.62~0.63 범위로 나타났다.

        이는 시장 신호가 달라질 때 개인의 심리적 특성을 반영한
        투자 비중 조정이 서로 다른 수준으로 나타날 수 있음을 보여준다.

        즉, 최종 모델은 모든 투자자에게 동일한 투자 비중을
        적용하는 대신, 가상 투자자 유형의 특성을 의사결정 과정에 반영한다.
        """
    )

    note(
        "여기 제시된 수치는 P03의 결과 사례다. "
        "8개 유형 전체의 비교 결과가 모두 제시된 것은 아니므로, "
        "이 사례만으로 모든 투자자 유형의 차이를 입증했다고 해석해서는 안 된다.",
        caution=True,
    )

    st.markdown("---")
    st.markdown("## 4. 가설 검증")

    st.write(
        """
        최종 코드에서는 개인의 심리적 특성을 반영한 투자 비중 조정이
        구현되었으며, P03 사례에서 시장 신호별 조정 차이가 확인되었다.

        다만 가상 투자자 매개변수는 행동경제학 이론을 바탕으로
        연구자가 설정한 것이므로, 이 결과가 실제 인간의 심리적
        차이를 직접 입증하는 것은 아니다.
        """
    )

    note(
        "<b>판단: 모델 내부에서 개인 특성에 따른 조정 가능성을 확인했다.</b><br>"
        "실제 인간의 행동 차이에 대한 검증과 8개 유형 전체의 정량적 비교는 추가 자료가 필요하다."
    )
    # ----------------------------
# PAGE 4. H2 - AI Prediction
# ----------------------------

def page_h2():
    section_title(
        "HYPOTHESIS 02",
        "AI는 개인의 행동 패턴을 학습할 수 있을까?",
        "개인 행동 예측과 시장 수익률 예측은 서로 다른 문제이므로 결과를 구분한다.",
    )

    st.markdown("## 가설 H2")
    st.write(
        "AI는 과거 행동 데이터를 학습해 개인별 매수·보유·매도 "
        "의사결정 확률을 예측할 수 있을 것이다."
    )

    st.markdown("---")
    st.markdown("## 1. 두 가지 예측의 구분")

    c1, c2 = st.columns(2)

    with c1:
        panel(
            "BEHAVIOR PREDICTION",
            "개인 행동 예측",
            "개인의 심리적 특성과 과거 행동을 바탕으로 "
            "매수·보유·매도 선택 확률을 예측하는 문제이다. "
            "이 결과가 H2를 직접 검증한다.",
        )

    with c2:
        panel(
            "MARKET PREDICTION",
            "시장 수익률 예측",
            "시장 변수를 바탕으로 다음 시점의 수익률을 "
            "예측하는 문제이다. 아래 MAE와 방향 일치율은 "
            "시장 예측 모듈의 성능을 보여준다.",
        )

    st.markdown("---")
    st.markdown("## 2. 최종 시장 예측 모델 성능")

    c1, c2 = st.columns(2)

    c1.metric("기준 모델 MAE", f"{MAE_BASELINE:.6f}")
    c2.metric(
        "최종 모델 MAE",
        f"{MAE_FINAL:.6f}",
        delta=f"{MAE_REDUCTION_PCT:.2f}% 감소",
    )

    st.plotly_chart(
        make_bar_chart(
            "기준 모델과 최종 모델의 평균절대오차",
            ["기준 모델", "최종 모델"],
            [MAE_BASELINE, MAE_FINAL],
            "MAE (낮을수록 오차가 작음)",
        ),
        use_container_width=True,
    )

    st.markdown("### 결과 해석")

    st.write(
        f"기준 모델의 MAE는 {MAE_BASELINE:.6f}, "
        f"최종 모델의 MAE는 {MAE_FINAL:.6f}으로 나타났다. "
        f"기준 모델과 비교하면 평균절대오차가 약 "
        f"{MAE_REDUCTION_PCT:.2f}% 감소했다. "
        "이는 최종 시장 예측 모델이 예측 오차를 줄였음을 의미한다."
    )

    st.markdown("---")
    st.markdown("## 3. 조언 발생 상황의 방향 예측")

    d1, d2, d3 = st.columns(3)

    d1.metric("전체 의사결정", f"{TOTAL_DECISIONS}건")
    d2.metric(
        "조언 발생",
        f"{ADVICE_EVENTS}건",
        delta=f"{ADVICE_RATE_PCT:.2f}%",
    )
    d3.metric(
        "방향 일치",
        f"{DIRECTION_MATCHES}건",
        delta=f"{DIRECTION_ACCURACY_PCT:.2f}%",
    )

    fig = go.Figure(
        go.Pie(
            labels=["조언 발생", "조언 미발생"],
            values=[
                ADVICE_EVENTS,
                TOTAL_DECISIONS - ADVICE_EVENTS,
            ],
            hole=0.62,
            marker=dict(colors=["#65d6ca", "#36536d"]),
            textinfo="label+percent",
            hovertemplate="%{label}: %{value}건 (%{percent})<extra></extra>",
        )
    )

    fig.update_layout(
        title="전체 의사결정 중 조언 발생 비율",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#d8e4ef"),
        height=330,
        margin=dict(l=20, r=20, t=60, b=20),
        showlegend=False,
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### 결과 해석")

    st.write(
        f"전체 {TOTAL_DECISIONS}건의 의사결정 중 "
        f"{ADVICE_EVENTS}건에서 조언이 발생했다. "
        f"조언 발생 상황에서 실제 시장 방향과 일치한 경우는 "
        f"{DIRECTION_MATCHES}건으로, 방향 일치율은 "
        f"{DIRECTION_ACCURACY_PCT:.2f}%였다."
    )

    note(
        "위 MAE와 방향 일치율은 시장 수익률 예측 결과이다. "
        "개인별 매수·보유·매도 행동 확률의 예측 성능을 "
        "직접 나타내는 수치는 아니므로 H2의 증거와 구분해야 한다.",
        caution=True,
    )

    st.markdown("### 가설 판단")

    st.write(
        "시장 예측 모듈의 평균절대오차는 기준 모델보다 감소했지만, "
        "방향 일치율은 53.10%로 제한적이었다. "
        "개인 행동 예측 가설을 직접 검증하려면 개인별 행동 확률의 "
        "최종 검증 지표와 실제 출력 결과를 별도로 제시해야 한다."
    )
    # ----------------------------
# PAGE 5. H3 - Advice Acceptance
# ----------------------------

def page_h3():
    section_title(
        "HYPOTHESIS 03",
        "AI 조언 수용률은 투자 성과를 바꿀까?",
        "조언을 더 많이 수용하는 것이 언제나 더 나은 결과로 이어지는지 살펴본다.",
    )

    st.markdown("## 가설 H3")

    st.write(
        "AI 조언을 수용하는 비율에 따라 최종 투자 성과와 "
        "위험 수준이 달라질 것이다."
    )

    st.markdown("---")
    st.markdown("## 1. 검증 방법")

    st.write(
        """
        조언 수용률을 다르게 설정한 시뮬레이션 결과를 비교했다.

        수익률은 최종적인 투자 성과를 나타내며,
        최대 낙폭(MDD)은 평가 기간 중 고점 대비 가장 크게 하락한 정도를 나타낸다.

        따라서 조언 수용 효과를 평가할 때는
        수익률과 최대 낙폭을 함께 확인해야 한다.
        """
    )

    st.markdown("---")
    st.markdown("## 2. 최종 실험에서 확인된 결과")

    c1, c2 = st.columns(2)

    with c1:
        panel(
            "25% ACCEPTANCE",
            "조언 수용률 25%",
            "최종 수익률: 12.06%<br>"
            "최대 낙폭: -6.98%",
        )

    with c2:
        panel(
            "100% ACCEPTANCE",
            "조언 수용률 100%",
            "최종 수익률: 14.11%<br>"
            "최대 낙폭: 25% 수용 조건보다 큼",
        )

    st.markdown("### 확인된 수익률 비교")

    st.plotly_chart(
        make_bar_chart(
            "조언 수용률별 최종 수익률",
            list(H3_CONFIRMED_RETURNS.keys()),
            list(H3_CONFIRMED_RETURNS.values()),
            "최종 수익률 (%)",
            suffix="%",
        ),
        use_container_width=True,
    )

    st.markdown("---")
    st.markdown("## 3. 결과 해석")

    st.write(
        """
        조언 수용률 25% 조건에서는 12.06%의 수익률과
        -6.98%의 최대 낙폭이 나타났다.

        반면 100% 수용 조건에서는 14.11%의 수익률을 기록했지만,
        최대 낙폭은 25% 수용 조건보다 크게 나타났다.

        또한 최종 실험 정리에서는 50% 수용 조건에서
        성과가 저하되는 현상이 관찰되었다.

        이를 통해 조언을 더 많이 수용하는 것이
        반드시 더 안정적인 투자 결과를 의미하지는 않는다는 점을 확인했다.
        """
    )

    note(
        "50% 수용 조건의 정확한 수익률과 최대 낙폭은 "
        "현재 확보된 최종 결과 요약에서 확인되지 않아 표시하지 않았다. "
        "100% 수용 조건의 정확한 최대 낙폭 역시 임의로 제시하지 않았다.",
        caution=True,
    )

    st.markdown("### 가설 판단")

    st.write(
        "조언 수용률에 따라 성과와 위험 수준이 달라지는 현상이 "
        "관찰되어 H3의 방향은 지지된다. "
        "다만 모든 수용률 조건의 정확한 수치와 반복 실험 결과를 "
        "함께 비교해야 차이의 크기를 더욱 엄밀하게 판단할 수 있다."
    )
    # ----------------------------
# PAGE 6. H4 - Personalization Effect
# ----------------------------

def page_h4():
    section_title(
        "HYPOTHESIS 04",
        "개인화 AI는 더 적합한 의사결정을 지원할까?",
        "누적 수익률과 위험 지표를 함께 비교해 개인화 조정의 효과를 살펴본다.",
    )

    st.markdown("## 가설 H4")

    st.write(
        "개인의 행동 특성을 반영한 개인화 AI는 "
        "일반적인 시장 분석 AI보다 개인에게 더 적합한 "
        "의사결정 지원을 제공할 것이다."
    )

    st.markdown("---")
    st.markdown("## 1. 검증 방법")

    st.write(
        """
        시장 예측 신호를 공통으로 활용하되,
        개인별 심리 특성을 반영하여 투자 비중을 조정하는 전략을 평가했다.

        전략의 효과는 누적 수익률과 최대 낙폭을 함께 비교하는 방식으로 검토했다.
        수익률이 높더라도 위험이 지나치게 커진다면
        개인에게 더 적합한 전략이라고 단정하기 어렵기 때문이다.
        """
    )

    st.markdown("---")
    st.markdown("## 2. 최종 실험에서 관찰된 결과")

    panel(
        "CUMULATIVE RETURN",
        "누적 수익률",
        "최종 탐구 정리에서는 조언이 제공된 전략의 누적 수익률이 "
        "평가 기간 후반부에 기준 전략을 앞서는 양상이 관찰되었다고 기록했다.",
    )

    st.markdown("")

    panel(
        "RISK CONTROL",
        "위험 관리",
        "개인화 투자 비중 조정은 최대 낙폭을 줄이는 방향으로 나타났다고 "
        "최종 결과에서 정리했다.",
    )

    st.markdown("---")
    st.markdown("## 3. 결과 해석")

    st.write(
        """
        개인화 전략은 시장의 상승과 하락만을 기준으로 투자 판단을 내리는 것이 아니라,
        개인의 심리적 특성에 따라 투자 비중을 조정하는 방식으로 설계되었다.

        최종 정리에서는 평가 기간 후반부의 누적 수익률과
        최대 낙폭 측면에서 개인화 조정의 가능성이 관찰되었다.

        이는 동일한 시장 정보를 활용하더라도 개인의 특성을 고려하여
        활용 방식을 달리하는 것이 의사결정 지원에 기여할 수 있음을 시사한다.
        """
    )

    note(
        "현재 확인된 최종 요약에는 전략별 누적 수익률 원자료와 "
        "정확한 최대 낙폭 수치가 포함되어 있지 않다. "
        "따라서 임의의 수익률 곡선이나 숫자 비교 그래프는 제시하지 않았다. "
        "최종 그래프 원본을 확보하면 그대로 추가하는 것이 적절하다.",
        caution=True,
    )

    st.markdown("### 가설 판단")

    st.write(
        "개인화 전략이 성과와 위험 관리에 기여할 가능성이 관찰되어 "
        "H4는 부분적으로 지지된다. "
        "다만 특정 평가 기간에서 나타난 결과만으로 "
        "모든 투자자와 시장 상황에서 우월하다고 단정할 수는 없다."
    )
    # ----------------------------
# PAGE 7. Conclusion
# ----------------------------

def page_conclusion():
    section_title(
        "CONCLUSION",
        "종합 결론",
        "확인된 결과와 추가 검증이 필요한 부분을 함께 정리한다.",
    )

    st.markdown("## 1. 가설별 검증 결과")

    summary_rows = [
        {
            "가설": "H1",
            "내용": "심리 특성과 의사결정",
            "판단": "P03 사례에서 차별적 투자 비중 조정 확인",
        },
        {
            "가설": "H2",
            "내용": "AI의 개인 행동 예측",
            "판단": "시장 예측 결과와 별도 검증 필요",
        },
        {
            "가설": "H3",
            "내용": "조언 수용률과 투자 성과",
            "판단": "수용률에 따른 수익·위험 차이 관찰",
        },
        {
            "가설": "H4",
            "내용": "개인화 전략의 효과",
            "판단": "개인화 전략의 가능성 부분적으로 확인",
        },
    ]

    st.table(summary_rows)

    st.markdown("---")
    st.markdown("## 2. 연구의 의의")

    st.write(
        """
        이번 탐구는 행동경제학의 심리적 편향을 수학적 모델의 변수로 표현하고,
        이를 시장 분석과 결합한 의사결정 지원 구조로 구현했다는 데 의미가 있다.

        또한 투자 성과를 수익률 하나로 평가하지 않고
        최대 낙폭과 함께 살펴보면서 조언의 효과가
        수익과 위험에 서로 다르게 나타날 수 있음을 검토했다.
        """
    )

    st.markdown("---")
    st.markdown("## 3. 연구의 한계")

    limitations = [
        "가상 투자자 모델을 사용했으므로 실제 인간의 의사결정 자료를 통한 검증이 필요하다.",
        "시장 방향 일치율은 53.10%로 제한적이므로 다양한 시장 구간에서 추가 검증이 필요하다.",
        "개인 행동 예측 성능과 시장 수익률 예측 성능을 분리해 평가해야 한다.",
        "누적 수익률 및 최대 낙폭 그래프의 원자료를 함께 제시해야 효과의 크기를 정확히 판단할 수 있다.",
    ]

    for item in limitations:
        st.markdown(f"- {item}")

    st.markdown("---")
    st.markdown(
        """
        <div class="hero" style="margin-top:1.5rem">
          <div class="eyebrow">FINAL TAKEAWAY</div>
          <div style="font-size:1.8rem;font-weight:850;line-height:1.35;color:#f4f8fb">
            같은 정보를 제공하는 것과,<br>
            개인의 특성을 고려해 활용을 돕는 것은 다르다.
          </div>
          <p class="hero-sub" style="margin-top:.8rem">
            이번 연구는 AI가 그 차이를 모델링하고
            의사결정 지원에 반영할 수 있는지 탐색한 과정이다.
          </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### 결과 해석 원칙")

    st.write(
        "이 전시물은 최종 탐구 결과를 중심으로 구성했다. "
        "확인되지 않은 수치는 추정하거나 임의로 보간하지 않았으며, "
        "시장 예측 결과를 개인 행동 예측 성능으로 바꾸어 해석하지 않았다. "
        "수정 전 실험 결과는 최종 성과와 합산하지 않는다."
    )


# ----------------------------
# 8. Sidebar and page navigation
# ----------------------------

with st.sidebar:
    st.markdown(
        '<div class="eyebrow">DECISION LAB</div>',
        unsafe_allow_html=True,
    )

    st.markdown("## 연구 탐색 메뉴")

    page = st.radio(
        "페이지 선택",
        NAV,
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown("**연구 키워드**")
    st.caption(
        "행동경제학 · 가상 투자자 · 머신러닝 · "
        "워크포워드 검증 · 개인화"
    )

    st.markdown("---")
    st.caption("교육용 연구 전시물 · 실제 투자 조언 아님")


# ----------------------------
# 9. Page router
# ----------------------------

if page == "한눈에 보기":
    page_overview()

elif page == "연구 설계":
    page_design()

elif page == "H1 · 심리 특성과 선택":
    page_h1()

elif page == "H2 · AI의 행동 예측":
    page_h2()

elif page == "H3 · 조언 수용률과 성과":
    page_h3()

elif page == "H4 · 개인화 전략의 효과":
    page_h4()

else:
    page_conclusion()


# ----------------------------
# 10. Footer
# ----------------------------

show_footer()
