"""
Lab 04: 순차(Sequential) 오케스트레이션 패턴
에이전트 A → 에이전트 B → 에이전트 C 순서로 처리하는 파이프라인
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
        "[bold]Lab 04: 순차(Sequential) 패턴[/bold]\n"
        "작가 에이전트 → 검토 에이전트 → 번역 에이전트",
        border_style="blue"
    ))

    from agent_framework.azure import AzureAIClient
    from agent_framework.orchestrations import SequentialBuilder
    from azure.identity import DefaultAzureCredential

    client = AzureAIClient(
        endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
        model_deployment_name=os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "gpt-4o"),
        credential=DefaultAzureCredential()
    )

    # ─── 각 단계별 전문 에이전트 생성 ───────────────────────
    writer_agent = client.as_agent(
        name="writer",
        instructions="""
        당신은 창의적인 카피라이터입니다.
        주어진 주제에 대해 간결하고 임팩트 있는 마케팅 문구를 영어로 작성하세요.
        짧은 문장 하나만 작성하세요.
        """
    )

    reviewer_agent = client.as_agent(
        name="reviewer",
        instructions="""
        당신은 전문 편집자입니다.
        이전 에이전트가 작성한 문구를 검토하고, 더 나은 버전으로 개선하세요.
        개선된 영어 문구만 출력하세요.
        """
    )

    translator_agent = client.as_agent(
        name="translator",
        instructions="""
        당신은 전문 번역가입니다.
        이전 에이전트의 영어 마케팅 문구를 한국어로 번역하세요.
        번역된 한국어 문구만 출력하세요.
        """
    )

    # ─── 순차 워크플로우 구성 ────────────────────────────────
    # writer → reviewer → translator
    workflow = (
        SequentialBuilder()
        .add(writer_agent)
        .add(reviewer_agent)
        .add(translator_agent)
        .build()
    )

    console.print("\n[cyan]🔄 워크플로우:[/cyan]")
    console.print("   [blue]writer[/blue] → [yellow]reviewer[/yellow] → [green]translator[/green]")

    topics = [
        "Microsoft Azure AI의 혁신성",
        "AI 에이전트가 업무 자동화를 변화시키는 방법",
    ]

    for topic in topics:
        console.print(f"\n[bold]📌 주제:[/bold] {topic}")

        result = await workflow.run(f"다음 주제로 마케팅 문구를 만들어주세요: {topic}")

        console.print(Panel(
            f"[bold]최종 결과:[/bold]\n{result.text}",
            border_style="green"
        ))

    console.print("\n[bold green]✅ Lab 04 완료![/bold green]")
    console.print("[dim]💡 각 에이전트가 이전 에이전트의 출력을 받아 처리합니다.[/dim]")


if __name__ == "__main__":
    asyncio.run(main())
