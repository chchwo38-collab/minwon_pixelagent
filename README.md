# Multi-Agent Event-Driven Monitoring System

본 프로젝트는 특정 모델에 종속된 기존 시각화 툴(Pixel Agents)의 메커니즘을 분석하고, 이를 **파이썬 기반의 범용 멀티 에이전트 모니터링 시스템**으로 재구축한 결과물입니다.

## 핵심 기술
- **Event-Driven Architecture:** 파이썬 에이전트의 상태 변화를 JSON 이벤트로 직렬화하여 웹소켓(Socket.IO)을 통해 실시간 전송.
- **Async Execution:** 멀티 스레딩을 활용해 AI 작업과 UI 렌더링을 비동기로 처리.
- **Custom Agent Interface:** OpenRouter API를 연동하여 자유로운 모델 교체 가능.

## 실행 방법
1. pip install -r requirements.txt
2. python app.py 실행
3. 웹 브라우저 접속 (http://127.0.0.1:5000)