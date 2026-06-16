import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="분수 피자 나라", layout="wide")

st.title("🍕 재미있는 분수 피자 나라")

# 탭 만들기
menu = st.tabs(["1. 피자 조작하기", "2. 분수 퀴즈 풀기"])

with menu[0]:
    st.subheader("피자를 나누고 먹을 조각을 골라봐요!")

    total_options = [2, 3, 4, 6, 8, 10, 12]
    total = st.select_slider(
        "1) 피자를 몇 등분할까요?",
        options=total_options,
        value=4,
        help="원하는 피자 조각 수를 선택해 보세요."
    )

    eaten = st.slider(
        "2) 몇 조각을 먹을까요?",
        min_value=0,
        max_value=total,
        value=min(1, total),
        step=1,
        help="전체 조각 수까지만 선택할 수 있어요."
    )

    # 피자 조각 시각화
    cols = st.columns(total)
    for i, col in enumerate(cols):
        with col:
            is_selected = i < eaten
            bg_color = "#ffd166" if is_selected else "#f7e7c8"
            border_color = "#f39c12" if is_selected else "#d99b5a"
            st.markdown(
                f"""
                <div style=
                    "background-color:{bg_color};
                    border: 3px solid {border_color};
                    border-radius: 16px;
                    height: 76px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-size: 28px;
                    margin: 4px 0;">
                    🍕
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        """
        <div style="
            text-align: center;
            font-size: 22px;
            font-weight: bold;
            margin-top: 18px;
            color: #1f3a5f;">
            내가 만든 분수
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div style="display: flex; justify-content: center; align-items: center; margin-top: 8px;">
            <div style="text-align: center;">
                <div style="font-size: 58px; line-height: 1; color: #0f172a;">{eaten}</div>
                <div style="border-top: 3px solid #334155; width: 70px; margin: 6px auto;"></div>
                <div style="font-size: 58px; line-height: 1; color: #0f172a;">{total}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.caption(
        f"➡️ {total}등분 중 {eaten}조각을 먹으면, 분수는 {eaten}/{total}입니다."
    )

    # 큰 분수를 더 쉽게 이해하도록 보조 설명 추가
    if total >= 6:
        st.info("큰 수의 분수도 피자 조각 수를 보며 쉽게 비교해 볼 수 있어요.")

with menu[1]:
    st.subheader("분수 크기를 비교해 봐요!")

    quiz_data = [
        ("1/2과 1/4 중 어느 분수가 더 클까요?", ["1/2", "1/4"], "1/2"),
        ("1/3과 1/6 중 어느 분수가 더 클까요?", ["1/3", "1/6"], "1/3"),
        ("2/3과 3/4 중 어느 분수가 더 클까요?", ["2/3", "3/4"], "3/4"),
        ("1/5과 1/2 중 어느 분수가 더 클까요?", ["1/5", "1/2"], "1/2"),
        ("1/4과 1/3 중 어느 분수가 더 작을까요?", ["1/4", "1/3"], "1/4"),
        ("2/5과 3/5 중 어느 분수가 더 작을까요?", ["2/5", "3/5"], "2/5"),
        ("3/8과 5/8 중 어느 분수가 더 작을까요?", ["3/8", "5/8"], "3/8"),
    ]

    if "quiz_index" not in st.session_state:
        st.session_state.quiz_index = 0

    current_question, options, answer = quiz_data[st.session_state.quiz_index]
    radio_key = f"quiz_choice_{st.session_state.quiz_index}"

    st.write(f"문제: {current_question}")

    choice = st.radio(
        "정답을 골라 주세요.",
        options,
        index=None,
        horizontal=True,
        key=radio_key,
    )

    if st.button("정답 확인하기"):
        if choice is None:
            st.warning("정답을 선택한 뒤 버튼을 눌러 주세요.")
        elif choice == answer:
            st.success("정답입니다! 🎉 정말 잘했어요!")
            st.session_state.quiz_index = (st.session_state.quiz_index + 1) % len(quiz_data)
            st.session_state.pop(radio_key, None)

            balloon_html = """
            <style>
            @keyframes float-up {
                0% { transform: translateY(0) scale(1); }
                50% { transform: translateY(-18px) scale(1.05); }
                100% { transform: translateY(0) scale(1); }
            }
            .balloon-box {
                position: relative;
                height: 170px;
                overflow: hidden;
                margin-top: 10px;
            }
            .balloon {
                position: absolute;
                font-size: 32px;
                animation: float-up 2.8s infinite ease-in-out;
            }
            .b1 { left: 8%; top: 90px; }
            .b2 { left: 22%; top: 50px; animation-delay: 0.4s; }
            .b3 { left: 36%; top: 80px; animation-delay: 0.8s; }
            .b4 { left: 52%; top: 35px; animation-delay: 1.1s; }
            .b5 { left: 66%; top: 78px; animation-delay: 0.6s; }
            .b6 { left: 82%; top: 48px; animation-delay: 1.5s; }
            </style>
            <div class="balloon-box">
                <div class="balloon b1">🎈</div>
                <div class="balloon b2">🎈</div>
                <div class="balloon b3">🎈</div>
                <div class="balloon b4">🎈</div>
                <div class="balloon b5">🎈</div>
                <div class="balloon b6">🎈</div>
            </div>
            """
            components.html(balloon_html, height=180)
        else:
            st.error("다시 한번 분수 크기를 비교해 볼까요? 🍕")
