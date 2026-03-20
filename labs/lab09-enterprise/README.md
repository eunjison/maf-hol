# Lab 09 — 엔터프라이즈 준비 기반 (Enterprise-Ready Foundations)

## 🎯 학습 목표
- OpenTelemetry로 에이전트 동작 추적 및 모니터링
- 콘텐츠 정책 훅(Hook) 구현
- Azure Entra ID 기반 보안 인증
- 사람 승인 흐름(Human Approval Flow) 설계

---

## 핵심 구성 요소

```
엔터프라이즈 에이전트
    ├── 관찰가능성 (Observability)
    │   ├── OpenTelemetry 추적
    │   ├── 로깅 (Logging)
    │   └── 메트릭 수집
    │
    ├── 보안 (Security)
    │   ├── Azure Entra ID 인증
    │   ├── 콘텐츠 필터
    │   └── 정책 적용
    │
    └── 거버넌스 (Governance)
        ├── 사람 승인 흐름
        ├── 감사 로그
        └── 컴플라이언스
```

---

## 실행 방법

```bash
cd labs/lab09-enterprise
python enterprise_ready.py
```

---

## 체크리스트 (프로덕션 배포 전)

- [ ] `DefaultAzureCredential` 사용 (API Key 하드코딩 ❌)
- [ ] OpenTelemetry 설정 및 Azure Monitor 연동
- [ ] 콘텐츠 필터 활성화
- [ ] 중요 도구에 Human Approval 적용
- [ ] 감사 로그 활성화
- [ ] Private Endpoint 구성 (네트워크 격리)
- [ ] RBAC 역할 최소 권한 원칙 적용
