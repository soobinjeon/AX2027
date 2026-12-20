# app.py : AI 회의록 비서 (2단계 - 파일 업로드 추가)
import gradio as gr
from llm import ask_role

ROLE = ("너는 회의록을 정리하는 비서야. "
        "회의 메모를 읽고 핵심 내용을 3문장으로 요약해. "
        "메모에 없는 내용은 만들지 마.")


def read_memo(memo, file):
    if file is None:                     # 파일이 없으면 입력한 글을 사용
        return memo
    try:
        return open(file, "r", encoding="utf-8").read()
    except UnicodeDecodeError:           # 예전 메모장으로 저장한 파일
        return open(file, "r", encoding="cp949").read()


def summarize(memo, file):
    memo = read_memo(memo, file)
    if not memo.strip():
        return "회의 메모를 입력하거나 파일을 올려주세요."
    return ask_role(ROLE, memo)


app = gr.Interface(
    fn=summarize,
    inputs=[gr.Textbox(lines=12, label="회의 메모"),
            gr.File(label="메모 파일 (.txt)", file_types=[".txt"], type="filepath")],
    outputs=gr.Textbox(lines=6, label="요약"),
    title="AI 회의록 비서",
)
app.launch(inbrowser=True)
