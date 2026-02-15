import streamlit as st
import random

if 'target_number' not in st.session_state:
    st.session_state.target_number = None
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.min_range = 1
    st.session_state.max_range = 100
    st.session_state.message = ""

st.sidebar.title("Меню")
st.sidebar.subheader("Тандоо")

menu_option = st.sidebar.radio(
    "",
    ["Полиндром", "Калькулятор", "таблица", "Оюн"],
    index=0
)

st.title("Кош келдиңиз!")

if menu_option == "Полиндром":
    st.write("Cөз жаз")
    word = st.text_input("", key="palindrome_input", placeholder="Press Enter to apply")

    if st.button("Текшерүү"):
        if word:
            cleaned = ''.join(c.lower() for c in word if c.isalnum())

            if cleaned == cleaned[::-1]:
                st.success(f"✅ Палиндром")
            else:
                st.error(f"❌ Палиндром эмес")

elif menu_option == "Калькулятор":
    col1, col2 = st.columns(2)

    with col1:
        st.write("Биринчи сан:")
        num1 = st.number_input("", value=0, key="calc_num1")

    with col2:
        st.write("Экинчи сан:")
        num2 = st.number_input("", value=0, key="calc_num2")

    st.write("Тандоо")
    operation = st.selectbox("", ["/", "*", "+", "-"], key="operation")

    if st.button("Жообу"):
        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            if num2 != 0:
                result = num1 / num2
        else:
            st.error("Нөлгө бөлүүгө болбойт!")
            result = None

            if result is not None:
                st.success(f"{num1} {operation} {num2} = {result}")

elif menu_option == "таблица":
    st.write("Сан жаз:")
    number = st.number_input("", min_value=1, max_value=100, key="table_num")

    if st.button("Жообу"):
        st.write("")
        for i in range(1, 11):
            result = number * i
            st.success(f"{i} * {number} = {result}")


if menu_option == "Оюн":
    col1, col2 = st.columns(2)

    with col1:
        st.write("От какого числа:")
        min_val = st.number_input("", min_value=1, value=st.session_state.min_range, key="min_input")
        if min_val != st.session_state.min_range:
            st.session_state.min_range = int(min_val)
            st.session_state.target_number = None

    with col2:
        st.write("До какого числа:")
        max_val = st.number_input("", min_value=2, value=st.session_state.max_range, key="max_input")
        if max_val != st.session_state.max_range:
            st.session_state.max_range = int(max_val)
            st.session_state.target_number = None

    if st.session_state.target_number is None or st.session_state.game_over:
        if st.session_state.game_over:
            st.write(st.session_state.message)
        st.session_state.target_number = random.randint(st.session_state.min_range, st.session_state.max_range)
        if st.session_state.game_over:
            st.session_state.game_over = False
            st.session_state.attempts = 0
            st.session_state.message = ""

    if st.session_state.message and not st.session_state.game_over:
        st.write(st.session_state.message)

    st.write("Твой ответ:")
    user_guess = st.number_input("",
                                 min_value=st.session_state.min_range,
                                 max_value=st.session_state.max_range,
                                 key="user_guess",
                                 value=st.session_state.min_range)

    guess_key = f"guess_{user_guess}"
    if user_guess == st.session_state.target_number:
        st.session_state.game_over = True
        st.success(
            f"✅ Правильно! Ты угадал число {st.session_state.target_number} за {st.session_state.attempts} попыток." )
        st.session_state.message = f"Я загадал число! Попробуй угадать 🤔😡"
    elif user_guess < st.session_state.target_number:
        st.warning( f"⬆️ Слишком мало! Попробуй больше." )
        st.session_state.message = f"Я загадал число! Попробуй угадать 🤔😡"
    else:
        st.warning( f"⬇️ Слишком много! Попробуй меньше." )
        st.session_state.message = f"Я       загадал число! Попробуй угадать 🤔😡"
