# 파이썬 개발 환경 구축
# pip install streamlit

# import streamlit as st 추가
import streamlit as st

st.title("Hello, streamlit World")

name = "Eunjin"
st.title(f"Hello, {name} ~~~~ Welcome to Stremlit World!!!")


# Write, Magic Command
import pandas as pd
df = pd.DataFrame({
    'A' : [1, 2, 3, 4],
    'B' : [10, 20, 30, 40]
})
# 매직 커맨드 발동!
df      # st.write(df)라고 안 써도 변수명만 적으면 나온다

# Text 출력
import time

text = st.title('텍스트가 변할 겁니다.')
time.sleep(2)
text.info('2초가 지났습니다.')

# 특정상황
# 성공 (Green) - 저장이 완료되었거나 작업이 끝났을 때
st.success("데이터가 성공적으로 저장되었습니다!")

# 정보 (Blue) - 사용자에게 안내 사항을 전달할 때
st.info("현재 입력하신 정보는 세션 상태에 임시 저장됩니다.")

# 경고 (Yellow) - 주의가 필요하거나 필수 입력값이 누락되었을 때
st.warning("이름 칸이 비어 있습니다. 확인해 주세요.")

# 오류 (Red) - 시스템 에러나 잘못된 접근이 발생했을 때
st.error("데이터베이스 연결에 실패했습니다.")



st.title("스트림릿 Input widgets")
# 글자 크기 : st.title(), st.header(), st.subheader(), st.write()

# 1. Button (클릭 여부)
st.button('eunjin')

# 1-1
if st.button('인사하기'):
    st.success("안녕하세요!")

# ========================================================================

# 2. Radio (단일 선택)
st.radio("당신의 성별은?", ["남성", "여성"])

# 2-1
genre = st.radio("좋아하는 장르를 고르세요", ['SF', '코미디', '로맨스'])
st.write(f"당신의 선택: {genre}")

# ========================================================================

# 3. Checkbox (체크여부)
st.checkbox("개인정보 수집에 동의합니다.")

# 3-1
agree = st.checkbox('동의하십니까?')
if agree: st.write("동의하셨습니다!")

# ========================================================================

# 4. Selectbox (드롭다운 단일 선택)
st.selectbox('좋아하는과일선택', ['banana', 'apple'])

# 4-1
option = st.selectbox('연락 수단을 선택하세요', ['Email', 'Mobile phone', 'Post'])
st.write(f"선택된 수단: {option}")

# ========================================================================

# 5. Multiselect (다중 선택 - 결과가 list로 나옴)
st.multiselect('좋아하는 색상을 모두 고르세요', ['Red', 'Green'])

# 5-1
colors = st.multiselect('좋아하는 색상을 모두 고르세요', ['Red', 'Green', 'Blue', 'Yellow'])
st.write(f"선택한 색상들: {colors}")

# ========================================================================

# 6. Slider (범위 선택)
st.slider('나이를 선택하세요', 1, 80, 37) # 시작, 끝, 기본값

age = st.slider('나이를 선택하세요', 0, 100, 25) # 시작, 끝, 기본값
st.write(f"당신은 {age}살입니다.")

# ========================================================================

# 7. Text Input (동작 없이 모양만)
st.text_input("이름을 입력하라")

# 7-1. Text Input (문자열 입력)
title = st.text_input('영화 제목을 입력하세요', '기생충')
st.write(f"입력한 제목: {title}")

# ========================================================================

# 8. Number Input (숫자 입력)
st.number_input('숫자를 입력하세요')

number = st.number_input('숫자를 입력하세요', min_value=0, max_value=10, value=5)
st.write(f"입력한 숫자: {number}")



st.title("Form")

# 1. with st.form(key='my_form'): 블록을 만든다
# 'my_form'은 이 폼의 고유 이름(key)
with st.form("my_form"):
    st.header("사용자 입력 폼")

    # 폼 안에 들어갈 입력 위젯들
    name = st.text_input("이름")
    age = st.number_input("나이", 1, 100)
    agree = st.checkbox("개인정보 수집에 동의합니다.")

# 2. st.form_submit_button 필수적으로 정의해야 함
    submitted = st.form_submit_button("제출")

if submitted:
    # 1. 이름과 나이를 한 줄에 보여줌
    st.write(f"이름: {name}, 나이: {age}")
    if agree:
        st.success("약관에 동의했습니다.")


# 1. 사이드바(sidebar)속성
st.sidebar.title("설정")

# 2. 사이드바에 입력 위젯들 넣기
# st.text_input 앞에 .sidebar를 붙이는 게 핵심입니다!
st.sidebar.text_input("이름을 입력하세요")

st.sidebar.slider("나이", 8, 120, 25)

st.sidebar.selectbox(
    "좋아하는 색상을 선택하세요", 
    ["빨강", "파랑", "초록", "노랑"]
)


# 1. @st.cache_data (기억하기 버튼)
# 이건 한마디로 "이미 해본 건 다시 안 하고 기억해둘래!"라는 뜻이에요.
# 문제점: 스트림릿은 버튼 하나만 눌러도 코드 처음부터 끝까지 다시 실행해요. 만약 3초가 걸리는 작업이 있다면, 버튼 누를 때마다 매번 3초를 기다려야 하죠.
# 해결책: 함수 위에 @st.cache_data를 붙이면, 스트림릿이 "아, 이 함수 결과는 내가 예전에 계산해서 알고 있어!"라며 3초를 기다리지 않고 바로 결과를 보여줍니다.
# 작성하신 코드의 오류: 이미지 예시처럼 st.title 같은 화면을 그리는 코드는 캐싱(기억)을 하면 안 돼요. 보통은 복잡한 수학 계산이나 파일 불러오기에만 씁니다.
def change_text():
    text = st.empty()
    text.title('텍스트가 변할 겁니다.')
    time.sleep(3)
    text.info('3초가 지났습니다')

change_text()

import matplotlib.pyplot as plt # 1. 그래프 그리는 도구(도화지) 가져오기
fig, ax = plt.subplots()         # 2. fig(도화지)와 ax(펜)를 준비하기
ax.barh([1, 2], [10, 20])       # 3. 펜(ax)으로 '가로 막대 그래프(barh)' 그리기
st.pyplot(fig)