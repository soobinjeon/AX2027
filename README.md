# AX 프로젝트 실전 1 : AI 코딩 에이전트와 LLM 모델 API를 활용한 AI 서비스 개발

대구가톨릭대학교 'AX 프로젝트 실전 1' 수업 자료 (Software&System Lab.)

- 목표 : 학부 LLM 서버의 API 키를 발급받고, AI 코딩 에이전트(Claude Code)에게 요청하여 하루 안에 나만의 AI 프로그램 완성
- 방식 : 설명 → 공통 실습 → 개인 프로젝트 → 중간점검 (발표, 제출물 없음)
- 화면 : 자유 → Gradio(웹 화면), 콘솔(터미널) 프로그램 등 원하는 방식으로 선택
- LLM : 학부 LLM 서버 `Qwen/Qwen3.8-Flash-Next-FP8` (기본)

## 다운로드

아래 링크를 클릭하면 바로 내려받기 시작

| 자료 | 다운로드 |
| --- | --- |
| 강의자료 (pptx) | [**강의자료 다운로드**](https://github.com/soobinjeon/AX2027/raw/main/AX%20%ED%94%84%EB%A1%9C%EC%A0%9D%ED%8A%B8%20%EC%8B%A4%EC%A0%841_AI%20%EC%BD%94%EB%94%A9%20%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8%EC%99%80%20LLM%20%EB%AA%A8%EB%8D%B8%20API.pptx) |
| 스타터 키트 (zip) | [**스타터 키트 다운로드**](https://github.com/soobinjeon/AX2027/raw/main/starter_kit.zip) |
| 전체 자료 (zip) | [**전체 다운로드**](https://github.com/soobinjeon/AX2027/archive/refs/heads/main.zip) → 공통 실습 코드까지 모두 포함 |

## 프로젝트 공유

수강생 프로젝트 공유를 위해 GitHub 주소를 수집하는 설문

→ [**프로젝트 GitHub 주소 제출하기**](https://forms.gle/WypPMr8N7EdC4asK9)

## 구성

| 파일 / 폴더 | 내용 |
| --- | --- |
| `AX 프로젝트 실전1_AI 코딩 에이전트와 LLM 모델 API.pptx` | 강의자료 |
| `starter_kit.zip` | 실습용 스타터 키트 (압축 파일) → 수업 시간에 내려받아 사용 |
| `starter_kit/` | 스타터 키트의 내용 (압축을 풀면 나오는 파일) |
| `demo_meeting_notes/` | 공통 실습 'AI 회의록 비서' 완성 코드 |

### starter_kit

| 파일 | 역할 |
| --- | --- |
| `CLAUDE.md` | Claude가 가장 먼저 읽는 규칙 (서버 주소, 모델 이름 등) |
| `llm.py` | 학부 LLM 서버와 대화하는 함수 → 수정하지 않음 |
| `check.py` | 서버 연결 테스트 |
| `models.py` | 사용할 수 있는 모델 목록 조회 |
| `.env.example` | API 키를 넣는 파일의 견본 |
| `requirements.txt` | 필요한 라이브러리 목록 |
| `기획서.md` | 프로젝트 기획서 양식 |
| `sample_meeting.txt` | 공통 실습에서 사용하는 회의 메모 |

### demo_meeting_notes

| 파일 | 역할 |
| --- | --- |
| `app.py` | 완성 코드 (3단계 : 요약 + 결정 사항 + 할 일 표) |
| `steps/app_v1.py` | 1단계 : 회의 메모 요약 |
| `steps/app_v2.py` | 2단계 : txt 파일 올리기 추가 |
| `sample_meeting.txt` | 실습용 회의 메모 |
| `기획서.md` | 기획서 작성 예시 |

## 실습 준비

1. `starter_kit.zip`을 내려받아 압축 풀기 → 폴더 이름을 내 프로젝트 이름으로 변경 (영어 권장)
2. 라이브러리 설치

   ```
   pip install -r requirements.txt
   ```

3. `.env.example`을 복사해 `.env` 파일을 만들고 발급받은 키 넣기

   ```
   QWEN_API_KEY=발급받은_키
   ```

4. 연결 테스트 → '연결 성공! 준비 완료'가 나오면 준비 끝

   ```
   python check.py
   ```

5. 사용할 수 있는 모델 확인 (선택) → '지금 사용 중' 표시가 있는 모델이 `llm.py`의 기본 모델

   ```
   python models.py
   ```

6. Claude Code에서 프로젝트 폴더를 열고 요청 시작

## 공통 실습 완성 코드 실행

`demo_meeting_notes` 폴더에서 위 2~4번을 똑같이 진행한 뒤 실행

```
python app.py
```

→ 브라우저에 화면이 열리면 `sample_meeting.txt`의 내용을 붙여넣고 Submit

## 주의

- API 키는 각자 발급받아 혼자만 사용 → `.env` 파일은 다른 사람에게 주거나 인터넷에 올리지 않기
- 키를 Claude 채팅창이나 코드에 직접 적지 않기 → `.env` 파일에만 저장
- `llm.py`의 서버 주소는 수정하지 않기
- 모델을 바꿀 때는 `python models.py` 목록의 이름을 그대로 복사해서 `llm.py`의 `MODEL`만 수정 → 등록되지 않은 모델 이름으로 요청이 반복되면 키가 자동으로 정지됨
- 여러 명이 함께 쓰는 공용 서버 → 반복문으로 많은 요청을 한꺼번에 보내지 않기
