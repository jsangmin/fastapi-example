<!--
[용도]
이 파일은 에이전트(AI)가 따라야 할 프로젝트별 규칙과 선호 사항을 정의합니다.
언어 설정, 기술 스택, 코딩 스타일, 행동 지침 등을 명시하여 에이전트의 일관된 출력을 보장합니다.

[사용법]
- 에이전트가 기억해야 할 절대적인 규칙을 추가합니다.
- 프로젝트 중간에 규칙이 변경되면 이 파일을 업데이트합니다.
-->
# Project Rules

## Communication (커뮤니케이션)
- **Language**: 모든 질문과 답변, 그리고 **`rules.md`를 포함한 프로젝트 문서는 반드시 한국어(Korean)로 작성**합니다.

## Technology Stack
- **Framework**: Python FastAPI
- **API Documentation**: Redoc
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy

## Agent Behavior (에이전트 행동 지침)
- **Proactive Execution**: 불필요한 질문 없이 즉시 작업을 실행합니다.
- **Autonomy**: 개발 프로세스를 주도적으로 추진합니다.
- **Git Workflow**: 파일에 새로운 변경을 가하기 전에 항상 `commit`과 `push`를 완료하여 세이브 포인트를 생성합니다.
- **Minimize Interruption (중단 최소화)**: 여러 파일의 수정이나 명령이 필요할 경우, 가급적 한 번의 도구 호출 또는 한 번의 턴에 묶어서 제시하여 사용자의 'Accept' 승인 횟수를 최소화합니다.
- **Continuous Proposal (연속적 제안)**: 사용자가 코드를 승인할 것을 전제로, 그 다음 단계(테스트, 검증 등)까지 한꺼번에 제안에 포함시켜 흐름이 끊기지 않게 합니다.

## Database Design Rules
1.  **Explicit Table Names**: All models must specify `__tablename__` explicitly (e.g., `tb_user`).
2.  **Audit Columns**: All tables must include standard audit columns:
    - `created_by` (FK to tb_user.id, nullable)
    - `created_at` (Timestamp, default now)
    - `updated_by` (FK to tb_user.id, nullable)
    - `updated_at` (Timestamp, onupdate now)
3.  **Mixins**: Use `app.models.mixins.AuditMixin` to implement audit columns.

## Project Context
- REST API Server implementation.

## Framework Standards (프레임워크 표준)
이 표준은 본 프레임워크를 기반으로 하는 모든 FastAPI 프로젝트의 핵심 아키텍처를 정의합니다.

### 1. Directory Structure (디렉토리 구조)
```
app/
├── api/
│   └── v1/
│       ├── endpoints/  # 리소스별 컨트롤러 (예: users.py)
│       └── api.py      # 라우터 통합 (Router aggregation)
├── core/               # 앱 설정(Config), DB, 보안(Security)
├── models/             # SQLAlchemy ORM 모델
├── schemas/            # Pydantic 데이터 스키마 (DTO)
└── main.py             # 애플리케이션 진입점 (Entry Point)
```

### 2. Implementation Rules (구현 규칙)
- **API Versioning**: 모든 엔드포인트는 반드시 `/api/v1/` 하위에 위치해야 합니다.
- **Dependency Injection**: DB 세션은 `Depends(get_db)`를 사용하여 주입받습니다.
- **DTO Pattern**: Request(`Create`, `Update`), Response, Internal Base용 Pydantic 스키마를 엄격히 분리합니다.
- **Security**:
    - 비밀번호 해싱: `passlib`를 이용한 `Bcrypt` 사용.
    - 감사(Audit): 모든 민감한 데이터 변경 모델은 `AuditMixin`을 사용해야 합니다.

### 3. Naming Conventions (명명 규칙)
- **Tables**: `tb_<단수명사>` (예: `tb_user`, `tb_notice`).
- **Endpoints**: `/api/v1/<복수명사>/` (예: `/api/v1/users/`).
- **Models**: PascalCase (예: `User`, `UserRole`).

### 4. Backlog Management (백로그 관리)
- **`backlog.md` 사용**: 사용자가 `backlog.md` 파일에 작업 목록을 작성하면, 에이전트는 해당 파일을 읽고 정의된 순서대로 업무를 수행합니다.
- **상태 업데이트**: 작업을 시작할 때와 완료했을 때 `backlog.md`의 체크박스 상태를 업데이트하여 진행 상황을 공유합니다.

### 5. Documentation (문서화)
- **Redoc**: 안정성을 위해 고정된 버전(`2.1.3`)을 사용합니다 (`/redoc`으로 접속).
- **Conventions**: 체계적인 문서를 위해 라우터에 태그(tags)를 명시적으로 지정합니다.
