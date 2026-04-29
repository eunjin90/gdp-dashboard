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



st.title("스트림릿 입력 위젯 연습")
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



st.title("설문조사 양식")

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
    st.success(f"제출 완료! {name}님 반갑습니다.")
    st.write(f"나이: {age}, if agree: st.write("동의하셨습니다!)")