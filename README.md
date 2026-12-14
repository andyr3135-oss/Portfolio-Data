# 포트폴리오 공개용 기록

ChatGPT 프로젝트에서 최신화 요청을 받으면 projects.json의 id와 timeline.json의 project를 연결한다. recorded_on은 기록을 정리한 날짜다. 개발 완료일로 추정하지 않는다. 기존 웹사이트 디자인과 수동 작성 내용을 보존하고 동일 프로젝트·기록일·제목의 중복을 피한다. 기술 목록은 stack에서 집계한다. 검증 범위와 미검증 항목을 유지한다. 접근할 수 없는 자료나 결과는 추정하지 않는다.

## ChatGPT 프로젝트 지침

사용자가 “최신화”라고 요청하면 GitHub의 andyr3135-oss/Portfolio-Data 기본 브랜치에서 projects.json과 timeline.json을 다시 읽는다. 프로젝트 소개와 기술 목록은 projects.json을 기준으로 갱신한다. 타임라인은 project와 commit 조합으로 중복을 제거하고 commit이 없으면 기록일과 제목을 사용한다. 같은 날짜에는 파일 순서를 유지한다. 커밋 날짜는 개발 기록일이다. 구성 변경이나 파일 수를 기능 완성 또는 성과로 해석하지 않는다. 기존 포트폴리오의 디자인과 직접 작성한 문구를 보존하고 변경 요약을 제시한다. 편집할 웹사이트 파일이 없으면 반영할 문안과 변경분을 제공한다. 공개 페이지에는 비공개 저장소 주소와 커밋 식별자를 노출하지 않는다.

## Network.Log 로드맵

최신화할 때 roadmap.json도 함께 읽는다. 배열의 project는 projects.json의 id 및 timeline.json의 project에 대응한다. phases는 표시 순서이며 단계와 기능은 각각 id로 식별한다. M 제품군의 계획은 LAC에 연결된 확장 범위다. 독립 출시 실적으로 집계하지 않는다.

- planned는 예정, in_progress는 개발 중, testing은 구현 후 검증 중, completed는 명시된 범위에서 구현과 검증을 마친 상태다. 완료 기능에는 evidence를 기록하고 단계 완료에는 모든 기능과 completion_criteria 충족을 요구한다.
- 계획·순서·범위·검증 결과가 바뀌면 해당 항목과 상위 상태, updated_on을 함께 갱신한다. updated_on은 기록 갱신일이다. confirmed_completion_date는 확정된 일정이 있을 때만 YYYY-MM-DD로 추가한다.
- 타임라인의 커밋과 파일 수로 완료를 추정하지 않는다. 기존 소개, 기술 목록, 타임라인의 연결·중복 제거·비공개 정보 제외 규칙을 유지한다.
