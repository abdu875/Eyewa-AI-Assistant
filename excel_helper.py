import pandas as pd
from rapidfuzz import fuzz
import re

# =========================
# قراءة ملف Excel
# =========================

df = pd.read_excel("branches.xlsx")

# تنظيف أسماء الأعمدة
df.columns = df.columns.astype(str).str.strip()

# تنظيف أسماء الفروع
df["Store name"] = df["Store name"].fillna("").astype(str).str.strip()

# =========================
# إنشاء قاعدة بيانات الفروع
# =========================

branches = []

for _, row in df.iterrows():

    name = str(row["Store name"]).strip()

    # تجاهل الصفوف بدون اسم فرع
    if not name:
        continue

    code = str(row.get("RPT", "")).strip()

    # منع ظهور nan
    if code.lower() == "nan":
        code = ""

    phone = row.get("Store Phone", "")
    city = row.get("City", "")
    country = row.get("Country", "")

    # =========================
    # الكلمات المفتاحية
    # =========================

    keywords = []

    # اسم الفرع بالكامل
    keywords.append(name.lower())

    # RPT
    if code:
        keywords.append(code.lower())

    # كل كلمة داخل اسم الفرع
    for word in name.lower().split():

        if len(word) > 2:
            keywords.append(word)

    # حذف الكلمات المكررة
    keywords = list(set(keywords))

    branches.append({
        "name": name,
        "code": code,
        "phone": phone,
        "city": city,
        "country": country,
        "keywords": keywords
    })


# =========================
# تنظيف سؤال المستخدم
# =========================

def extract_branch_name(question):

    question = str(question).lower().strip()

    words_to_remove = [
        "ما اختصار",
        "ما هو اختصار",
        "ماهو اختصار",
        "ايش اختصار",
        "وش اختصار",
        "اختصار",

        "ما رقم",
        "ايش رقم",
        "وش رقم",
        "رقم",

        "هاتف",
        "الهاتف",
        "تلفون",
        "جوال",

        "فرع",

        "phone",
        "mobile",
        "telephone",
        "code",
        "branch",

        "?",
        "؟"
    ]

    for word in words_to_remove:
        question = question.replace(word, " ")

    # إزالة المسافات الزائدة
    question = re.sub(r"\s+", " ", question)

    return question.strip()


# =========================
# البحث عن الفرع
# =========================

def find_branch(question):

    search = extract_branch_name(question)

    if not search:
        return None

    search_lower = search.lower()

    # =========================
    # أولاً:
    # البحث المباشر في RPT
    # =========================

    for branch in branches:

        if branch["code"]:

            if search_lower == branch["code"].lower():

                return branch

    # =========================
    # ثانياً:
    # البحث المباشر باسم الفرع
    # =========================

    for branch in branches:

        if search_lower == branch["name"].lower():

            return branch

    # =========================
    # ثالثاً:
    # البحث الذكي
    # =========================

    best_branch = None
    best_score = 0

    for branch in branches:

        for keyword in branch["keywords"]:

            score = fuzz.WRatio(
                search_lower,
                keyword
            )

            if score > best_score:

                best_score = score
                best_branch = branch

    # =========================
    # التأكد من قوة التطابق
    # =========================

    if best_score < 70:

        return None

    return best_branch