# Lab 06 — 핸드오프(Handoff) 오케스트레이션 패턴

## 🎯 학습 목표
- HandoffBuilder로 동적 위임 시스템 구성
- 에이전트가 스스로 핸드오프 결정하는 방식 이해
- 고객 지원 라우팅 시나리오 구현

---

## 패턴 다이어그램

```
              Input
                │
    Model &     │
    general ──▶ Agent 1 ──▶ Result (직접 해결)
   knowledge         │
                     │ (핸드오프 결정)
              ┌──────┴──────┐
              ▼             ▼
           Agent 2       Agent 3
           Model &       Model,
          knowledge    knowledge,
                        and tools
              │             │
           Result         Result
                         │
                  Customer support
                     employee
                         │
                       Result
```

---

## 핸드오프 vs 그룹 채팅 차이

| 구분 | 핸드오프 | 그룹 채팅 |
|------|--------|---------|
| 공유 맥락 | 위임 시 일부 전달 | 모두 공유 |
| 진행 결정자 | 현재 에이전트 | Group Chat Manager |
| 동시 활성 에이전트 | 1개 | 여러 개 |
| 최적 사례 | 라우팅/전문화 | 토론/합의 |

---

## 실행 방법

```bash
cd labs/lab06-handoff
python handoff_pattern.py
```

---

## 활용 사례
- 고객 지원 라우팅 (일반→기술→결제→에스컬레이션)
- 의료 트리아지 (접수→진료과 배정→전문의)
- HR 문의 처리 (일반→급여→복지→법무)
