"""
Lab 02-2: 다중 도구 조합 — 복잡한 비즈니스 시나리오
"""
import asyncio
import os
from datetime import datetime
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

load_dotenv()
console = Console()


# ─── 비즈니스 도구들 ─────────────────────────────────────────

def get_customer_profile(customer_id: str) -> str:
    """
    고객 프로필 정보를 조회합니다.

    Args:
        customer_id: 고객 ID (예: C001)
    """
    profiles = {
        "C001": {"name": "김민준", "tier": "Gold", "spend": "₩2,400,000/년"},
        "C002": {"name": "이서연", "tier": "Platinum", "spend": "₩8,700,000/년"},
        "C003": {"name": "박지호", "tier": "Silver", "spend": "₩890,000/년"},
    }
    p = profiles.get(customer_id, {"name": "알 수 없음", "tier": "Unknown", "spend": "N/A"})
    return f"고객 {customer_id}: {p['name']}, 등급: {p['tier']}, 연간 사용: {p['spend']}"


def check_available_promotions(tier: str, product: str) -> str:
    """
    고객 등급과 제품에 맞는 프로모션을 확인합니다.

    Args:
        tier: 고객 등급 (Gold/Platinum/Silver)
        product: 제품명
    """
    promotions = {
        "Platinum": f"{product} 30% 할인 + 무료 기술 지원 1년",
        "Gold": f"{product} 20% 할인 + 3개월 무료 사용",
        "Silver": f"{product} 10% 할인",
    }
    return promotions.get(tier, "해당 프로모션 없음")


def calculate_roi(
    current_cost: float,
    ai_cost: float,
    productivity_gain_percent: float,
    annual_salary: float
) -> str:
    """
    AI 도입 ROI를 계산합니다.

    Args:
        current_cost: 현재 연간 비용 (원)
        ai_cost: AI 솔루션 연간 비용 (원)
        productivity_gain_percent: 생산성 향상률 (%)
        annual_salary: 직원 연봉 (원)
    """
    productivity_value = annual_salary * (productivity_gain_percent / 100)
    net_savings = current_cost - ai_cost + productivity_value
    roi = (net_savings / ai_cost) * 100

    return (
        f"ROI 분석: "
        f"절약 비용 ₩{net_savings:,.0f}, "
        f"ROI {roi:.1f}%, "
        f"투자 회수 기간 {12 / (roi / 100):.1f}개월"
    )


async def main():
    console.print(Panel.fit(
        "[bold]Lab 02-2: 다중 도구 조합[/bold]\n"
        "고객 맞춤 제안 에이전트",
        border_style="cyan"
    ))

    from agent_framework.azure import AzureAIClient
    from azure.identity import DefaultAzureCredential

    client = AzureAIClient(
        endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
        model_deployment_name=os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "gpt-4o"),
        credential=DefaultAzureCredential()
    )

    # 여러 도구를 가진 영업 에이전트
    sales_agent = client.as_agent(
        name="sales-agent",
        instructions="""
        당신은 Azure AI 솔루션 영업 전문가입니다.
        고객 프로필 조회, 프로모션 확인, ROI 계산 도구를 모두 활용하여
        고객에게 최적화된 제안을 만들어주세요.
        데이터 기반의 설득력 있는 제안을 한국어로 작성하세요.
        """,
        tools=[get_customer_profile, check_available_promotions, calculate_roi]
    )

    requests = [
        "고객 C002에게 Azure AI Foundry 도입을 제안해주세요. 현재 운영 비용은 5천만원, AI 솔루션 비용은 1천5백만원, 생산성 30% 향상 예상, 직원 평균 연봉 5천만원입니다.",
        "고객 C001에게 적합한 프로모션과 ROI를 포함한 맞춤 제안서를 작성해주세요. 현재 비용 2천만원, AI 비용 8백만원, 생산성 20% 향상, 연봉 4500만원.",
    ]

    for req in requests:
        console.print(f"\n[yellow]📋 요청:[/yellow] {req[:80]}...")
        result = await sales_agent.run(req)
        console.print(Panel(
            result.text,
            title="[bold green]🤖 영업 제안[/bold green]",
            border_style="green"
        ))

    console.print("\n[bold green]✅ Lab 02-2 완료![/bold green]")
    console.print("[dim]💡 에이전트가 여러 도구를 순차적으로 호출하여 복잡한 비즈니스 로직을 처리했습니다.[/dim]")


if __name__ == "__main__":
    asyncio.run(main())
