#!/bin/bash
set -e

echo "=================================================="
echo " Microsoft Agent Framework HOL - 환경 설정 시작"
echo "=================================================="

# pip 업그레이드
pip install --upgrade pip

# MAF 및 의존성 설치
echo ""
echo "📦 Microsoft Agent Framework 설치 중..."
pip install "agent-framework[azure-ai]" --pre
pip install python-dotenv rich jupyter ipykernel opentelemetry-sdk opentelemetry-exporter-otlp azure-identity

# Jupyter 커널 등록
python -m ipykernel install --user --name maf-hol --display-name "MAF HOL (Python 3.11)"

# .env 파일 생성 (없는 경우)
if [ ! -f ".env" ]; then
  cp .env.example .env
  echo ""
  echo "⚙️  .env 파일이 생성되었습니다."
  echo "    Azure AI Foundry 정보를 .env 파일에 입력하세요."
fi

echo ""
echo "=================================================="
echo " ✅ 환경 설정 완료!"
echo ""
echo " 다음 단계:"
echo " 1. .env 파일을 열어 Azure 설정 입력"
echo " 2. labs/lab00-setup/README.md 참고"
echo "=================================================="
