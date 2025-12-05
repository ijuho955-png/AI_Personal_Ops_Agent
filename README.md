# AI Personal Ops Agent
### 내 PC 자동화 + 자동 보고서 생성 시스템
---
### 핵심 기능 FlowChart
1. 파일 감지
- 폴더 감시(watchdog)
- 새 파일 발견
- OCR/텍스트 추출
- LLM 요약
- summaries에 저장

2. 일정 분석(Optional)
- Google Calander API로 일정 읽기
- 오늘 한 일 자동 수집

3. 보고서 자동 생성
- 하루 요약 +  파일 요약 자동 결합
- 템플릿에 삽입
- PDF로 변환
- reports에 저장
- 이메일/노션 자동 업로드

4. 웹 UI
- 지금까지 생성된 요약/보고서 리스트 표시

---

### 폴더 구조
```
AI_Personal_Ops_Agent/
│
├── agent/
│   ├── watcher.py          # 폴더 감시 기능
│   ├── summarizer.py       # LLM 요약기
│   ├── reporter.py         # 일간/주간 보고서 생성
│   ├── scheduler.py        # 자동 스케줄링
│   ├── utils.py            # 공통 함수
│   └── config.py           # 설정값
│
├── data/
│   ├── raw/                # 감지된 원본 파일
│   ├── summaries/          # 요약 저장
│   └── reports/            # 자동 생성 리포트 저장
│
├── static/
│   └── template_report.md  # 보고서 템플릿
│
├── web/
│   ├── dashboard.html      # 보고서 Web UI
│   └── server.py           # FastAPI 웹 서버
│
├── main.py                 # 전체 실행 파일
├── requirements.txt
└── README.md
```
