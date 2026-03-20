"""
Lab 05: 동시(Concurrent) 오케스트레이션 패턴
여러 에이전트가 같은 작업을 동시에 처리, 다양한 관점 수집
"""
import asyncio
import os
import time
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.columns import Columns

load_dotenv()
console = Console()


async def main():
    console.print(Panel.fit(
        "[bold]Lab 05: 동시(Concurrent) 패턴[/bold]\n"
        "기술 · 비즈니스 · 보안 에이전트가 동시에 분석",
        border_style="magenta"
    ))

    from agent_framework.azure import AzureAIClient
    from agent_framework.orchestrations import ConcurrentBuilder
    from azure.identity import DefaultAzureCredential

    client = AzureAIClient(
        endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
        model_deployment_name=os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "gpt-4o"),
        credential=DefaultAzureCredential()
    )

    # ─── 전문 분야별 에이전트 (동시에 실행됨) ───────────────
    tech_agent = client.as_agent(
        name="tech-analyst",
        instructions="""
        당신은 클라우드 기술 전문가입니다.
        주어진 IT 의사결정 사항을 기술적 관점(성능, 확장성, 구현 복잡도)에서 
        3문장 이내로 분석하세요.
        """
    )

    biz_agent = client.as_agent(
        name="business-analyst",
        instructions="""
        당신은 비즈니스 전략 전문가입니다.
        주어진 IT 의사결정 사항을 비즈니스 관점(ROI, TCO, 시장 경쟁력)에서
        3문장 이내로 분석하세요.
        """
    )

    security_agent = client.as_agent(
        name="security-analyst",
        instructions="""
        당신은 클라우드 보안 전문가입니다.
        주어진 IT 의사결정 사항을 보안/컴플라이언스 관점(취약점, 규정 준수, 데이터 보호)에서
        3문장 이내로 분석하세요.
        """
    )

    # ─── 동시 워크플로우 구성 ────────────────────────────────
    workflow = (
        ConcurrentBuilder()
        .add(tech_agent)
        .add(biz_agent)
        .add(security_agent)
        .build()
    )

    console.print("\n[cyan]⚡ 3개 에이전트가 동시에 실행됩니다:[/cyan]")
    console.print("   [blue]tech-analyst[/blue] | [yellow]business-analyst[/yellow] | [red]security-analyst[/red]")

    scenario = "Azure AI Foundry에서 GPT-4o를 활용한 고객 서비스 챗봇 구축"

    console.print(f"\n[bold]📋 분석 시나리오:[/bold] {scenario}\n")

    start = time.time()
    results = await workflow.run(f"다음 IT 의사결정을 분석해주세요: {scenario}")
    elapsed = time.time() - start

    console.print(f"[dim]⏱️ 동시 실행 시간: {elapsed:.1f}초[/dim]\n")

    # 결과 표시
    if hasattr(results, '__iter__'):
        labels = ["🔧 기술 분석", "💼 비즈니스 분석", "🔐 보안 분석"]
        colors = ["blue", "yellow", "red"]
        for label, color, result in zip(labels, colors, results):
            console.print(Panel(
                result.text if hasattr(result, 'text') else str(result),
                title=f"[{color}]{label}[/{color}]",
                border_style=color
            ))
    else:
        console.print(Panel(str(results), title="통합 결과", border_style="green"))

    console.print("\n[bold green]✅ Lab 05 완료![/bold green]")
    console.print("[dim]💡 3개의 에이전트가 동시에 실행되어 각기 다른 전문적 관점을 제공합니다.[/dim]")


if __name__ == "__main__":
    asyncio.run(main())
