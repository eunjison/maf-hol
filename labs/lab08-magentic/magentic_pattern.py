"""
Lab 08: Magentic 오케스트레이션 패턴
사전 계획 없이 목표 기반으로 Manager Agent가 동적으로 에이전트 조율
"""
import asyncio
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

load_dotenv()
console = Console()


# ─── 전문 에이전트들이 사용할 도구들 ───────────────────────

def search_web(query: str) -> str:
    """웹에서 최신 정보를 검색합니다."""
    # 실제 구현에서는 Bing Search API 등 활용
    mock_results = {
        "Azure AI": "Azure AI Foundry는 2024년 출시된 통합 AI 개발 플랫폼입니다.",
        "MAF": "Microsoft Agent Framework는 AutoGen과 Semantic Kernel의 후속 프레임워크입니다.",
        "GPT-4o": "GPT-4o는 OpenAI의 최신 멀티모달 모델로 텍스트, 이미지, 음성을 처리합니다.",
    }
    for key, value in mock_results.items():
        if key.lower() in query.lower():
            return value
    return f"'{query}'에 대한 검색 결과: 관련 정보를 찾았습니다."


def analyze_data(data: str, analysis_type: str = "summary") -> str:
    """데이터를 분석하고 인사이트를 제공합니다."""
    return f"분석 결과 ({analysis_type}): {data[:100]}... 에 대한 핵심 인사이트가 도출되었습니다."


def create_report_section(title: str, content: str) -> str:
    """보고서 섹션을 생성합니다."""
    return f"## {title}\n\n{content}\n"


async def main():
    console.print(Panel.fit(
        "[bold]Lab 08: Magentic 패턴[/bold]\n"
        "목표 기반 동적 에이전트 조율 — Deep Research 예시",
        border_style="red"
    ))

    from agent_framework.azure import AzureAIClient
    from agent_framework.orchestrations import MagenticBuilder
    from azure.identity import DefaultAzureCredential

    client = AzureAIClient(
        endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
        model_deployment_name=os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "gpt-4o"),
        credential=DefaultAzureCredential()
    )

    # ─── Manager Agent: 전체 목표를 이해하고 서브 에이전트 조율 ─
    manager = client.as_agent(
        name="manager",
        instructions="""
        당신은 프로젝트 매니저 AI입니다.
        복잡한 목표를 분석하여 단계별 작업 계획(Task Ledger)을 작성하고,
        전문 에이전트들에게 작업을 할당하고 결과를 검토하세요.
        목표가 달성되면 최종 결과를 종합하여 보고서를 작성하세요.
        한국어로 답변하세요.
        """
    )

    # ─── 전문 에이전트들 ──────────────────────────────────────
    researcher = client.as_agent(
        name="researcher",
        instructions="당신은 정보 수집 전문가입니다. search_web 도구를 활용하여 필요한 정보를 수집하세요. 한국어로 답변하세요.",
        tools=[search_web]
    )

    analyst = client.as_agent(
        name="analyst",
        instructions="당신은 데이터 분석 전문가입니다. analyze_data 도구로 수집된 정보를 분석하고 인사이트를 도출하세요. 한국어로 답변하세요.",
        tools=[analyze_data]
    )

    writer = client.as_agent(
        name="writer",
        instructions="당신은 기술 작가입니다. create_report_section 도구로 분석 결과를 명확하고 구조적인 보고서로 작성하세요. 한국어로 답변하세요.",
        tools=[create_report_section]
    )

    # ─── Magentic 워크플로우 구성 ────────────────────────────
    workflow = (
        MagenticBuilder()
        .set_manager(manager)
        .add_agent(researcher)
        .add_agent(analyst)
        .add_agent(writer)
        .set_max_iterations(10)
        .build()
    )

    console.print("\n[cyan]🎯 Magentic 패턴 구성:[/cyan]")
    console.print("   🧑‍💼 [white]manager[/white] — 목표 분석 & 작업 조율")
    console.print("   🔍 [blue]researcher[/blue] — 정보 수집")
    console.print("   📊 [yellow]analyst[/yellow] — 데이터 분석")
    console.print("   ✍️  [green]writer[/green] — 보고서 작성")

    goal = """
    Microsoft Agent Framework(MAF)에 대한 기술 보고서를 작성해주세요.
    다음 내용을 포함해야 합니다:
    1. MAF의 핵심 특징과 기존 프레임워크(AutoGen, Semantic Kernel)와의 차이점
    2. 지원하는 오케스트레이션 패턴 (순차, 동시, 핸드오프, 그룹채팅, Magentic)
    3. Azure AI Foundry와의 통합 방법
    4. 엔터프라이즈 활용 권장 사항
    """

    console.print(f"\n[bold]🎯 목표:[/bold]{goal}")
    console.print("\n[dim]Manager Agent가 작업을 분석하고 전문 에이전트들을 조율합니다...[/dim]\n")

    result = await workflow.run(goal)

    console.print(Panel(
        result.text if hasattr(result, 'text') else str(result),
        title="[bold red]📋 최종 보고서[/bold red]",
        border_style="red"
    ))

    console.print("\n[bold green]✅ Lab 08 완료![/bold green]")
    console.print("[dim]💡 Magentic 패턴은 사전 계획 없이 복잡한 목표를 동적으로 달성합니다.[/dim]")


if __name__ == "__main__":
    asyncio.run(main())
