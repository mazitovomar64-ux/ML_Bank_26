import streamlit as st
import requests

api_url = 'http://127.0.0.1:9000/predict'

st.title('Bank Project')


p_age = st.number_input('Возраст', min_value=0, max_value=100, value=20, step=5)
p_gender = st.selectbox('Пол', ['male', 'female'])
p_education = st.selectbox('Обучение', ['Associate','Bachelor', 'Doctorate', 'High School', 'Master'])
p_income = st.number_input('Доход', min_value=0, step=500)
pe_exp = st.number_input('Стаж', min_value=0, step=1)
p_home = st.selectbox('Жилье', ['OTHER', 'OWN', 'RENT', 'MORTGAGE'])
l_amnt = st.number_input('Запрашиваимое сумма кредита',  min_value=0, step=500)
l_intent = st.selectbox('Цель кредита', ['DEBTCONSOLIDATTION','EDUCATION', 'HOMEIMPROVEMENT', 'MEDICAL', 'PERSONAL', 'VENTURE'])
l_rate = st.number_input('Кредитнaя ставка', min_value=0.0)
l_income = st.number_input('Доход  и  кредит', min_value=0.0)
p_hist = st.number_input('История кредита', min_value=0)
c_score = st.number_input('Кредитный балл')
p_file = st.selectbox('Прошлый кредит', ['Yes', 'No'])


bank_data = {
    'person_age': p_age,
    'person_gender': p_gender,
    'person_education': p_education,
    'person_income': p_income,
    'person_emp_exp': pe_exp,
    'person_home_ownership': p_home,
    'loan_amnt': l_amnt,
    'loan_intent': l_intent,
    'loan_int_rate': l_rate,
    'loan_percent_income': l_income,
    'cb_person_cred_hist_length': p_hist,
    'credit_score': c_score,
    'previous_loan_defaults_on_file': p_file
}


if st.button('Предсказать'):
    try:
        answer = requests.post(api_url, json=bank_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f'Result: {result.get('Predict')}')
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось соединиться с API')
