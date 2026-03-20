# Lab 10 — 권장 "Golden Path" 아키텍처

## 🎯 학습 목표
- MAF의 모든 핵심 개념을 통합한 실전 아키텍처 구현
- 핸드오프 + 도구 + 메모리 + 관찰가능성 조합
- 프로덕션 배포를 위한 Golden Path 이해

---

## Golden Path 아키텍처

```
사용자 채널 (Bot Service / Teams / Web)
         │
         ▼
  ┌──────────────────────────────────────────┐
  │          Azure AI Foundry                │
  │  ┌──────────┬───────────┬────────────┐  │
  │  │Built-in  │  Agents   │   Models   │  │
  │  │AI Tools  │           │ (GPT-4o)   │  │
  │  │File Search│          │            │  │
  │  │Code Interp│         │            │  │
  │  └──────────┴───────────┴────────────┘  │
  │              Observability               │
  └──────────────────────────────────────────┘
         │
         ▼
  ┌──────────────────────────────────────────┐
  │     Microsoft Agent Framework (MAF)      │
  │         Multi-agent Orchestrator         │
  │                                          │
  │  [분류자] → [기술지원] [결제지원]         │
  │           ↘ [에스컬레이션]               │
  └──────────────────────────────────────────┘
         │
         ▼
  BYO Resources
  ├── Cosmos DB (Thread 저장소)
  ├── Key Vault (시크릿 관리)
  ├── Azure AI Search (지식베이스)
  └── Azure Storage (파일)
         │
         ▼
  외부 통합
  ├── External APIs / MCP Servers
  ├── Fabric / SharePoint
  └── 3rd Party Agents (A2A)
```

---

## 실행 방법

```bash
cd labs/lab10-golden-path
python golden_path.py
```

---

## 🎉 HOL 완료!

모든 Lab을 마치셨습니다. 다음 단계를 추천합니다:

1. **aka.ms/AgentFramework** — 공식 문서 탐색
2. **aka.ms/AgentFramework/AIShow** — 심화 영상 시청
3. **azure.microsoft.com/products/ai-foundry** — Azure AI Foundry 프로덕션 배포
4. **github.com/microsoft/agent-framework** — 오픈소스 기여

---

## 프로덕션 배포 체크리스트

- [ ] Azure AI Foundry 표준 설정 완료
- [ ] Cosmos DB Thread 저장소 구성
- [ ] Key Vault 시크릿 관리 설정
- [ ] OpenTelemetry + Azure Monitor 연동
- [ ] Bot Service 채널 연결
- [ ] Private Endpoint 네트워크 격리
- [ ] RBAC 최소 권한 원칙 적용
- [ ] 콘텐츠 안전 필터 활성화
- [ ] 부하 테스트 및 성능 검증
- [ ] DR(재해복구) 계획 수립
