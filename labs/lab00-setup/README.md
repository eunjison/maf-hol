# Lab 00 — 환경 설정 및 Azure AI Foundry 준비

## 🎯 학습 목표
- GitHub Codespaces 환경 확인
- Azure AI Foundry 프로젝트 생성 및 모델 배포
- `.env` 설정 완료 후 연결 테스트

---

## Step 1. Azure AI Foundry 프로젝트 만들기

### 1-1. Azure Portal 접속
1. [https://ai.azure.com](https://ai.azure.com) 접속
2. **새 프로젝트 만들기** 클릭

### 1-2. 모델 배포
1. 왼쪽 메뉴 → **모델 + 엔드포인트** → **모델 배포**
2. `gpt-4o` 또는 `gpt-4.1` 선택 후 배포
3. 배포 이름 기록 (예: `gpt-4o`)

### 1-3. 엔드포인트 확인
1. 왼쪽 메뉴 → **개요**
2. **라이브러리 > Foundry** 섹션에서 엔드포인트 복사
   ```
   https://<resource>.services.ai.azure.com/api/projects/<project>
   ```

---

## Step 2. .env 파일 설정

```bash
# .env.example을 .env로 복사
cp .env.example .env
```

`.env` 파일을 열고 아래 값 입력:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-resource>.services.ai.azure.com/api/projects/<your-project>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-4o
```

---

## Step 3. Azure CLI 로그인 (Codespaces)

```bash
az login --use-device-code
```

> 💡 터미널에 출력되는 코드를 복사하여 브라우저에서 인증하세요.

---

## Step 4. 연결 테스트

```bash
python labs/lab00-setup/test_connection.py
```

✅ 아래 메시지가 출력되면 성공:
```
✅ Azure AI Foundry 연결 성공!
✅ 모델 응답: Hello! I'm ready to help.
```

---

## 📚 참고 자료
- [Azure AI Foundry 문서](https://learn.microsoft.com/azure/ai-foundry/)
- [MAF 공식 문서](https://learn.microsoft.com/agent-framework/)
- [MAF GitHub](https://github.com/microsoft/agent-framework)
