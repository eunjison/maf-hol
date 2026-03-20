"""
Lab 00 - Azure AI Foundry 연결 테스트
"""
import asyncio
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

load_dotenv()
console = Console()


async def test_connection():
    console.print(Panel.fit(
        "[bold blue]Microsoft Agent Framework HOL[/bold blue]\n"
        "Azure AI Foundry 연결 테스트",
        border_style="blue"
    ))

    # 환경 변수 확인
    endpoint = os.getenv("AZURE_AI_PROJECT_ENDPOINT")
    model = os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME")

    if not endpoint or "<your-resource>" in endpoint:
        console.print("[red]❌ .env 파일의 AZURE_AI_PROJECT_ENDPOINT를 설정하세요.[/red]")
        console.print("   labs/lab00-setup/README.md 를 참고하세요.")
        return False

    console.print(f"[cyan]📡 엔드포인트:[/cyan] {endpoint[:60]}...")
    console.print(f"[cyan]🤖 모델:[/cyan] {model}")

    try:
        from agent_framework.azure import AzureAIClient
        from azure.identity import DefaultAzureCredential

        agent_name = os.getenv("AZURE_AI_AGENT_NAME", "maf-hol-agent")

        console.print("\n[yellow]연결 중...[/yellow]")

        client = AzureAIClient(
            endpoint=endpoint,
            model_deployment_name=model,
            agent_name=agent_name,
            credential=DefaultAzureCredential()
        )

        agent = client.as_agent(
            instructions="You are a helpful assistant. Reply briefly in Korean."
        )

        result = await agent.run("안녕하세요! 간단히 인사해 주세요.")

        console.print("\n[green]✅ Azure AI Foundry 연결 성공![/green]")
        console.print(Panel(
            f"[bold]모델 응답:[/bold]\n{result.text}",
            title="테스트 결과",
            border_style="green"
        ))

        await client.close()
        return True

    except ImportError as e:
        console.print(f"[red]❌ 패키지 설치 오류: {e}[/red]")
        console.print("   pip install 'agent-framework[azure-ai]' --pre 실행 후 재시도")
        return False
    except Exception as e:
        console.print(f"[red]❌ 연결 오류: {e}[/red]")
        console.print("\n[yellow]확인 사항:[/yellow]")
        console.print("  1. .env 파일의 엔드포인트가 올바른지 확인")
        console.print("  2. 'az login' 로그인 여부 확인")
        console.print("  3. Azure AI Foundry에서 모델 배포 완료 여부 확인")
        return False


if __name__ == "__main__":
    asyncio.run(test_connection())
