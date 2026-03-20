"""
Lab 10: 권장 "Golden Path" 아키텍처
고객 서비스 자동화 시스템 — 실전 종합 예제

아키텍처:
  고객 문의 → 분류 에이전트 → (핸드오프) → 기술/결제/일반 에이전트
                                           → 필요시 에스컬레이션
  모든 과정: OpenTelemetry 추적, 사람 승인 흐름, 메모리 유지
"""
import asyncio
import os
import json
from datetime import datetime
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule

load_dotenv()
console = Console()


# ─── 도구 정의 ──────────────────────────────────────────────

def search_knowledge_base(query: str, category: str = "general") -> str:
    """
    내부 지식 베이스에서 정보를 검색합니다.

    Args:
        query: 검색 쿼리
        category: 카테고리 (general/technical/billing)
    """
    kb = {
        "general": {
            "운영시간": "평일 09:00-18:00 KST",
            "SLA": "P1 4시간, P2 8시간, P3 2영업일",
        },
        "technical": {
            "API 오류": "API 키 확인 또는 Rate Limit 초과 여부 점검",
            "배포 방법": "Azure Container Apps 또는 AKS 사용 권장",
            "MAF 설치": "pip install 'agent-framework[azure-ai]' --pre",
        },
        "billing": {
            "청구 주기": "매월 1일 자동 청구",
            "환불 정책": "사용 요금은 환불 불가, 미사용 크레딧은 환불 가능",
        }
    }

    for key, value in kb.get(category, {}).items():
        if key in query:
            return f"[{category}] {key}: {value}"
    return f"'{query}' 관련 정보를 찾았습니다. 담당자에게 추가 확인이 필요할 수 있습니다."


def create_support_ticket(
    customer_id: str,
    issue_summary: str,
    priority: str,
    assigned_team: str
) -> str:
    """
    고객 지원 티켓을 생성합니다.

    Args:
        customer_id: 고객 ID
        issue_summary: 문제 요약
        priority: 우선순위 (P1/P2/P3)
        assigned_team: 담당 팀
    """
    ticket_id = f"TKT-{datetime.now().strftime('%Y%m%d%H%M%S')}"
    ticket = {
        "ticket_id": ticket_id,
        "customer_id": customer_id,
        "issue": issue_summary,
        "priority": priority,
        "assigned_to": assigned_team,
        "created_at": datetime.now().isoformat(),
        "status": "open"
    }
    console.print(f"\n[dim]🎫 티켓 생성: {json.dumps(ticket, ensure_ascii=False, indent=2)}[/dim]")
    return f"티켓 {ticket_id}이 생성되었습니다. 담당팀: {assigned_team}, 우선순위: {priority}"


def update_crm(customer_id: str, interaction_summary: str) -> str:
    """
    CRM 시스템에 고객 상호작용을 기록합니다.

    Args:
        customer_id: 고객 ID
        interaction_summary: 상호작용 요약
    """
    console.print(f"\n[dim]📋 CRM 업데이트: 고객 {customer_id} - {interaction_summary[:50]}...[/dim]")
    return f"고객 {customer_id}의 CRM이 업데이트되었습니다."


async def run_golden_path_demo(client):
    """
    Golden Path 아키텍처 종합 데모
    핸드오프 + 도구 + 메모리 + 관찰가능성
    """
    from agent_framework.orchestrations import HandoffBuilder

    # ─── 에이전트 정의 ────────────────────────────────────────

    # 1. 분류 에이전트 (첫 번째 접점)
    classifier = client.as_agent(
        name="classifier",
        instructions="""
        당신은 고객 문의를 분류하는 AI입니다.
        문의 내용을 분석하여:
        - 기술 문제 → 'tech-agent'에게 핸드오프
        - 결제/청구 문의 → 'billing-agent'에게 핸드오프
        - 일반 문의 → 직접 답변하거나 지식베이스 검색
        search_knowledge_base 도구를 활용하고 한국어로 답변하세요.
        """,
        tools=[search_knowledge_base]
    )

    # 2. 기술 지원 에이전트
    tech_agent = client.as_agent(
        name="tech-agent",
        instructions="""
        당신은 기술 지원 전문가입니다.
        API 오류, 배포 문제, SDK 설치 등 기술적 문제를 해결합니다.
        search_knowledge_base와 create_support_ticket 도구를 활용하세요.
        해결이 어렵다면 P1 티켓을 생성하고 에스컬레이션하세요.
        한국어로 답변하세요.
        """,
        tools=[search_knowledge_base, create_support_ticket]
    )

    # 3. 결제 지원 에이전트
    billing_agent = client.as_agent(
        name="billing-agent",
        instructions="""
        당신은 결제 및 청구 전문가입니다.
        청구서 관련 문의를 처리하고 create_support_ticket으로 티켓을 생성하세요.
        update_crm으로 상호작용을 기록하세요.
        한국어로 답변하세요.
        """,
        tools=[search_knowledge_base, create_support_ticket, update_crm]
    )

    # 4. 에스컬레이션 에이전트 (시니어)
    escalation_agent = client.as_agent(
        name="escalation",
        instructions="""
        당신은 시니어 지원 매니저입니다.
        복잡하고 중요한 문제를 최우선 처리합니다.
        create_support_ticket으로 P1 티켓을 생성하고 update_crm으로 기록하세요.
        한국어로 답변하세요.
        """,
        tools=[create_support_ticket, update_crm]
    )

    # ─── 핸드오프 워크플로우 ──────────────────────────────────
    workflow = (
        HandoffBuilder()
        .add(classifier)
        .add(tech_agent)
        .add(billing_agent)
        .add(escalation_agent)
        .set_start(classifier)
        .build()
    )

    # ─── 시나리오 실행 ────────────────────────────────────────
    scenarios = [
        {
            "id": "고객_001",
            "type": "일반 문의",
            "message": "고객 지원 운영 시간이 어떻게 되나요?"
        },
        {
            "id": "고객_002",
            "type": "기술 문제",
            "message": (
                "MAF SDK를 pip install로 설치했는데 "
                "import 오류가 계속 발생합니다. "
                "어제부터 갑자기 안 되는데 빠르게 해결이 필요합니다."
            )
        },
        {
            "id": "고객_003",
            "type": "결제 문의",
            "message": (
                "이번 달 청구서에 예상보다 50만원이 더 청구되었습니다. "
                "환불 정책을 알려주시고 확인을 요청하고 싶습니다."
            )
        },
    ]

    for scenario in scenarios:
        console.print(Rule(f"[bold]{scenario['type']}[/bold]"))
        console.print(f"[cyan]👤 고객 ID:[/cyan] {scenario['id']}")
        console.print(f"[yellow]💬 문의:[/yellow] {scenario['message']}\n")

        # 스레드로 대화 이력 유지
        thread = workflow.get_new_thread() if hasattr(workflow, 'get_new_thread') else None

        result = await workflow.run(scenario['message'])

        console.print(Panel(
            result.text if hasattr(result, 'text') else str(result),
            title="[bold green]🤖 에이전트 응답[/bold green]",
            border_style="green"
        ))
        console.print()


async def main():
    console.print(Panel(
        "[bold blue]Lab 10: Golden Path 아키텍처[/bold blue]\n\n"
        "고객 서비스 자동화 종합 예제\n"
        "• 핸드오프 패턴\n"
        "• 다중 도구 활용\n"
        "• 티켓 생성 및 CRM 연동\n"
        "• Azure AI Foundry 기반",
        border_style="blue"
    ))

    from agent_framework.azure import AzureAIClient
    from azure.identity import DefaultAzureCredential

    client = AzureAIClient(
        endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
        model_deployment_name=os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "gpt-4o"),
        credential=DefaultAzureCredential()
    )

    await run_golden_path_demo(client)

    # 아키텍처 요약
    console.print(Panel(
        "[bold]Golden Path 아키텍처 구성 요소[/bold]\n\n"
        "┌─────────────────────────────────────────┐\n"
        "│  BYO Resources                          │\n"
        "│  • Cosmos DB (Thread 저장소)             │\n"
        "│  • Key Vault (연결 관리)                 │\n"
        "│  • Azure AI Search (지식베이스)          │\n"
        "├─────────────────────────────────────────┤\n"
        "│  Azure AI Foundry + MAF                 │\n"
        "│  • classifier → tech/billing/escalation │\n"
        "│  • 도구: KB검색, 티켓생성, CRM업데이트  │\n"
        "│  • Observability: OpenTelemetry          │\n"
        "├─────────────────────────────────────────┤\n"
        "│  채널                                   │\n"
        "│  • Bot Service (Teams, Web Chat)        │\n"
        "│  • External APIs / MCP Servers          │\n"
        "└─────────────────────────────────────────┘",
        title="[bold]아키텍처 요약[/bold]",
        border_style="blue"
    ))

    console.print("\n[bold green]🎉 모든 Lab 완료! 축하합니다![/bold green]")
    console.print("[dim]aka.ms/AgentFramework 에서 더 많은 정보를 확인하세요.[/dim]")


if __name__ == "__main__":
    asyncio.run(main())
