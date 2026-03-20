"""
Lab 06: 핸드오프(Handoff) 오케스트레이션 패턴
고객 지원 시나리오: 에이전트가 상황에 따라 전문 에이전트로 작업 위임
"""
import asyncio
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

load_dotenv()
console = Console()


async def main():
    console.print(Panel.fit(
        "[bold]Lab 06: 핸드오프(Handoff) 패턴[/bold]\n"
        "고객 지원 → 기술 지원 → 결제 지원 → 에스컬레이션",
        border_style="yellow"
    ))

    from agent_framework.azure import AzureAIClient
    from agent_framework.orchestrations import HandoffBuilder
    from azure.identity import DefaultAzureCredential

    client = AzureAIClient(
        endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
        model_deployment_name=os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "gpt-4o"),
        credential=DefaultAzureCredential()
    )

    # ─── 전문 에이전트들 ──────────────────────────────────────

    general_agent = client.as_agent(
        name="general-support",
        instructions="""
        당신은 일반 고객 지원 에이전트입니다.
        간단한 질문은 직접 답변하세요.
        기술적 문제는 'tech-support'에게, 
        결제 관련 문제는 'billing-support'에게 넘기세요.
        한국어로 답변하세요.
        """
    )

    tech_agent = client.as_agent(
        name="tech-support",
        instructions="""
        당신은 기술 지원 전문가입니다.
        Azure, API, 연동 오류 등 기술적 문제를 해결합니다.
        해결하기 어려운 문제는 'escalation'으로 넘기세요.
        한국어로 답변하세요.
        """
    )

    billing_agent = client.as_agent(
        name="billing-support",
        instructions="""
        당신은 결제 및 청구 전문가입니다.
        요금 청구, 환불, 구독 관련 문의를 처리합니다.
        한국어로 답변하세요.
        """
    )

    escalation_agent = client.as_agent(
        name="escalation",
        instructions="""
        당신은 시니어 지원 매니저입니다.
        복잡하거나 중요한 고객 이슈를 최우선으로 처리합니다.
        해결책과 함께 향후 예방 방안도 제시하세요.
        한국어로 답변하세요.
        """
    )

    # ─── 핸드오프 워크플로우 구성 ────────────────────────────
    workflow = (
        HandoffBuilder()
        .add(general_agent)
        .add(tech_agent)
        .add(billing_agent)
        .add(escalation_agent)
        .set_start(general_agent)
        .build()
    )

    console.print("\n[cyan]🤝 핸드오프 경로:[/cyan]")
    console.print("   [white]general-support[/white]")
    console.print("   ├── [blue]tech-support[/blue] → escalation")
    console.print("   └── [yellow]billing-support[/yellow]")

    # 다양한 시나리오 테스트
    scenarios = [
        ("일반 문의", "Azure AI Foundry 서비스 시간이 어떻게 되나요?"),
        ("기술 문제", "API 호출 시 429 오류가 계속 발생합니다. 해결 방법이 없어서 너무 급합니다."),
        ("결제 문의", "지난달 청구서에 예상보다 30% 더 청구되었는데 확인해주세요."),
    ]

    for scenario_name, user_message in scenarios:
        console.print(f"\n[bold]📍 시나리오: {scenario_name}[/bold]")
        console.print(f"[yellow]고객 메시지:[/yellow] {user_message}")

        result = await workflow.run(user_message)
        console.print(Panel(
            result.text if hasattr(result, 'text') else str(result),
            title="[bold]에이전트 응답[/bold]",
            border_style="green"
        ))

    console.print("\n[bold green]✅ Lab 06 완료![/bold green]")
    console.print("[dim]💡 에이전트가 맥락을 파악하여 적절한 전문 에이전트로 작업을 위임합니다.[/dim]")


if __name__ == "__main__":
    asyncio.run(main())
