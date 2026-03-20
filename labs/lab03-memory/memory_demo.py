"""
Lab 03: 메모리 및 대화 상태 관리
단기 메모리(AgentThread) + 장기 메모리 패턴 데모
"""
import asyncio
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

load_dotenv()
console = Console()


# ─── 여행 계획 관련 도구 ─────────────────────────────────────

def search_hotels(city: str, nights: int) -> str:
    """
    지정된 도시에서 호텔을 검색합니다.

    Args:
        city: 도시 이름
        nights: 숙박 일수
    """
    hotels = {
        "뉴욕": ["힐튼 미드타운 $250/박", "메리어트 타임스스퀘어 $220/박", "하얏트 리젠시 $280/박"],
        "서울": ["롯데호텔 $180/박", "신라호텔 $200/박", "그랜드하얏트 $220/박"],
    }
    options = hotels.get(city, ["비즈니스 호텔 $150/박", "이코노미 호텔 $100/박"])
    total_cost = int(options[0].split("$")[1].split("/")[0]) * nights
    return f"{city} 호텔 추천: {', '.join(options[:2])}. {nights}박 예상 비용: ${total_cost}"


def get_travel_policy(company: str = "기본정책") -> str:
    """
    회사 출장 정책을 조회합니다.

    Args:
        company: 회사명
    """
    policy = {
        "기본정책": {
            "일당": "$75",
            "항공": "이코노미 클래스 (8시간 이상은 비즈니스 허용)",
            "호텔": "1박 $300 이내",
            "교통": "실비 지급"
        }
    }
    p = policy.get(company, policy["기본정책"])
    return f"출장 정책: 일당 {p['일당']}, 항공 {p['항공']}, 호텔 {p['호텔']}, 교통비 {p['교통']}"


async def demo_short_term_memory(agent):
    """단기 메모리: AgentThread로 대화 컨텍스트 유지"""
    console.print(Panel.fit(
        "[bold cyan]단기 메모리 데모[/bold cyan]\n"
        "AgentThread = 하나의 대화 세션",
        border_style="cyan"
    ))

    # 같은 thread를 공유하면 이전 대화를 기억
    thread = agent.get_new_thread()

    conversations = [
        ("뉴욕 출장이 계획되어 있습니다. 2박 숙박할 호텔을 추천해주세요.", "hotel"),
        ("좋아요! 회사 출장 일당은 얼마나 지원되나요?", "policy"),
        ("지금까지 파악된 뉴욕 출장 비용을 정리해줄 수 있나요?", "summary"),
    ]

    for user_msg, step in conversations:
        console.print(f"\n[yellow]👤 사용자:[/yellow] {user_msg}")
        result = await agent.run(user_msg, thread=thread)
        console.print(f"[cyan]🤖 에이전트:[/cyan] {result.text}")

    console.print("\n[dim]💡 같은 thread를 사용했기 때문에 에이전트가 이전 대화를 기억합니다.[/dim]")


async def demo_multi_session(agent):
    """멀티 세션: 서로 다른 사용자의 독립적 대화"""
    console.print(Panel.fit(
        "[bold magenta]멀티 세션 데모[/bold magenta]\n"
        "각 사용자는 독립적인 Thread를 가짐",
        border_style="magenta"
    ))

    # 사용자 A 세션
    thread_a = agent.get_new_thread()
    # 사용자 B 세션
    thread_b = agent.get_new_thread()

    console.print("\n[bold]사용자 A[/bold]")
    r_a1 = await agent.run("저는 뉴욕 출장 담당자입니다.", thread=thread_a)
    console.print(f"[yellow]A:[/yellow] 저는 뉴욕 출장 담당자입니다.")
    console.print(f"[cyan]에이전트 (A세션):[/cyan] {r_a1.text}\n")

    console.print("[bold]사용자 B[/bold]")
    r_b1 = await agent.run("저는 서울 출장 담당자입니다.", thread=thread_b)
    console.print(f"[yellow]B:[/yellow] 저는 서울 출장 담당자입니다.")
    console.print(f"[cyan]에이전트 (B세션):[/cyan] {r_b1.text}\n")

    console.print("[bold]사용자 A (계속)[/bold]")
    r_a2 = await agent.run("저 담당 도시가 어디라고 했죠?", thread=thread_a)
    console.print(f"[yellow]A:[/yellow] 저 담당 도시가 어디라고 했죠?")
    console.print(f"[cyan]에이전트 (A세션):[/cyan] {r_a2.text}")

    console.print("\n[dim]💡 A와 B의 세션이 완전히 분리되어 서로의 대화에 영향을 주지 않습니다.[/dim]")


async def main():
    console.print(Panel.fit(
        "[bold]Lab 03: 메모리 및 대화 상태 관리[/bold]",
        border_style="blue"
    ))

    from agent_framework.azure import AzureAIClient
    from azure.identity import DefaultAzureCredential

    client = AzureAIClient(
        endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
        model_deployment_name=os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "gpt-4o"),
        credential=DefaultAzureCredential()
    )

    agent = client.as_agent(
        name="travel-agent",
        instructions="""
        당신은 출장 계획을 도와주는 AI 어시스턴트입니다.
        호텔 검색과 출장 정책 조회 도구를 활용하세요.
        이전 대화 내용을 항상 참고하여 일관된 답변을 제공하세요.
        한국어로 답변하세요.
        """,
        tools=[search_hotels, get_travel_policy]
    )

    await demo_short_term_memory(agent)
    await demo_multi_session(agent)

    # 메모리 유형 요약
    table = Table(title="\n메모리 유형 비교", border_style="blue")
    table.add_column("유형")
    table.add_column("범위")
    table.add_column("저장소")
    table.add_column("활용 사례")

    table.add_row("단기 메모리", "세션 내", "AgentThread (인메모리)", "현재 대화 맥락 유지")
    table.add_row("장기 메모리", "세션 간", "벡터 DB (Cosmos DB 등)", "사용자 선호도, 이력")

    console.print(table)
    console.print("\n[bold green]✅ Lab 03 완료![/bold green]")


if __name__ == "__main__":
    asyncio.run(main())
