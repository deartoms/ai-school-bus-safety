# 통학이 | AI 통학버스 미하차 교차검증·안전관리 시스템

> YOLO 기반 승하차 인원 검증과 실시간 관리자 모니터링을 결합한 통학버스 안전관리 팀 프로젝트

## 1. 프로젝트 소개

통학버스 운행 시작과 종료 시 촬영한 차량 내부 사진을 분석하여 잔류 인원 의심 상황을 감지하고, 기사·관리자·학부모에게 필요한 정보를 전달하는 서비스입니다. 관리자는 웹에서 운행 현황, 경고, 학생 배정 및 출결을 통합 관리할 수 있습니다.

AI는 안전 확인을 보조하며, 기사의 직접적인 차량 내부 확인을 대체하지 않습니다.

- 프로젝트 형태: 4인 팀 프로젝트
- 개인 담당: ERD 설계, 관리자 웹 전체 개발, API·SSE 연동, 테스트 및 문서화
- 저장소 범위: API 서버 및 관리자 웹 (Flutter 앱은 별도 팀 저장소)

## 2. 개인 기여

| 영역 | 구현 및 담당 내용 |
| --- | --- |
| 데이터 설계 | ERD 설계 및 사용자·학생·차량·운행·경고 간 관계 정의 |
| 관리자 웹 | HTML, CSS, JavaScript 기반 전체 화면 개발 및 UI/UX 개선 |
| 대시보드 | 운행 현황 및 경고 상태 모니터링 화면 구현 |
| 운행·경고 관리 | 목록 및 상세 화면, 경고 확인과 처리 기능 연동 |
| 학생·보호자 관리 | 학생·보호자 정보 관리, 자녀 연결 요청 승인·거절 화면 구현 |
| 차량·출결 관리 | 버스 및 학생 배정, 출결 관리 화면 구현 |
| 시스템 연동 | FastAPI API 연동, SSE 실시간 데이터 반영, API 테스트 및 오류 해결 |
| 문서화 | 프로젝트 문서 및 발표 자료 작성 |

## 3. 기술 스택

| 구분 | 기술 |
| --- | --- |
| 관리자 웹 | HTML, CSS, JavaScript |
| Backend | Python, FastAPI, Uvicorn, APScheduler |
| Database | MySQL, SQLAlchemy, PyMySQL |
| 실시간 통신 | Server-Sent Events (SSE) |
| 인증 | JWT, bcrypt, Google 로그인 |
| AI (팀 구현) | Ultralytics YOLO, Google Gemini, RAG |
| 모바일·알림 (팀 구현) | Flutter, Firebase Cloud Messaging |

## 4. 시스템 구성

```mermaid
flowchart LR
    A[기사 앱] --> B[FastAPI 서버]
    P[학부모 앱] <--> B
    W[관리자 웹] <--> B
    B <--> D[(MySQL)]
    B --> Y[YOLO 인원 감지]
    B <--> G[Gemini / RAG]
    B --> F[FCM 푸시]
    B -->|SSE| W
    F --> A
    F --> P
```

기사 앱에서 승차·종점 사진을 전송하면 서버가 인원 감지 및 미하차 의심 여부를 판정합니다. 관리자 웹은 API를 통해 운행·경고 정보를 조회하고 SSE를 통해 변경 사항을 실시간으로 반영합니다.

## 5. 관리자 웹 주요 기능

| 화면 | 주요 기능 |
| --- | --- |
| 대시보드 | 운행 및 경고 현황, 미출발 알림 확인 |
| 운행 관리 | 운행 목록 및 상세 정보, 승하차 인원과 운행 상태 확인 |
| 경고 관리 | 미하차 의심·확인 필요 경고, AI 분석 및 대응 수칙 확인, 처리 상태 관리 |
| 학생·보호자 관리 | 등록 정보 및 연결 관계 확인 |
| 버스·배정 관리 | 차량 정보, 학생 배정 및 출발 예정 시각 관리 |
| 출결 관리 | 날짜별 결석 현황 확인 |
| 자녀 연결 요청 | 보호자의 연결 요청 승인·거절 |

### 구현 관점

- **실시간 상태 반영:** SSE 이벤트를 관리자 웹에 연동하여 운행·경고 변경 사항을 확인할 수 있도록 구성했습니다.
- **업무 흐름 중심 UI:** 대시보드에서 목록과 상세 화면으로 이어지는 관리 흐름을 구성하고 화면의 정보 배치와 사용성을 개선했습니다.
- **API 연동 및 검증:** 서버 응답과 화면 표시 간의 연결을 점검하고 API 테스트 및 오류 해결을 수행했습니다.

## 6. ERD 설계

서비스의 사용자, 학생, 차량, 운행, 출결, 경고 및 알림 데이터를 관계형 구조로 설계했습니다.

| 데이터 영역 | 주요 테이블 |
| --- | --- |
| 계정·학생 관계 | `users`, `students`, `guardians`, `child_requests` |
| 차량·배정 | `buses`, `bus_students`, `trip_schedules` |
| 운행·출결 | `trips`, `attendances`, `trip_student_attendances` |
| 안전 확인 | `boarding_events`, `alerts`, `event_images` |
| 알림 | `notifications`, `push_tokens` |

위 표는 주요 테이블 중심의 요약이며 전체 물리 스키마는 ORM 모델을 참고할 수 있습니다.

## 7. 프로젝트 성과 (팀 전체)

| 평가 항목 | 목표 | 결과 |
| --- | --- | --- |
| 인원 카운트 정확도 (±1명 이내) | 80% 이상 | 98.5% (66장) |
| 인원 수 정확 일치율 | — | 83.3% (66장) |
| 미하차 감지율 | 90% 이상 | 90.7% (43장 중 39장) |
| 서버 기능 테스트 | — | 44개 항목 통과 |

학습·평가에는 성인 팀원이 시연 차량에서 직접 촬영한 사진 216장을 사용했습니다. 누운 자세와 매우 어두운 사진에서 감지 누락 사례가 있었습니다.

위 결과는 기존 팀 프로젝트 평가 기록이며, 개인 모델 학습 성과나 포트폴리오 복사본의 재실행 결과가 아닙니다.

## 8. 디렉터리 구조

```text
core/          인증 및 공통 설정
database/      DB 연결 및 초기화
models/        SQLAlchemy ORM 모델
routers/       FastAPI 라우터
services/      인원 감지, 경고, AI, 알림 서비스
migrations/    DB 마이그레이션
knowledge/     RAG 지식 문서 영역
web/           관리자 웹
tests/        서버 테스트
main.py        서버 진입점
seed_admin.py  초기 관리자 생성
.env.example   환경변수 예시
```

## 9. 로컬 실행 방법

Python과 MySQL이 설치된 환경에서 실행합니다.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

MySQL에서 데이터베이스를 생성합니다.

```sql
CREATE DATABASE bus_safety DEFAULT CHARACTER SET utf8mb4;
```

`.env`에 DB 접속 정보와 새 JWT 비밀키, 위치 암호화 키를 설정합니다. 키는 아래 명령으로 각각 생성할 수 있습니다. 생성한 값은 공개하지 않습니다.

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

모델 가중치가 없는 로컬 시연 환경에서는 `DETECTOR_MODE=mock`을 설정합니다. 이 모드는 실제 AI 감지가 아닌 시연용이며 안전 판단에 사용하면 안 됩니다. Gemini 및 Firebase 인증정보는 필요한 경우 별도로 설정합니다.

```powershell
python seed_admin.py
python main.py
```

관리자 생성 시 이메일과 비밀번호를 직접 입력합니다.

- 관리자 웹: http://localhost:8000/admin/
- Swagger: http://localhost:8000/docs
- 상태 확인: http://localhost:8000/health

## 10. 저장소 범위 및 제한 사항

- 실제 환경변수, 인증 파일, 업로드 사진 및 YOLO 가중치는 버전 관리 대상에서 제외합니다.
- 실제 YOLO 추론에는 별도로 확보한 학습 모델이 필요합니다.
- 원본 학습 사진은 비공개 자료이며 이 저장소에 포함하지 않습니다.
- 실제 운영에는 HTTPS, 개인정보 보호 및 인증 설정에 대한 추가 검토가 필요합니다.
- 기존 팀 기술 문서는 [README_TEAM.md](README_TEAM.md)를 참고합니다.

---

## 관리자 웹 구현 화면

### 대시보드
![대시보드](docs/images/dashboard.png)

### 운행 관리
![운행 관리](docs/images/trips.png)

<details>
<summary>운행 상세 화면</summary>

![운행 상세 1](docs/images/trip-detail1.png)
![운행 상세 2](docs/images/trip-detail2.png)

</details>

### 경고 관리
![경고 관리](docs/images/alert.png)
![경고 상세](docs/images/alert-detail.png)

### 출결 관리
![출결 관리](docs/images/attendance.png)

### 기타 관리자 기능

<details>
<summary>자녀 연결 요청 관리</summary>

![자녀 연결 요청](docs/images/child-request.png)

</details>

<details>
<summary>학생 및 보호자 관리</summary>

![학생 및 보호자 관리 1](docs/images/guardians1.png)
![학생 및 보호자 관리 2](docs/images/guardians2.png)
![학생 및 보호자 관리 3](docs/images/guardians3.png)

</details>

<details>
<summary>버스 및 학생 배정 관리</summary>

![버스 배정 1](docs/images/bus-assignment1.png)
![버스 배정 2](docs/images/bus-assignment2.png)
![버스 배정 3](docs/images/bus-assignment3.png)

</details>

<details>
<summary>로그인 및 비밀번호 변경</summary>

![로그인](docs/images/login.png)
![비밀번호 변경](docs/images/change-password.png)

</details>

## ERD 설계

![ERD](docs/images/erd.png)

