import ollama

def ask_ai(question, branch):

    prompt = f"""
أنت مساعد داخلي لشركة Eyewa.

أجب فقط باستخدام البيانات التالية.

اسم الفرع:
{branch['name']}

اختصار الفرع:
{branch['code']}

رقم الهاتف:
{branch['phone']}

إذا سأل المستخدم عن الاختصار فأجب بالاختصار فقط.

إذا سأل عن رقم الهاتف فأجب برقم الهاتف فقط.

إذا سأل عن اسم الفرع فأجب باسم الفرع فقط.

إذا لم يكن السؤال متعلقًا بهذه البيانات فقل:
"لا أملك هذه المعلومة."

سؤال المستخدم:

{question}
"""

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]