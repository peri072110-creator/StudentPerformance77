import streamlit as st
import requests

api_url = 'http://127.0.0.1:8000/predict'
st.title('PROGNOZ WRITING SCORE')
gender = st.selectbox('Пол',['Male','Female'])
race  = st.selectbox('Группа',['group A','group B','group C','group D', 'group E'])
parental = st.selectbox('Образование',  ["bachelor's degree", "high school", "master's degree",
                                         "some college", "some high school", "associate's degree"])
lunch = st.selectbox('Обед', ['standard', "free/reduced"])
test = st.selectbox('Тест', ['completed', "none"])
math_score = st.number_input('Баллы по математике:',  value=0)
reading_score = st.number_input('Баллы по  reading :',  value=0)


student_data ={
   "gender": gender,
   "race_ethnicity": race,
   "parental": parental,
   "lunch": lunch,
   "test": test,
   "math_score": math_score,
   "reading_score": reading_score
}

if st.button('Proverka'):
    try:
        answer = requests.post(api_url, json=student_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            price = result.get("predicted_price", None)
            st.success(f'Rezultat: {result.get("predicted_price")}')
            # st.json(result)
        else:
            st.error(f'Oshibka: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось подключиться к API')

