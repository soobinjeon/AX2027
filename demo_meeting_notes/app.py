# app.py : AI 회의록 비서 (3단계 - 요약 + 결정 사항 + 할 일 표)
import json

import gradio as gr
from llm import ask_role

ROLE = """너는 회의록을 정리하는 비서야. 회의 메모를 읽고 아래 JSON 형식으로만 답해.
{"summary": "핵심 내용 3문장 요약",
 "decisions": ["결정된 사항"],
 "todos": [{"task": "할 일", "owner": "담당자", "due": "기한"}]}
규칙 : 메모에 없는 내용은 만들지 마. 담당자나 기한이 없으면 "미정"이라고 써.
기한은 메모에 적힌 표현 그대로 써.
JSON 외의 다른 말은 쓰지 마."""


def read_memo(memo, file):
    if file is None:                     # 파일이 없으면 입력한 글을 사용
        return memo
    try:
        return open(file, "r", encoding="utf-8").read()
    except UnicodeDecodeError:           # 예전 메모장으로 저장한 파일
        return open(file, "r", encoding="cp949").read()


def to_dict(answer):                     # LLM의 답변 글 → 딕셔너리
    start = answer.find("{")
    end = answer.rfind("}")
    return json.loads(answer[start:end + 1])


def make_minutes(memo, file):
    memo = read_memo(memo, file)
    if not memo.strip():
        return "회의 메모를 입력하거나 파일을 올려주세요.", "", []
    answer = ask_role(ROLE, memo)
    try:
        data = to_dict(answer)
    except ValueError:                   # JSON 형식이 깨졌을 때 → 답변 원문 표시
        return answer, "", []
    decisions = "\n".join("- " + d for d in data.get("decisions", []))
    todos = [[t.get("task", ""), t.get("owner", "미정"), t.get("due", "미정")]
             for t in data.get("todos", [])]
    return data.get("summary", ""), decisions, todos


app = gr.Interface(
    fn=make_minutes,
    inputs=[gr.Textbox(lines=12, label="회의 메모"),
            gr.File(label="메모 파일 (.txt)", file_types=[".txt"], type="filepath")],
    outputs=[gr.Textbox(lines=4, label="요약"),
             gr.Textbox(lines=4, label="결정 사항"),
             gr.Dataframe(headers=["할 일", "담당자", "기한"], label="할 일 목록")],
    title="AI 회의록 비서",
)
app.launch(inbrowser=True)
