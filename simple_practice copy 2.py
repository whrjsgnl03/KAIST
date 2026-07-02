from datetime import datetime

from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage

BASE_URL = "http://121.152.219.135:8000/v1"
STUDENT_ID = "1114"

@tool
def get_current_time():
    """현재 날짜와 시각을 반환한다. 시간 관련 질문에는 반드시 사용."""
    return datetime.now().astimezone().isoformat()

@tool
def calculate(expression):
    """수식을 정확하게 계산한다. 계산이 필요하면 암산하지 말고 반드시 사용. 예: '123123 * 412421'"""
    return str(eval(expression))

@tool
def write_file(filename, content):
    """텍스트 파일로 저장한다. filename 예: 'memo.txt'"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    return f"{filename}' 저장 완료 ({len(content)}자)"

tools = [get_current_time, calculate, write_file]

llm = ChatOpenAI(
    base_url=BASE_URL,
    api_key=STUDENT_ID,
    model="gemini-3.1-flash-lite",
    temperature=0.7,
)
llm_with_tools = llm.bind_tools(tools)

System_PROMPT = "너는 친절한 AI 비서야. 항상 반말로 대답해."
history = [
    SystemMessage(System_PROMPT),
]

print("=" * 50)
print("LangChain Chatbot")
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

    history.append(HumanMessage(user_input))
    ai_message = llm_with_tools.invoke(history)
    history.append(ai_message)

    while ai_message.tool_calls:
        for tool_call in ai_message.tool_calls:
            name = tool_call["name"]
            args = tool_call["args"]
            if name == "get_current_time":
                result = get_current_time.invoke(args)
            elif name == "calculate":
                result = calculate.invoke(args)
            else:
                result = write_file.invoke(args)
            history.append(ToolMessage(result, tool_call_id=tool_call["id"]))
        ai_message = llm_with_tools.invoke(history)
        history.append(ai_message)

    print(f"AI: {ai_message.content}")
    print() 