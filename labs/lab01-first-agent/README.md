# Lab 01 — 첫 번째 AI 에이전트 만들기

## 🎯 학습 목표
- AIAgent, AgentThread, AgentTool 기본 구성 요소 이해
- 에이전트 생성 및 실행 (단순 응답)
- AgentThread로 대화 컨텍스트 유지

---

## 개념 설명

```
에이전트 = LLM + 지침(Instructions) + 도구(Tools)

       입력(Input)
    ┌──────────────┐
    │ 시스템 이벤트  │
    │ 사용자 메시지  │──▶  [ 에이전트 (Agent) ]  ──▶  출력(Output)
    │ 에이전트 메시지 │         LLM
    └──────────────┘       지침(Instructions)
                           도구(Tools)
```

---

## 실습 파일
- `01_basic_agent.py` — 가장 기본적인 에이전트 생성
- `02_thread_agent.py` — AgentThread로 대화 유지
- `03_streaming_agent.py` — 스트리밍 응답

## 실행 방법

```bash
cd labs/lab01-first-agent
python 01_basic_agent.py
python 02_thread_agent.py
python 03_streaming_agent.py
```

---

## 핵심 코드 패턴

```python
# 1. 클라이언트 생성
from agent_framework.azure import AzureAIClient
client = AzureAIClient(endpoint=..., model_deployment_name=...)

# 2. 에이전트 생성
agent = client.as_agent(instructions="당신은 도움이 되는 AI 어시스턴트입니다.")

# 3. 실행
result = await agent.run("안녕하세요!")
print(result.text)

# 4. 스레드로 대화 유지
thread = agent.get_new_thread()
r1 = await agent.run("내 이름은 홍길동입니다.", thread=thread)
r2 = await agent.run("제 이름이 뭔지 기억하시나요?", thread=thread)  # 기억함!
```
