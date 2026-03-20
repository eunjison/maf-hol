"""
Lab 02-3: 사람 승인(Human Approval) — 중요한 작업 전 확인
엔터프라이즈 환경에서 위험한 작업을 안전하게 처리합니다.
"""
import asyncio
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm

load_dotenv()
console = Console()


# ─── 승인이 필요한 도구들 ───────────────────────────────────

def send_email(to: str, subject: str, body: str) -> str:
    """
    이메일을 발송합니다. (승인 필요)

    Args:
        to: 수신자 이메일 주소
        subject: 이메일 제목
        body: 이메일 본문
    """
    # 실제 환경에서는 이메일 API를 호출
    console.print(f"\n[dim]📧 이메일 발송됨: {to} / {subject}[/dim]")
    return f"이메일이 {to}에게 성공적으로 발송되었습니다."


def delete_record(table: str, record_id: str) -> str:
    """
    데이터베이스에서 레코드를 삭제합니다. (승인 필요)

    Args:
        table: 테이블 이름
        record_id: 삭제할 레코드 ID
    """
    console.print(f"\n[dim]🗑️ 레코드 삭제됨: {table}/{record_id}[/dim]")
    return f"{table} 테이블의 레코드 {record_id}가 삭제되었습니다."


def get_customer_info(customer_id: str) -> str:
    """
    고객 정보를 조회합니다.

    Args:
        customer_id: 고객 ID
    """
    # 승인 없이 조회 가능한 도구
    return f"고객 {customer_id}: 홍길동, 서울시 강남구, 010-1234-5678"


class HumanApprovalMiddleware:
    """사람 승인이 필요한 도구 실행 전 확인을 요청하는 미들웨어"""

    APPROVAL_REQUIRED = ["send_email", "delete_record"]

    async def on_tool_call(self, tool_name: str, args: dict) -> bool:
        """도구 호출 전 승인 확인"""
        if tool_name not in self.APPROVAL_REQUIRED:
            return True  # 승인 불필요 → 즉시 실행

        console.print(Panel(
            f"[bold yellow]⚠️ 승인 요청[/bold yellow]\n\n"
            f"도구: [cyan]{tool_name}[/cyan]\n"
            f"인자: {args}",
            border_style="yellow"
        ))

        approved = Confirm.ask("이 작업을 승인하시겠습니까?")
        return approved


async def main():
    console.print(Panel.fit(
        "[bold]Lab 02-3: 사람 승인(Human Approval)[/bold]",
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
        name="approval-agent",
        instructions="""
        당신은 고객 서비스 에이전트입니다.
        고객 정보 조회, 이메일 발송, 레코드 삭제 작업을 수행할 수 있습니다.
        한국어로 답변하세요.
        """,
        tools=[get_customer_info, send_email, delete_record]
    )

    console.print("\n[cyan]🔐 승인 필요 도구:[/cyan] send_email, delete_record")
    console.print("[cyan]✅ 승인 불필요 도구:[/cyan] get_customer_info\n")

    # 승인 불필요 작업
    console.print("[bold]테스트 1: 고객 정보 조회 (승인 불필요)[/bold]")
    r1 = await agent.run("고객 ID C001의 정보를 알려주세요.")
    console.print(f"[green]응답:[/green] {r1.text}\n")

    # 승인 필요 작업
    console.print("[bold]테스트 2: 이메일 발송 (승인 필요)[/bold]")
    console.print("[dim]에이전트가 이메일 발송을 시도합니다...[/dim]")
    r2 = await agent.run(
        "고객 C001에게 '서비스 업데이트 안내' 제목으로 "
        "'안녕하세요, 서비스가 업데이트되었습니다.'라는 내용의 이메일을 보내주세요."
    )
    console.print(f"[green]응답:[/green] {r2.text}")

    console.print("\n[bold green]✅ Lab 02-3 완료![/bold green]")
    console.print("[dim]💡 엔터프라이즈에서는 중요한 작업에 항상 Human-in-the-loop를 추가하세요.[/dim]")


if __name__ == "__main__":
    asyncio.run(main())
