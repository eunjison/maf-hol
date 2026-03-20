# Lab 02 — 도구(Tools) 추가: 에이전트에게 능력 부여

## 🎯 학습 목표
- 함수(Function)를 도구로 등록
- LLM이 어떤 도구를 언제 호출하는지 이해
- 다중 도구 조합
- MCP 서버 연결 개념 이해

---

## 개념 설명

```
도구 없음:  사용자 → 에이전트 → LLM → 텍스트 응답
도구 있음:  사용자 → 에이전트 → LLM → 도구 호출 → 결과 → LLM → 응답
```

에이전트가 **실제 세계와 상호작용**하려면 도구가 필요합니다.
- 날씨 정보 조회 → 날씨 API 도구
- 데이터베이스 검색 → DB 쿼리 도구
- 이메일 발송 → 이메일 도구

---

## 실습 파일
- `01_function_tool.py` — 파이썬 함수를 도구로 등록
- `02_multi_tools.py` — 여러 도구 조합
- `03_approval_tool.py` — 사람 승인(Human Approval) 필요한 도구

## 실행 방법

```bash
cd labs/lab02-tools
python 01_function_tool.py
python 02_multi_tools.py
python 03_approval_tool.py
```
