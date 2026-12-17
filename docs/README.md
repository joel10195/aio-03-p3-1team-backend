# 백엔드 문서

멀티 에이전트 설계, 공고 수집·임베딩 갱신, 배포·장애 복구와 실제 실행 기록을 정리했다.

| 문서 | 내용 |
| --- | --- |
| [멀티 에이전트 아키텍처 설계서](01-multi-agent-architecture.md) | 역할별 입출력, 대화 조건, 검색·검증·재검색, 기록 저장 |
| [배포 및 장애 복구 보고서](02-deployment-and-recovery.md) | 컨테이너·요청 분산·복구 한도, 실제 EC2 장애 시험 |
| [파이프라인 구현 결과 보고서](03-cicd-results.md) | CI/CD, 결과 알림, 일일 수집·임베딩 갱신 |
| [검증 기록](evidence/README.md) | 에이전트·수집·EC2·CI/CD·알림별 증거 30개 |
| [통합 테스트 실행 방법](tools/README.md) | 실제 DB·LLM 통합 테스트의 실행 조건·명령 |
| [팀원별 역할과 주요 작업](team-contributions.md) | 담당 작업과 관련 커밋 |

검증 한계는 [배포·복구 보고서 9절](02-deployment-and-recovery.md#9-검증-범위와-한계)에 모았다. 실제 프론트 화면과 상담 입력 예시는 [프론트 사용 화면](https://github.com/joel10195/aio-03-p3-1team-frontend/blob/main/docs/screenshots/README.md)에서 확인할 수 있다.

## 문서 기준과 운영 설정

이 문서는 2026-12-17 [통합 제출본](https://github.com/encore-ai-campus/aio-03-p3-team1/tree/5744d7e9a4e0c2adef01fdd8c33a377e971f1096/docs)의 보고서와 증거를 가져와 개인 백엔드 레포의 경로에 맞췄다. 원본 테스트 버전·건수·결과는 유지했다. [source-history.json](source-history.json)은 통합 제출본을 구성한 프론트·백엔드 원본 버전 기록이다.

이 개인 레포의 `.github/workflows/`, Docker·배포 설정, 일일 수집 예약은 변경하지 않았다. 보고서에서 ‘통합 제출 저장소의 Actions 비활성화’라고 설명한 대상은 학원 제출 레포다. 개인 운영 레포의 Actions 설정은 그대로 유지한다.
