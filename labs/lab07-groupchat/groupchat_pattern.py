"""
Lab 07: 그룹 채팅(Group Chat) 오케스트레이션 패턴
여러 에이전트가 공유 대화 스레드에서 토론하여 의사결정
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
        "[bold]Lab 07: 그룹 채팅(Group Chat) 패턴[/bold]\n"
        "아키텍처 설계 리뷰: 개발자 · PM · 보안전문가 토론",
        border_style="purple"
    ))

    from agent_framework.azure import AzureAIClient
    from agent_framework.orchestrations import GroupChatBuilder
    from azure.identity import DefaultAzureCredential

    client = AzureAIClient(
        endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
        model_deployment_name=os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "gpt-4o"),
        credential=DefaultAzureCredential()
    )

    # ─── 그룹 채팅 참여자 에이전트 ──────────────────────────
    developer = client.as_agent(
        name="developer",
        instructions="""
        당신은 시니어 클라우드 개발자입니다.
        기술적 구현 가능성, 성능, 유지보수성 관점에서 의견을 제시하세요.
        다른 참여자의 의견에 건설적으로 반응하세요.
        2-3문장으로 간결하게 답변하세요. 한국어로 답변하세요.
        """
    )

    product_manager = client.as_agent(
        name="product-manager",
        instructions="""
        당신은 경험 많은 프로덕트 매니저입니다.
        사용자 경험, 비즈니스 가치, 출시 일정 관점에서 의견을 제시하세요.
        다른 참여자의 의견을 존중하며 균형 잡힌 시각을 유지하세요.
        2-3문장으로 간결하게 답변하세요. 한국어로 답변하세요.
        """
    )

    security_expert = client.as_agent(
        name="security-expert",
        instructions="""
        당신은 클라우드 보안 전문가입니다.
        데이터 보호, 접근 제어, 규정 준수 관점에서 의견을 제시하세요.
        잠재적 보안 위험과 그 완화 방안을 제시하세요.
        2-3문장으로 간결하게 답변하세요. 한국어로 답변하세요.
        """
    )

    # ─── 그룹 채팅 워크플로우 구성 ──────────────────────────
    # max_rounds: 최대 대화 라운드 수
    workflow = (
        GroupChatBuilder()
        .add_participant(developer)
        .add_participant(product_manager)
        .add_participant(security_expert)
        .set_max_rounds(6)  # 각 에이전트가 최대 2번씩 발언
        .build()
    )

    console.print("\n[cyan]💬 그룹 채팅 참여자:[/cyan]")
    console.print("   👨‍💻 [blue]developer[/blue] — 기술 구현 전문가")
    console.print("   📊 [yellow]product-manager[/yellow] — 비즈니스/UX 전문가")
    console.print("   🔐 [red]security-expert[/red] — 보안 전문가")

    topic = """
    Azure AI Foundry에서 Microsoft Agent Framework를 사용하여 
    고객 서비스 자동화 시스템을 구축하려 합니다.
    멀티 에이전트 아키텍처 도입에 대해 각자의 관점에서 의견을 나눠주세요.
    """

    console.print(f"\n[bold]💼 토론 주제:[/bold]{topic}")
    console.print("\n[dim]에이전트들이 토론을 시작합니다...[/dim]\n")

    # 그룹 채팅 실행
    result = await workflow.run(topic)

    # 결과 출력 (대화 히스토리)
    if hasattr(result, 'messages'):
        for msg in result.messages:
            speaker = getattr(msg, 'name', '에이전트')
            content = getattr(msg, 'content', str(msg))
            color_map = {
                "developer": "blue",
                "product-manager": "yellow",
                "security-expert": "red"
            }
            color = color_map.get(speaker, "white")
            console.print(Panel(
                content,
                title=f"[{color}]💬 {speaker}[/{color}]",
                border_style=color
            ))
    else:
        console.print(Panel(
            str(result.text if hasattr(result, 'text') else result),
            title="[bold]토론 결과[/bold]",
            border_style="purple"
        ))

    console.print("\n[bold green]✅ Lab 07 완료![/bold green]")
    console.print("[dim]💡 그룹 채팅 패턴은 다양한 관점에서의 토론과 합의 도출에 최적입니다.[/dim]")


if __name__ == "__main__":
    asyncio.run(main())
