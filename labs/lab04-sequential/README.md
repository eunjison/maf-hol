# Lab 04 — 순차(Sequential) 오케스트레이션 패턴

## 🎯 학습 목표
- SequentialBuilder로 에이전트 파이프라인 구성
- 각 에이전트가 이전 에이전트의 출력을 입력으로 받는 흐름 이해
- 단계별 전문화된 변환 파이프라인 설계

---

## 패턴 다이어그램

```
입력(Input)
    │
    ▼
┌─────────┐     ┌─────────┐     ┌─────────┐     결과(Result)
│ Agent 1 │ ──▶ │ Agent 2 │ ──▶ │ Agent n │ ──▶
│  작가   │     │  검토자  │     │  번역자  │
└─────────┘     └─────────┘     └─────────┘
    Model,           Model,           Model,
  knowledge,       knowledge,       knowledge,
   and tools        and tools        and tools

               [Common state]
```

---

## 활용 사례
- 문서 작성 → 검토 → 번역 파이프라인
- 데이터 수집 → 분석 → 보고서 생성
- 코드 생성 → 테스트 → 문서화

---

## 실행 방법

```bash
cd labs/lab04-sequential
python sequential_pattern.py
```

---

## 핵심 코드

```python
from agent_framework.orchestrations import SequentialBuilder

workflow = (
    SequentialBuilder()
    .add(writer_agent)   # 1단계
    .add(reviewer_agent) # 2단계
    .add(translator_agent) # 3단계
    .build()
)

result = await workflow.run("마케팅 문구를 작성해주세요")
```
