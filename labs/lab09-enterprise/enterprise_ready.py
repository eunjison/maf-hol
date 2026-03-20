"""
Lab 09: 엔터프라이즈 준비 기반
- OpenTelemetry 관찰가능성
- 사용자 승인 흐름
- 콘텐츠 정책 훅
"""
import asyncio
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

load_dotenv()
console = Console()


def setup_observability():
    """OpenTelemetry 관찰가능성 설정"""
    try:
        from opentelemetry import trace
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import (
            BatchSpanProcessor,
            ConsoleSpanExporter
        )

        # TracerProvider 설정
        provider = TracerProvider()

        # 콘솔 출력 (개발/디버깅용)
        console_exporter = ConsoleSpanExporter()
        provider.add_span_processor(BatchSpanProcessor(console_exporter))

        trace.set_tracer_provider(provider)

        console.print("[green]✅ OpenTelemetry 관찰가능성 설정 완료[/green]")
        return True
    except ImportError:
        console.print("[yellow]⚠️ OpenTelemetry 미설치 (pip install opentelemetry-sdk)[/yellow]")
        return False


async def demo_observability(client):
    """관찰가능성 데모: 에이전트 실행 추적"""
    console.print("\n[bold cyan]📊 1. 관찰가능성 (Observability)[/bold cyan]")
    console.print("[dim]모든 에이전트 실행이 추적되고 로깅됩니다.[/dim]\n")

    agent = client.as_agent(
        name="monitored-agent",
        instructions="당신은 모니터링되는 AI 에이전트입니다. 한국어로 답변하세요."
    )

    # 실행 추적
    import time
    questions = [
        "Azure AI Foundry란 무엇인가요?",
        "MAF의 주요 오케스트레이션 패턴을 요약해주세요.",
    ]

    metrics = []
    for q in questions:
        start = time.time()
        result = await agent.run(q)
        elapsed = time.time() - start

        metrics.append({
            "질문": q[:40] + "...",
            "응답 길이": len(result.text),
            "응답 시간": f"{elapsed:.2f}초"
        })

    # 메트릭 테이블 출력
    table = Table(title="에이전트 실행 메트릭", border_style="cyan")
    table.add_column("질문", style="dim", max_width=40)
    table.add_column("응답 길이")
    table.add_column("응답 시간")

    for m in metrics:
        table.add_row(m["질문"], str(m["응답 길이"]) + "자", m["응답 시간"])

    console.print(table)


async def demo_content_filter(client):
    """콘텐츠 정책 훅 데모"""
    console.print("\n[bold cyan]🛡️ 2. 콘텐츠 정책 (Content Policy)[/bold cyan]")
    console.print("[dim]응답 전/후 처리 훅으로 콘텐츠를 필터링합니다.[/dim]\n")

    def content_filter_hook(response_text: str) -> str:
        """응답 후처리: 민감한 내용 필터링"""
        sensitive_words = ["비밀번호", "SSN", "신용카드"]
        filtered = response_text
        for word in sensitive_words:
            if word in filtered:
                filtered = filtered.replace(word, "[REDACTED]")
                console.print(f"[yellow]⚠️ 민감 정보 탐지 및 마스킹: '{word}'[/yellow]")
        return filtered

    agent = client.as_agent(
        name="safe-agent",
        instructions="""
        당신은 보안을 중시하는 AI 어시스턴트입니다.
        개인정보, 비밀번호, 신용카드 번호 등 민감한 정보를 다루지 마세요.
        한국어로 답변하세요.
        """
    )

    test_prompt = "사용자 인증 시스템 설계 방법을 알려주세요."
    console.print(f"[yellow]테스트 프롬프트:[/yellow] {test_prompt}")

    result = await agent.run(test_prompt)
    filtered_response = content_filter_hook(result.text)

    console.print(Panel(
        filtered_response,
        title="[green]필터링된 응답[/green]",
        border_style="green"
    ))


async def demo_security_info(client):
    """보안 및 거버넌스 정보 출력"""
    console.print("\n[bold cyan]🔐 3. 보안 및 거버넌스[/bold cyan]\n")

    table = Table(title="엔터프라이즈 보안 체크리스트", border_style="red")
    table.add_column("항목", style="bold")
    table.add_column("상태")
    table.add_column("설명")

    checks = [
        ("Azure Entra ID 통합", "✅", "DefaultAzureCredential로 자동 인증"),
        ("API Key 없음", "✅", "관리형 자격 증명 사용"),
        ("콘텐츠 필터", "✅", "Azure AI Content Safety 연동 가능"),
        ("OpenTelemetry", "✅", "모든 호출 추적 및 모니터링"),
        ("사람 승인 흐름", "✅", "중요 작업 전 Human-in-the-loop"),
        ("네트워크 격리", "⚙️", "Private Endpoint 설정 권장"),
        ("감사 로그", "⚙️", "Azure Monitor 연동 권장"),
    ]

    for item, status, desc in checks:
        table.add_row(item, status, desc)

    console.print(table)


async def main():
    console.print(Panel.fit(
        "[bold]Lab 09: 엔터프라이즈 준비 기반[/bold]\n"
        "관찰가능성 · 보안 · 거버넌스",
        border_style="red"
    ))

    # OpenTelemetry 설정
    setup_observability()

    from agent_framework.azure import AzureAIClient
    from azure.identity import DefaultAzureCredential

    client = AzureAIClient(
        endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
        model_deployment_name=os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "gpt-4o"),
        credential=DefaultAzureCredential()
    )

    # 데모 실행
    await demo_observability(client)
    await demo_content_filter(client)
    await demo_security_info(client)

    console.print("\n[bold green]✅ Lab 09 완료![/bold green]")
    console.print("[dim]💡 엔터프라이즈 환경에서는 관찰가능성, 보안, 거버넌스가 필수입니다.[/dim]")


if __name__ == "__main__":
    asyncio.run(main())
