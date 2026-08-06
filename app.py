import streamlit as st
from excel_helper import find_branch


# =========================
# إعداد الصفحة
# =========================

st.set_page_config(
    page_title="Eyewa Assistant",
    page_icon="🤖",
    layout="centered"
)


# =========================
# عنوان البرنامج
# =========================

st.title("🤖 Eyewa AI Assistant")

st.caption(
    "ابحث باسم الفرع، جزء من الاسم، أو اختصار "
)


# =========================
# مربع المحادثة
# =========================

question = st.chat_input(
    "اسأل عن أي فرع..."
)


# =========================
# معالجة السؤال
# =========================

if question:

    # رسالة المستخدم
    with st.chat_message("user"):

        st.write(question)


    # البحث عن الفرع
    branch = find_branch(question)


    # =========================
    # إذا لم نجد الفرع
    # =========================

    if branch is None:

        with st.chat_message("assistant"):

            st.error(
                "لم أتمكن من العثور على الفرع."
            )


    # =========================
    # إذا وجدنا الفرع
    # =========================

    else:

        q = question.lower().strip()


        # =========================
        # المستخدم يريد الاختصار
        # =========================

        if any(word in q for word in [
            "اختصار",
            "code",
            "rpt"
        ]):

            answer = f"""
### 🏬 {branch['name']}

📌 **Code:** {branch['code']}
"""


        # =========================
        # المستخدم يريد الهاتف
        # =========================

        elif any(word in q for word in [
            "رقم",
            "هاتف",
            "الهاتف",
            "جوال",
            "تلفون",
            "phone",
            "mobile",
            "اتصال"
        ]):

            answer = f"""
### 🏬 {branch['name']}

📞 **Phone:** {branch['phone']}
"""


        # =========================
        # المستخدم يريد المدينة
        # =========================

        elif any(word in q for word in [
            "مدينة",
            "المدينة",
            "city"
        ]):

            answer = f"""
### 🏬 {branch['name']}

📍 **City:** {branch['city']}
"""


        # =========================
        # المستخدم يريد الدولة
        # =========================

        elif any(word in q for word in [
            "دولة",
            "الدولة",
            "country"
        ]):

            answer = f"""
### 🏬 {branch['name']}

🌍 **Country:** {branch['country']}
"""


        # =========================
        # عرض جميع البيانات
        # =========================

        else:

            answer = f"""
### 🏬 {branch['name']}

📌 **Code:** {branch['code']}

📞 **Phone:** {branch['phone']}

📍 **City:** {branch['city']}

🌍 **Country:** {branch['country']}
"""


        # =========================
        # عرض الإجابة
        # =========================

        with st.chat_message("assistant"):

            st.markdown(answer)