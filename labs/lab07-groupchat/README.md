# Lab 07 — 그룹 채팅(Group Chat) 오케스트레이션 패턴

## 🎯 학습 목표
- GroupChatBuilder로 토론형 멀티 에이전트 구성
- Group Chat Manager가 발언 순서를 조율하는 방식 이해
- 공유 대화 스레드(Accumulating Chat Thread) 동작 원리

---

## 패턴 다이어그램

```
               Input
                 │
                 ▼
  Model ──▶ Group Chat Manager
                 │
     ┌───────────┼───────────┐
     ▼           ▼           ▼
  Agent 1     Agent 2     Agent n
  Model &     Model &     Model &
 knowledge   knowledge   knowledge
     │           │
     └───────────┘
    Chat output from agents
             │
             ▼
    Accumulating chat thread ◀── New group instructions
             │                   based on accumulated context
             ▼
          Result
```

---

## 그룹 채팅 vs 다른 패턴 차이

| 구분 | 그룹 채팅 | 순차 | 핸드오프 |
|------|---------|------|---------|
| 누가 진행? | Group Chat Manager | 미리 정의된 순서 | 현재 에이전트 판단 |
| 공유 맥락? | ✅ 모두 공유 | ❌ 이전→다음만 | ❌ 위임 시 일부 공유 |
| 최적 상황 | 토론, 합의 도출 | 파이프라인 처리 | 라우팅, 전문화 |

---

## 실행 방법

```bash
cd labs/lab07-groupchat
python groupchat_pattern.py
```

---

## 활용 사례
- 아키텍처 설계 리뷰 (개발자 + PM + 보안전문가)
- 코드 리뷰 (작성자 + 보안검토 + 성능검토)
- 투자 의사결정 (리스크 + 수익 + 시장 분석)
- 법률 문서 검토 (계약 + 컴플라이언스 + 리스크)
