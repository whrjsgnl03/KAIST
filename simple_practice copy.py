from openai import OpenAI

from datetime import datetime

import json

BASE_URL = "http://121.152.219.135:8000/v1"
STUDENT_ID = "1114"

client = OpenAI(
    base_url=BASE_URL,
    api_key=STUDENT_ID,
)

def get_current_time():
    now = datetime.now()
    return datetime.now().astimezone().isoformat()

def calculate(expression):
    return str(eval(expression))

def write_file(filename, content):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    return f"{filename}' 저장 완료 ({len(content)}자)"

TOOLS  = [{
    "type": "function",
    "function": {
        "name": "get_current_time",
        "description": "현재 날짜와 시각을 반환한다. 시간 관련 질문에는 반드시 사용.",
        "parameters": {
            "type": "object",
            "properties": {}}
        },
},
{
    "type": "function",
    "function": {
        "name": "calculate",
        "description": "수학 계산을 수행한다. 계산이 필요하면 암산하지 말고 반드시 사용.",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "예: '123123 *412421'"
                }
            },
            "required": ["expression"]
        }
    }
}, {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "텍스트 파일로 저장한다. 사용자가 파일로 저장/작성해 달라고 요청하면 반드시 사용.",
        "parameters": {
            "type": "object",
            "properties": {
                "filename": {
                    "type": "string",
                    "description": "예: 'memo.txt'"
                },
                "content": {
                    "type": "string",
                },
            },
            "required": ["filename", "content"]
        },
    },
}]

SYSTEM_PROMPT = "너는 친절한 AI 비서야. 항상 반말로 대답해."

history = [
    {"role": "system", "content": SYSTEM_PROMPT},
]

print("=" * 50)
print("   Gemini Chatbot")
print(" 'quit' 입력 시 종료")
print("=" * 50)
print()

while True:
    user_input = input("나: ").strip()
    if not user_input:
        continue
    if user_input.lower() in ("quit", "exit", "종료"):
        print("챗봇과의 대화를 종료합니다.")
        break
        
    history.append({"role": "user", "content": user_input})
    
    # API 요청
    response = client.chat.completions.create(
        model="gemini-3.1-flash-lite",
        messages=history,
        max_tokens=1024,
        temperature=0.7,
        tools=TOOLS,
    )

    while response.choices[0].message.tool_calls:
        msg=response.choices[0].message
        history.append(msg.model_dump(exclude_none=True))
        for tool_call in msg.tool_calls:
            name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)
            if name == "calculate":
                result = calculate(args["expression"])
            elif name == "write_file":
                result = write_file(args["filename"], args["content"])
            else:
                result = get_current_time()
            history.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result,
        })
        
        # API에 도구 응답을 포함하여 다시 요청
        response = client.chat.completions.create(
            model="gemini-3.1-flash-lite",
            messages=history,
            max_tokens=1024,
            temperature=0.7,
            tools=TOOLS,
        )
    
    # [수정] 아래 줄들이 while문 내부(들여쓰기 포함)로 들어와야 합니다.
    reply = response.choices[0].message.content
    history.append({"role": "assistant", "content": reply})

    print(f"AI: {reply}")
    print()