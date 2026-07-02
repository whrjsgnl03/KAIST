from openai import OpenAI

BASE_URL = "http://121.152.219.135:8000/v1"
STUDENT_ID = "1114"

client = OpenAI(
    base_url=BASE_URL,
    api_key=STUDENT_ID,
)

# 숨은 특수문자가 없는 완전하게 깨끗한 상태의 요청입니다.
response = client.chat.completions.create(
    model="gemini-3.1-flash-lite",
    messages=[
        {"role": "user", "content": "안녕 너는 누구야?"}
    ],
    max_tokens=1024,
    temperature=0.7
)

print(response.choices[0].message.content)