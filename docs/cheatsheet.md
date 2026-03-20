# 오케스트레이션 패턴 치트시트 (Cheat Sheet)

## 6가지 패턴 한눈에 비교

| 패턴 | 실행 방식 | 결정 주체 | 최적 상황 | 빌더 |
|------|---------|---------|---------|------|
| **순차 (Sequential)** | A→B→C 순서 | 사전 정의 | 파이프라인 처리 | `SequentialBuilder` |
| **동시 (Concurrent)** | A∥B∥C 병렬 | 사전 정의 | 다관점 분석 | `ConcurrentBuilder` |
| **핸드오프 (Handoff)** | 상황 따라 위임 | 현재 에이전트 | 라우팅/전문화 | `HandoffBuilder` |
| **그룹 채팅 (Group Chat)** | 공유 스레드 토론 | Group Manager | 합의/의사결정 | `GroupChatBuilder` |
| **Magentic** | 목표 기반 동적 | Manager Agent | 복잡한 오픈엔드 | `MagenticBuilder` |
| **워크플로우 (Workflow)** | 그래프 기반 | 비즈니스 로직 | 정형화 프로세스 | `WorkflowBuilder` |

---

## 패턴 선택 가이드

```
작업의 성격은?
│
├── 단계가 명확하게 정해져 있다
│   └── 순차 패턴 (Sequential)
│
├── 여러 전문가 의견이 동시에 필요하다
│   └── 동시 패턴 (Concurrent)
│
├── 누가 처리할지 미리 모른다
│   └── 핸드오프 패턴 (Handoff)
│
├── 여러 에이전트가 토론으로 합의해야 한다
│   └── 그룹 채팅 패턴 (Group Chat)
│
├── 목표만 있고 방법은 유연하다
│   └── Magentic 패턴
│
└── 규정 준수가 중요하고 절차가 정형화되어 있다
    └── 워크플로우 패턴 (Workflow Process)
```

---

## 코드 패턴 빠른 참조

```python
# 순차 (Sequential)
from agent_framework.orchestrations import SequentialBuilder
workflow = SequentialBuilder().add(agent_a).add(agent_b).add(agent_c).build()

# 동시 (Concurrent)
from agent_framework.orchestrations import ConcurrentBuilder
workflow = ConcurrentBuilder().add(tech).add(biz).add(sec).build()

# 핸드오프 (Handoff)
from agent_framework.orchestrations import HandoffBuilder
workflow = HandoffBuilder().add(general).add(tech).add(billing).set_start(general).build()

# 그룹 채팅 (Group Chat)
from agent_framework.orchestrations import GroupChatBuilder
workflow = GroupChatBuilder().add_participant(dev).add_participant(pm).set_max_rounds(6).build()

# Magentic
from agent_framework.orchestrations import MagenticBuilder
workflow = MagenticBuilder().set_manager(manager).add_agent(researcher).add_agent(writer).build()

# 공통 실행 방법
result = await workflow.run("작업 또는 목표 설명")
print(result.text)
```

---

## 엔터프라이즈 핵심 체크리스트

```
✅ 인증:   DefaultAzureCredential (API Key 절대 금지)
✅ 추적:   OpenTelemetry → Azure Monitor
✅ 보안:   콘텐츠 필터, Entra ID RBAC
✅ 승인:   중요 도구에 Human-in-the-loop
✅ 메모리: AgentThread (단기) + 벡터DB (장기)
✅ 배포:   ACA/AKS + Private Endpoint
✅ 거버넌스: 감사 로그, 컴플라이언스
```

---

## 참고 링크

- 공식 문서: https://learn.microsoft.com/agent-framework
- GitHub: https://github.com/microsoft/agent-framework
- PyPI: https://pypi.org/project/agent-framework
- Azure AI Foundry: https://ai.azure.com
