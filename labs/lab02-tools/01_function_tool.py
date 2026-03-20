"""
Lab 02-1: 함수(Function)를 도구(Tool)로 등록하기
LLM이 상황에 따라 적절한 도구를 자동 선택합니다.
"""
import asyncio
import os
import random
from datetime import datetime
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

load_dotenv()
console = Console()


# ─── 도구로 사용할 함수 정의 ────────────────────────────────
# 타입 힌트와 docstring이 LLM에게 도구 설명을 제공합니다!

def get_weather(location: str) -> str:
    """
    지정된 도시의 현재 날씨 정보를 반환합니다.

    Args:
        location: 날씨를 조회할 도시 이름 (예: 서울, 부산)
    """
    # 실제 구현에서는 날씨 API를 호출합니다
    weather_data = {
        "서울": ("맑음", 23, 60),
        "부산": ("흐림", 20, 75),
        "제주": ("비", 18, 85),
        "대구": ("맑음", 27, 45),
    }
    condition, temp, humidity = weather_data.get(
        location, ("알 수 없음", random.randint(15, 30), random.randint(40, 90))
    )
    return f"{location} 날씨: {condition}, 기온 {temp}°C, 습도 {humidity}%"


def get_current_time(timezone: str = "Asia/Seoul") -> str:
    """
    현재 날짜와 시간을 반환합니다.

    Args:
        timezone: 타임존 (기본값: Asia/Seoul)
    """
    now = datetime.now()
    return f"현재 시간: {now.strftime('%Y년 %m월 %d일 %H:%M:%S')} ({timezone})"


def calculate(expression: str) -> str:
    """
    수학 식을 계산합니다.

    Args:
        expression: 계산할 수식 (예: "2 + 3 * 4")
    """
    try:
        # 안전한 계산을 위해 제한된 eval 사용
        allowed = set('0123456789+-*/.() ')
        if all(c in allowed for c in expression):
            result = eval(expression)
            return f"{expression} = {result}"
        return "허용되지 않는 문자가 포함되어 있습니다."
    except Exception as e:
        return f"계산 오류: {str(e)}"


async def main():
    console.print(Panel.fit(
        "[bold]Lab 02-1: 함수 도구 등록[/bold]",
        border_style="cyan"
    ))

    from agent_framework.azure import AzureAIClient
    from azure.identity import DefaultAzureCredential

    client = AzureAIClient(
        endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
        model_deployment_name=os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "gpt-4o"),
        credential=DefaultAzureCredential()
    )

    # ─── 도구를 포함한 에이전트 생성 ────────────────────────
    agent = client.as_agent(
        name="tool-agent",
        instructions="""
        당신은 유용한 AI 어시스턴트입니다.
        사용자의 질문에 답하기 위해 필요한 도구를 적극 활용하세요.
        한국어로 친절하게 답변하세요.
        """,
        tools=[get_weather, get_current_time, calculate]  # 도구 등록!
    )

    console.print("\n[cyan]🔧 등록된 도구:[/cyan]")
    console.print("  • get_weather — 날씨 조회")
    console.print("  • get_current_time — 현재 시간")
    console.print("  • calculate — 수학 계산")

    # 도구가 자동으로 선택되는지 확인
    test_questions = [
        "서울 날씨 어때요?",
        "지금 몇 시예요?",
        "1234 * 5678 계산해줘",
        "부산이랑 제주도 날씨를 비교해줘",  # 두 번의 도구 호출!
    ]

    for question in test_questions:
        console.print(f"\n[yellow]❓ 질문:[/yellow] {question}")
        result = await agent.run(question)
        console.print(f"[green]💬 응답:[/green] {result.text}")

    console.print("\n[bold green]✅ Lab 02-1 완료![/bold green]")
    console.print("[dim]💡 LLM이 질문을 분석하여 자동으로 적절한 도구를 선택했습니다.[/dim]")


if __name__ == "__main__":
    asyncio.run(main())
