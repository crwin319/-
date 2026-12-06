import streamlit as st

st.title("소비습관 조언")

# 입력 안내 문구 및 텍스트 입력 상자 생성
st.write("이번 달의 지출 내역을 모두 입력해 주세요.")
expense_input = st.text_input("지출 내역", placeholder="예: 15000, 42000, 80000")

# 버튼 클릭 시 지출 합계 계산 및 코멘트 출력
if st.button("합계 계산"):
    try:
        # 콤마로 구분된 문자열을 숫자로 변환해 합산
        numbers = [float(x.strip()) for x in expense_input.split(",") if x.strip()]
        total = sum(numbers)

        # 전체 합계 출력
        st.write(f"총 지출 합계: {total:,.0f}원")

        # 총합 구간에 따른 소비습관 코멘트 출력
        if total < 300000:
            st.write("많이 아꼈네요! 아낀 돈은 저축해 볼까요?")
        elif total < 500000:
            st.write("적당히 소비했네요. 좋은 소비습관을 가졌습니다.")
        else:
            st.write("과소비를 했어요. 다음 달에는 굶읍시다.")
    except ValueError:
        # 숫자가 아닌 값이 포함된 경우 안내
        st.write("숫자와 콤마(,)만 사용해 올바르게 입력해 주세요.")