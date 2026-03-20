# Lab 05 — 동시(Concurrent) 오케스트레이션 패턴

## 🎯 학습 목표
- ConcurrentBuilder로 병렬 에이전트 실행 구성
- Initiator/Collector 에이전트 역할 이해
- 다양한 전문 관점에서의 독립적 분석 통합

---

## 패턴 다이어그램

```
               Input
                 │
                 ▼
         Initiator & Collector agent ──▶ Aggregated result
                 │
      ┌──────────┼──────────┐
      ▼          ▼          ▼
   Agent 1    Agent 2    Agent n
   (기술)     (비즈니스)   (보안)
  Intermediate Intermediate Intermediate
    result      result      result
```

---

## 순차 vs 동시 패턴 차이

| 구분 | 순차 (Sequential) | 동시 (Concurrent) |
|------|-----------------|-----------------|
| 실행 방식 | 하나씩 순서대로 | 동시에 병렬로 |
| 소요 시간 | N × 개별 시간 | 가장 느린 에이전트 시간 |
| 활용 | 파이프라인 처리 | 다양한 관점 수집 |

---

## 실행 방법

```bash
cd labs/lab05-concurrent
python concurrent_pattern.py
```

---

## 활용 사례
- 다중 관점 분석 (기술 + 비즈니스 + 보안)
- 앙상블 추론 (여러 에이전트의 의견 종합)
- 병렬 데이터 처리
- A/B 응답 비교
