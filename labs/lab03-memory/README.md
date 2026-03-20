# Lab 03 — 메모리(Memory) 및 대화 상태 관리

## 🎯 학습 목표
- 단기 메모리(Short-term): 세션 내 대화 유지
- 장기 메모리(Long-term): 벡터 DB를 통한 영구 저장
- AgentThread로 여러 턴의 대화 컨텍스트 유지

---

## 메모리 아키텍처

```
Thread (여행 계획)
│
├─ Run 1 ──▶ ① TripAdvisor API로 호텔 검색
│             ② Create message
│             ──▶ Memory: "Trip to New York" 저장
│
└─ Run 2 ──▶ ① SharePoint로 출장 정책 조회
              ② Create message
              ──▶ Memory: "Daily meal allowance $75" 저장
```

---

## 실행 방법

```bash
cd labs/lab03-memory
python memory_demo.py
```
