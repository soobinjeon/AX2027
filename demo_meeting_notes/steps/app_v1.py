# app.py : AI 회의록 비서 (1단계 - 회의 메모 요약)
import gradio as gr
from llm import ask_role

ROLE = ("너는 회의록을 정리하는 비서야. "
        "회의 메모를 읽고 핵심 내용을 3문장으로 요약해. "
        "메모에 없는 내용은 만들지 마.")


def summarize(memo):
    if not memo.strip():                 # 아무것도 입력하지 않았을 때
        return "회의 메모를 입력해주세요."
    return ask_role(ROLE, memo)          # 역할 + 메모 → LLM의 요약


app = gr.Interface(
    fn=summarize,
    inputs=gr.Textbox(lines=12, label="회의 메모"),
    outputs=gr.Textbox(lines=6, label="요약"),
    title="AI 회의록 비서",
)
app.launch(inbrowser=True)
