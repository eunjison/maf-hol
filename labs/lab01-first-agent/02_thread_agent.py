"""
Lab 01-2: AgentThread — 대화 컨텍스트 유지 (메모리)
"""
import asyncio
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

load_dotenv()
console = Console()


async def demo_without_thread(agent):
    """스레드 없음 → 대화 기억 안 함"""
    console.print("\n[red]🔴 스레드 없이 대화 (컨텍스트 유지 ❌)[/red]")

    r1 = await agent.run("내 이름은 김철수입니다.")
    console.print(f"[yellow]사용자:[/yellow] 내 이름은 김철수입니다.")
    console.print(f"[cyan]에이전트:[/cyan] {r1.text}\n")

    r2 = await agent.run("제 이름이 뭔지 기억하나요?")
    console.print(f"[yellow]사용자:[/yellow] 제 이름이 뭔지 기억하나요?")
    console.print(f"[cyan]에이전트:[/cyan] {r2.text}")


async def demo_with_thread(agent):
    """스레드 있음 → 대화 기억함"""
    console.print("\n[green]🟢 스레드로 대화 (컨텍스트 유지 ✅)[/green]")

    # 새 스레드 생성 = 새 대화 세션
    thread = agent.get_new_thread()

    conversations = [
        "내 이름은 이영희이고, Azure 클라우드 아키텍트입니다.",
        "제 직업이 무엇인지 기억하시나요?",
        "Azure AI Foundry에서 어떤 업무를 하면 좋을까요?",
    ]

    for user_msg in conversations:
        console.print(f"\n[yellow]사용자:[/yellow] {user_msg}")
        result = await agent.run(user_msg, thread=thread)
        console.print(f"[cyan]에이전트:[/cyan] {result.text}")

    console.print("\n[dim]💡 같은 thread 객체를 재사용하면 대화 이력이 유지됩니다.[/dim]")


async def main():
    console.print(Panel.fit(
        "[bold]Lab 01-2: AgentThread — 대화 메모리[/bold]",
        border_style="cyan"
    ))

    from agent_framework.azure import AzureAIClient
    from azure.identity import DefaultAzureCredential

    client = AzureAIClient(
        endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
        model_deployment_name=os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "gpt-4o"),
        credential=DefaultAzureCredential()
    )

    agent = client.as_agent(
        name="memory-agent",
        instructions="당신은 친절한 AI 어시스턴트입니다. 한국어로 답변하세요."
    )

    # 비교 시연
    await demo_without_thread(agent)
    await demo_with_thread(agent)

    # 핵심 개념 요약
    table = Table(title="\n핵심 개념 요약", border_style="blue")
    table.add_column("구분", style="bold")
    table.add_column("스레드 없음")
    table.add_column("스레드 있음")
    table.add_row("대화 기억", "❌ 매번 초기화", "✅ 이전 대화 기억")
    table.add_row("활용 사례", "단발성 질문", "장기 대화, 개인화")
    table.add_row("코드", "await agent.run(msg)", "await agent.run(msg, thread=t)")
    console.print(table)

    console.print("\n[bold green]✅ Lab 01-2 완료![/bold green]")


if __name__ == "__main__":
    asyncio.run(main())
