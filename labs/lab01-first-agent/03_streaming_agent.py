"""
Lab 01-3: 스트리밍 응답 — 실시간 텍스트 출력
"""
import asyncio
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.live import Live
from rich.text import Text

load_dotenv()
console = Console()


async def main():
    console.print(Panel.fit(
        "[bold]Lab 01-3: 스트리밍 응답[/bold]",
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
        instructions="당신은 전문적인 기술 작가입니다. 한국어로 상세하게 설명해주세요."
    )

    prompt = "Microsoft Agent Framework에서 AgentThread가 왜 중요한지 설명해주세요."

    console.print(f"\n[yellow]📝 질문:[/yellow] {prompt}")
    console.print("\n[cyan]🌊 스트리밍 응답:[/cyan]")
    console.print("─" * 60)

    # 스트리밍 방식 (stream=True)
    full_text = ""
    async for chunk in agent.run(prompt, stream=True):
        token = chunk.text or ""
        full_text += token
        print(token, end="", flush=True)

    console.print("\n" + "─" * 60)
    console.print(f"\n[dim]총 {len(full_text)} 자 생성됨[/dim]")
    console.print("\n[bold green]✅ Lab 01-3 완료![/bold green]")
    console.print("   다음 단계: labs/lab02-tools/")


if __name__ == "__main__":
    asyncio.run(main())
