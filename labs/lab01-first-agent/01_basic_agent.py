"""
Lab 01-1: 가장 기본적인 에이전트 생성 및 실행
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
        "[bold]Lab 01-1: 첫 번째 AI 에이전트[/bold]",
        border_style="cyan"
    ))

    # ─── 1. 클라이언트 생성 ─────────────────────────────────
    from agent_framework.azure import AzureAIClient
    from azure.identity import DefaultAzureCredential

    client = AzureAIClient(
        endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
        model_deployment_name=os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "gpt-4o"),
        credential=DefaultAzureCredential()
    )

    # ─── 2. 에이전트 생성 ───────────────────────────────────
    # 에이전트 = LLM + 지침(Instructions)
    agent = client.as_agent(
        name="assistant",
        instructions="""
        당신은 친절하고 전문적인 AI 어시스턴트입니다.
        항상 한국어로 답변하고, 간결하게 요점만 전달하세요.
        """
    )

    console.print("\n[cyan]💬 에이전트 생성 완료![/cyan]")
    console.print(f"   이름: [yellow]assistant[/yellow]")

    # ─── 3. 단순 질문-응답 ──────────────────────────────────
    questions = [
        "AI 에이전트가 무엇인지 한 줄로 설명해주세요.",
        "Microsoft Agent Framework의 장점 3가지를 알려주세요.",
    ]

    for i, question in enumerate(questions, 1):
        console.print(f"\n[bold green]질문 {i}:[/bold green] {question}")
        result = await agent.run(question)
        console.print(Panel(
            result.text,
            title=f"[bold]응답 {i}[/bold]",
            border_style="green"
        ))

    console.print("\n[bold green]✅ Lab 01-1 완료![/bold green]")
    console.print("   다음: python 02_thread_agent.py")


if __name__ == "__main__":
    asyncio.run(main())
