# 🤖 Microsoft Agent Framework (MAF) Hands-On Lab

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/YOUR_USERNAME/maf-hol?quickstart=1)

> **대상:** Azure 개발자, AI 솔루션 아키텍트, 기술 의사결정자  
> **수준:** 중급  
> **소요 시간:** 약 3 ~ 4시간 (Lab별 20 ~ 30분)  
> **언어:** Python 3.11  
> **MAF 버전:** 1.0.0 RC4

---

## 🚀 빠른 시작 (Codespaces 권장)

별도 설치 없이 **GitHub Codespaces**에서 바로 시작하세요!

1. 위 **"Open in GitHub Codespaces"** 버튼 클릭
2. Codespace가 자동으로 환경을 구성합니다 (~2분)
3. `.env` 파일에 Azure AI Foundry 정보 입력
4. `az login --use-device-code` 로 Azure 인증
5. Lab 00부터 시작!

---

## 📚 Lab 구성

| Lab | 주제 | 핵심 개념 | 소요 시간 |
|-----|------|---------|---------|
| [Lab 00](labs/lab00-setup/) | 환경 설정 | Azure AI Foundry, .env 설정 | 15분 |
| [Lab 01](labs/lab01-first-agent/) | 첫 번째 에이전트 | AIAgent, AgentThread, 스트리밍 | 20분 |
| [Lab 02](labs/lab02-tools/) | 도구(Tools) | 함수 도구, Human Approval | 25분 |
| [Lab 03](labs/lab03-memory/) | 메모리 | 단기/장기 메모리, 멀티 세션 | 20분 |
| [Lab 04](labs/lab04-sequential/) | 순차 패턴 | SequentialBuilder, 파이프라인 | 20분 |
| [Lab 05](labs/lab05-concurrent/) | 동시 패턴 | ConcurrentBuilder, 병렬 처리 | 20분 |
| [Lab 06](labs/lab06-handoff/) | 핸드오프 패턴 | HandoffBuilder, 동적 위임 | 25분 |
| [Lab 07](labs/lab07-groupchat/) | 그룹 채팅 패턴 | GroupChatBuilder, 토론 | 25분 |
| [Lab 08](labs/lab08-magentic/) | Magentic 패턴 | MagenticBuilder, 목표 기반 | 30분 |
| [Lab 09](labs/lab09-enterprise/) | 엔터프라이즈 | OpenTelemetry, 보안, 거버넌스 | 20분 |
| [Lab 10](labs/lab10-golden-path/) | Golden Path | 종합 실전 아키텍처 | 30분 |

---

## 🏗️ MAF 핵심 개념

```
에이전트 (Agent)
    ├── LLM (Azure OpenAI, GPT-4o 등)
    ├── 지침 (Instructions)
    └── 도구 (Tools: 함수, API, MCP 서버)

멀티 에이전트 오케스트레이션 패턴
    ├── 순차 (Sequential): A → B → C
    ├── 동시 (Concurrent): A ∥ B ∥ C
    ├── 핸드오프 (Handoff): 상황 따라 위임
    ├── 그룹 채팅 (Group Chat): 토론으로 합의
    └── Magentic: 목표 기반 동적 조율
```

---

## 📦 기술 스택

| 구성 요소 | 기술 |
|---------|------|
| AI 프레임워크 | [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) v1.0 RC |
| AI 플랫폼 | [Azure AI Foundry](https://ai.azure.com) |
| 언어 모델 | GPT-4o (Azure OpenAI) |
| 인증 | Azure Managed Identity / DefaultAzureCredential |
| 관찰가능성 | OpenTelemetry |
| 개발 환경 | GitHub Codespaces (Python 3.11) |

---

## 🔧 로컬 설치 (Codespaces 대신)

```bash
# 저장소 클론
git clone https://github.com/YOUR_USERNAME/maf-hol.git
cd maf-hol

# Python 가상환경 생성
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt

# .env 설정
cp .env.example .env
# .env 파일을 열어 Azure AI Foundry 정보 입력

# Azure 로그인
az login
```

---

## 📋 사전 요구사항

- Azure 구독 ([무료 생성](https://azure.microsoft.com/free/))
- Azure AI Foundry 프로젝트 및 GPT-4o 모델 배포
- GitHub 계정 (Codespaces 사용 시)

---

## 📖 참고 자료

| 리소스 | 링크 |
|--------|------|
| MAF 공식 문서 | [learn.microsoft.com/agent-framework](https://learn.microsoft.com/agent-framework) |
| MAF GitHub | [github.com/microsoft/agent-framework](https://github.com/microsoft/agent-framework) |
| Azure AI Foundry | [ai.azure.com](https://ai.azure.com) |
| MAF PyPI | [pypi.org/project/agent-framework](https://pypi.org/project/agent-framework) |
| RC 발표 블로그 | [aka.ms/AgentFramework/PuPr](https://devblogs.microsoft.com/foundry/microsoft-agent-framework-reaches-release-candidate/) |
| AI Agents 강의 | [aka.ms/AgentFramework/AIShow](https://aka.ms/AgentFramework/AIShow) |

---

## 🗺️ 학습 경로

```
[Lab 00] 환경 설정
    │
    ▼
[Lab 01] 첫 번째 에이전트 ──▶ [Lab 02] 도구 ──▶ [Lab 03] 메모리
                                                      │
    ┌──────────────────────────────────────────────────┘
    │
    ▼ 오케스트레이션 패턴
[Lab 04] 순차
[Lab 05] 동시
[Lab 06] 핸드오프
[Lab 07] 그룹 채팅
[Lab 08] Magentic
    │
    ▼
[Lab 09] 엔터프라이즈 기반
    │
    ▼
[Lab 10] Golden Path 종합 아키텍처 🎉
```

---

## 📄 라이선스

MIT License — 교육 및 실습 목적으로 자유롭게 사용하세요.

---

> 💡 **팁:** 각 Lab 폴더의 `README.md`에서 상세 설명과 코드 패턴을 확인하세요.
> 질문은 [Microsoft Agent Framework GitHub Discussions](https://github.com/microsoft/agent-framework/discussions)를 활용하세요.
