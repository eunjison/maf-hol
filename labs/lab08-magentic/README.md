# Lab 08 — Magentic 오케스트레이션 패턴

## 🎯 학습 목표
- MagenticBuilder로 목표 기반 에이전트 시스템 구성
- Manager Agent가 Task Ledger를 구성하고 개선하는 방식 이해
- Evaluate Goal Loop(목표 달성 여부 평가 루프) 동작 원리

---

## 패턴 다이어그램

```
Input ──▶ Task and progress ledger ──▶ Human participant
               │
          Manager agent
               │
    Evaluate goal loop ──▶ Task complete? ──Yes──▶ Result
               │                   │No
          Invoke agents             │
               │                   ◀──────────────┘
    ┌──────────┼──────────┐
    ▼          ▼          ▼
 Agent 1    Agent 2    Agent n
 Model &   Model,      Model
 knowledge knowledge,   and
           and tools   tools
                  │
            External systems
```

---

## Magentic vs 다른 패턴 차이

| 구분 | Magentic | 순차 | 그룹채팅 |
|------|---------|------|---------|
| 계획 수립 | 동적 (LLM이 결정) | 정적 (미리 정의) | 없음 |
| 목표 달성 평가 | ✅ 루프로 확인 | ❌ 고정 단계 | ❌ 라운드 수 |
| 최적 상황 | 오픈엔드 복잡 작업 | 정형화된 파이프라인 | 토론·합의 |

---

## 실행 방법

```bash
cd labs/lab08-magentic
python magentic_pattern.py
```

---

## 활용 사례
- Deep Research 보고서 자동 작성
- 복잡한 소프트웨어 프로젝트 계획 수립
- 비정형적 비즈니스 문제 해결
- 다단계 데이터 분석 및 인사이트 도출

---

## 주의사항
- `max_iterations` 설정으로 무한 루프 방지
- 복잡한 목표일수록 더 많은 반복이 필요
- LLM 비용이 다른 패턴보다 높을 수 있음
