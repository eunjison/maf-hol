#!/bin/bash
# =============================================================
# MAF HOL - 전체 Lab 실행 스크립트
# 사용법: bash scripts/run_all_labs.sh
# =============================================================

set -e

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
CYAN='\033[0;36m'
NC='\033[0m'

echo -e "${CYAN}"
echo "=================================================="
echo " Microsoft Agent Framework HOL"
echo " 전체 Lab 실행 스크립트"
echo "=================================================="
echo -e "${NC}"

# .env 파일 확인
if [ ! -f ".env" ]; then
    echo -e "${RED}❌ .env 파일이 없습니다.${NC}"
    echo "   cp .env.example .env 실행 후 Azure 정보를 입력하세요."
    exit 1
fi

# Azure 로그인 확인
if ! az account show &>/dev/null; then
    echo -e "${YELLOW}⚠️ Azure 로그인이 필요합니다.${NC}"
    az login --use-device-code
fi

echo -e "${GREEN}✅ 환경 확인 완료${NC}\n"

LABS=(
    "labs/lab00-setup/test_connection.py:Lab 00 - 연결 테스트"
    "labs/lab01-first-agent/01_basic_agent.py:Lab 01-1 - 기본 에이전트"
    "labs/lab01-first-agent/02_thread_agent.py:Lab 01-2 - 스레드 에이전트"
    "labs/lab02-tools/01_function_tool.py:Lab 02-1 - 함수 도구"
    "labs/lab03-memory/memory_demo.py:Lab 03 - 메모리"
    "labs/lab04-sequential/sequential_pattern.py:Lab 04 - 순차 패턴"
    "labs/lab05-concurrent/concurrent_pattern.py:Lab 05 - 동시 패턴"
    "labs/lab06-handoff/handoff_pattern.py:Lab 06 - 핸드오프 패턴"
    "labs/lab07-groupchat/groupchat_pattern.py:Lab 07 - 그룹 채팅"
    "labs/lab08-magentic/magentic_pattern.py:Lab 08 - Magentic"
    "labs/lab09-enterprise/enterprise_ready.py:Lab 09 - 엔터프라이즈"
    "labs/lab10-golden-path/golden_path.py:Lab 10 - Golden Path"
)

PASS=0
FAIL=0

for lab_info in "${LABS[@]}"; do
    IFS=':' read -r script_path lab_name <<< "$lab_info"

    echo -e "${CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${YELLOW}▶ ${lab_name}${NC}"

    if python "$script_path" 2>&1; then
        echo -e "${GREEN}✅ ${lab_name} 완료${NC}"
        ((PASS++))
    else
        echo -e "${RED}❌ ${lab_name} 실패${NC}"
        ((FAIL++))
    fi

    echo ""
done

echo -e "${CYAN}=================================================="
echo " 실행 결과 요약"
echo -e "=================================================="
echo -e " ✅ 성공: ${PASS}개"
echo -e " ❌ 실패: ${FAIL}개"
echo -e "==================================================${NC}"
