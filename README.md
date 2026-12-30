<p align="center">
  <img src="docs/screenshots/network-log-hero.png" alt="Network.Log 첫 화면: 아침 바다 위 지구본에 Cisco 네트워크부터 LLM Wiki까지 프로젝트 지점이 이어진다">
</p>

# Network.Log · 클라우드 보안 프로젝트

[PPT 모아 보기](#ppt-모아-보기) · [웹사이트 화면](#웹사이트-화면) · [현재 집중하는 작업](#현재-집중하는-작업) · [전체 진행 흐름](#전체-진행-흐름) · [공개 기록 관리](#공개-기록-관리) · [Claude 최신화 지침](#claude-최신화-지침) · [Network.Log 로드맵](#networklog-로드맵)

## PPT 모아 보기

표지를 누르면 PDF가 열립니다.

<table>
  <tr>
    <td align="center"><a href="docs/presentation/LLM-WIKI.pdf"><img src="docs/presentation/web/wiki/01.webp" alt="LLM WIKI PPT 표지, 누르면 PDF 열기" width="280"></a><br><b>LLM WIKI</b> · 19장<br><a href="docs/presentation/LLM-WIKI.pdf">바로 보기</a> · <a href="docs/presentation/LLM-WIKI.pptx?raw=true">PPT 내려받기</a></td>
    <td align="center"><a href="https://github.com/andyr3135-oss/LAC/blob/main/docs/presentation/PLAC.pdf"><img src="docs/presentation/web/plac/01.webp" alt="PLAC PPT 표지, 누르면 PDF 열기" width="280"></a><br><b>PLAC</b> · 9장<br><a href="https://github.com/andyr3135-oss/LAC/blob/main/docs/presentation/PLAC.pdf">바로 보기</a> · <a href="https://github.com/andyr3135-oss/LAC/raw/main/docs/presentation/PLAC.pptx">PPT 내려받기</a> · <a href="https://github.com/andyr3135-oss/LAC">저장소</a></td>
    <td align="center"><a href="https://github.com/andyr3135-oss/Terminal-Access-Center-TAC/blob/main/docs/presentation/PTAC.pdf"><img src="docs/presentation/web/ptac/01.webp" alt="PTAC PPT 표지, 누르면 PDF 열기" width="280"></a><br><b>PTAC</b> · 8장<br><a href="https://github.com/andyr3135-oss/Terminal-Access-Center-TAC/blob/main/docs/presentation/PTAC.pdf">바로 보기</a> · <a href="https://github.com/andyr3135-oss/Terminal-Access-Center-TAC/raw/main/docs/presentation/PTAC.pptx">PPT 내려받기</a> · <a href="https://github.com/andyr3135-oss/Terminal-Access-Center-TAC">저장소</a></td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/andyr3135-oss/Data-Studio/blob/main/docs/presentation/PDAS.pdf"><img src="docs/presentation/web/pdas/01.webp" alt="PDAS PPT 표지, 누르면 PDF 열기" width="280"></a><br><b>PDAS</b> · 9장<br><a href="https://github.com/andyr3135-oss/Data-Studio/blob/main/docs/presentation/PDAS.pdf">바로 보기</a> · <a href="https://github.com/andyr3135-oss/Data-Studio/raw/main/docs/presentation/PDAS.pptx">PPT 내려받기</a> · <a href="https://github.com/andyr3135-oss/Data-Studio">저장소</a></td>
    <td align="center"><a href="https://github.com/andyr3135-oss/IT-Operations-Center-ITOC/blob/main/docs/presentation/PIOC.pdf"><img src="docs/presentation/web/pioc/01.webp" alt="PIOC PPT 표지, 누르면 PDF 열기" width="280"></a><br><b>PIOC</b> · 12장<br><a href="https://github.com/andyr3135-oss/IT-Operations-Center-ITOC/blob/main/docs/presentation/PIOC.pdf">바로 보기</a> · <a href="https://github.com/andyr3135-oss/IT-Operations-Center-ITOC/raw/main/docs/presentation/PIOC.pptx">PPT 내려받기</a> · <a href="https://github.com/andyr3135-oss/IT-Operations-Center-ITOC">저장소</a></td>
    <td align="center"><a href="https://github.com/andyr3135-oss/dot-whale/blob/main/docs/presentation/dot-whale.pdf"><img src="docs/presentation/web/whale/01.webp" alt="dot-whale PPT 표지, 누르면 PDF 열기" width="280"></a><br><b>dot-whale</b> · 7장<br><a href="https://github.com/andyr3135-oss/dot-whale/blob/main/docs/presentation/dot-whale.pdf">바로 보기</a> · <a href="https://github.com/andyr3135-oss/dot-whale/raw/main/docs/presentation/dot-whale.pptx">PPT 내려받기</a> · <a href="https://github.com/andyr3135-oss/dot-whale">저장소</a></td>
  </tr>
</table>

## 웹사이트 메인

**인프라 개발 경험을 보안 제품의 검증 기준으로**

리눅스 관리 도구와 데이터 분석 도구를 만들며 같은 질문을 만났습니다. 화면에 0이 보일 때 무엇을 확인해야 할까요? 서비스 목록을 읽을 수 있었는지, 회선 사용률이 기준에 정확히 도달했는지에 따라 판단이 달라졌습니다. 개발 당시의 코드와 시험 결과를 개인 LLM Wiki에 연결하고, 이 경험으로 다음 제품을 설계합니다.

## 웹사이트 화면

2026-12-23에 게시본을 내려받아 찍었습니다. 이름과 연락처는 가렸습니다.

<table>
  <tr><th>개발 로드맵</th><th>야간 모드</th></tr>
  <tr>
    <td><img src="docs/screenshots/network-log-roadmap.png" alt="해도 모양의 개발 로드맵과 LAC 기반 구축, LLM Wiki 및 고도화 두 열"></td>
    <td><img src="docs/screenshots/network-log-night.png" alt="밤바다와 달, 도시 불빛이 보이는 지구본 첫 화면"></td>
  </tr>
  <tr><th>날짜별 기록</th><th>개인 LLM Wiki 구성도</th></tr>
  <tr>
    <td><img src="docs/screenshots/network-log-records.png" alt="9월부터 12월까지 기록 98건을 날짜별 점으로 표시한 달력"></td>
    <td><img src="docs/screenshots/network-log-llm-wiki.png" alt="네 제품의 기록이 다섯 질문 카드를 거쳐 공통 기준으로 이어지는 구성도"></td>
  </tr>
  <tr><th>기술</th><th>휴대폰 폭</th></tr>
  <tr>
    <td><img src="docs/screenshots/network-log-skills.png" alt="네트워크, 서버, 리눅스, 제품 개발, 데이터 검증 다섯 묶음의 기술 태그"></td>
    <td align="center"><img src="docs/screenshots/network-log-mobile.png" width="240" alt="390px 폭의 첫 화면"></td>
  </tr>
</table>

| 항목 | 사이트에 표시된 내용 | 이 저장소의 최신 기록 |
| --- | --- | --- |
| 개발 로드맵 | LAC 기반 구축과 LLM Wiki 및 고도화 두 열 | 같음 |
| 제품 이름 | LAC · TAC · Data Studio · ITOC | PLAC · PTAC · PDAS · PIOC. 네 제품이 같은 고래 심볼과 공통 색, 유리 메뉴를 쓴다. **사이트 반영 전** |
| TAC → PTAC | 세 번째 개발판, 시험 65건 | 탭과 화면 분할이 있는 SSH 작업 공간, 새 디자인, PIOC 요청에서 접속과 결과 회신, 시험 109건. **사이트 반영 전** |
| ITOC → PIOC | 시험 74건, 이전 메뉴의 화면 | 서버 장애 자동 접수, 엔지니어 레벨과 6등급 배지, PDAS로 여는 월간 보고서, AI 스킬 문지기와 PC 정기 점검, AI 모두 중단 단추, AI 보안 기록 한 화면, 위험한 순서의 승인 요청, 격리 환경 점검, 문지기 우회 차단, 도커 격리 환경, 시험 212건. 설정·당직·알림 화면 추가, 속도와 안정성, 추천 승인 보완. **사이트 반영 전** |
| LAC → PLAC | 자동 접수 없음 | 서비스 장애와 디스크·메모리 부족을 PIOC에 자동 접수, 다른 서버 감시. **사이트 반영 전** |
| Data Studio → PDAS | 수족관 없음 | 분석이 쌓이면 자라는 고래 수족관, PIOC 요청 기록으로 만드는 월간 보고서. **사이트 반영 전** |
| LLM Wiki | 원문 28개, 인용 74개, 내부 링크 46개 (12.21 기준) | 원문 58개, 인용 244개, 내부 링크 153개. 네 제품 비교와 공통 기준 5개 채택, 세 제품에 적용. **사이트 반영 전** |

사이트에 반영할 새 화면입니다. 서버와 사람, 요청은 모두 시험용입니다.

<table>
  <tr><th>PLAC 대시보드</th><th>PTAC 작업 공간</th></tr>
  <tr>
    <td><img src="docs/screenshots/plac-dashboard.png" alt="PLAC 대시보드: 자원 카드와 실시간 추이, 호스트 정보"></td>
    <td><img src="docs/screenshots/ptac-workspace.png" alt="PTAC: 서버 목록과 나란히 연 터미널"></td>
  </tr>
  <tr><th>PDAS 결론과 향후 계획</th><th>PIOC 관리자 운영 현황</th></tr>
  <tr>
    <td><img src="docs/screenshots/pdas-conclusion.png" alt="PDAS: 한 줄 결론과 강점, 약점"></td>
    <td><img src="docs/screenshots/itoc-control.png" alt="처리 중 요청 수, 승인 대기열, 담당자 근무와 오늘 당직"></td>
  </tr>
  <tr><th>PIOC 사원 요청 접수</th><th></th></tr>
  <tr>
    <td><img src="docs/screenshots/itoc-new.png" alt="사진 첨부와 자동 분류 미리보기가 있는 요청 접수 화면"></td>
    <td></td>
  </tr>
</table>

## 현재 집중하는 작업

네 제품의 화면 이름을 PLAC(LAC), PTAC(TAC), PDAS(Data Studio), PIOC(ITOC)로 바꿨습니다. 아래 글은 이전 이름을 함께 씁니다. ② PTAC는 여러 터미널을 한 화면에서 쓰는 작업 공간으로 다시 설계했습니다.

네 제품이 이제 이어집니다. PLAC가 서버 장애를 찾으면 PIOC에 요청이 생기고, 담당자는 그 요청에서 PTAC로 접속해 고친 결과를 돌려보냅니다. 한 달의 요청 기록은 PDAS가 월간 보고서로 만듭니다. 격리한 시험 서버의 웹 서비스를 실제로 멈춰 이 흐름을 처음부터 끝까지 확인했습니다.

<p align="center"><img src="docs/screenshots/four-products-demo.gif" alt="PLAC가 멈춘 웹 서비스를 찾아 PIOC에 접수하고, 담당자가 PTAC로 고친 뒤 PDAS 월간 보고서에 집계되는 시연"></p>

기다리는 시간은 줄였습니다. 요청과 사람은 가상입니다.

먼저 ① LAC와 ③ Data Studio를 다듬습니다. LAC는 조회가 끊긴 뒤 마지막으로 확인한 건수와 시각을 보존합니다. 격리 Ubuntu 가상 머신에서는 관리자 승인 후 서비스와 계정, 패키지, 전원 설정을 바꾸고 방화벽이 자동 복구되는지 확인했습니다. 재시작한 서비스가 실행 중으로 표시된 직후 첫 웹 요청이 실패했습니다. 별도 시험망에서는 통신이 끊긴 뒤 3분 타이머로 원래 연결이 복구됐습니다. 시험 디스크에서 읽기 전용 연결과 해제도 확인했습니다. 다음에는 서비스의 첫 응답 대기와 장애를 구분합니다. Data Studio는 Windows 11에서 데이터 분석과 재시작을 확인할 예정입니다. ② TAC는 세 번째 개발판까지 격리 VM에서 확인했습니다. 주소 한 줄 접속, 브라우저 SSH 터미널, 키 설치, 파일 탐색기, 점프 호스트와 폴더 전송을 더했고 실제 패킷 차단 뒤에도 이어 보내기와 무결성 확인이 됐습니다. ④ ITOC는 14차 개발판까지 가상 데이터로 확인했습니다. 사진과 함께 접수한 요청을 분류해 담당자에게 배정하고, 밤과 휴일의 긴급 요청은 당직자에게 보냅니다. 회사 계정 로그인과 실제 메신저·문자 발송은 아직 확인하지 않았습니다.

네 제품의 경험을 다섯 질문으로 비교해 공통 개발 기준 다섯 개를 정했습니다. 첫 기준인 ‘화면에서 본 대상만 실행한다’를 ITOC에 적용했습니다. 고치려던 결함은 하나였지만 같은 종류의 빈틈을 두 개 더 찾았습니다. 이어 끊김과 재시작 직후를 시험한다는 기준을 TAC와 Data Studio에 적용했습니다. TAC는 서버가 멈추면 마지막 확인 시각을 보여 주고, Data Studio는 답이 없는 요청을 제한 시간 뒤 멈추고 이유를 안내합니다. 다음에는 ⑤ 보안 제품의 설계에 넣습니다.

## 전체 진행 흐름

| 단계 | 보여 줄 내용 |
| --- | --- |
| 인프라 기초 | Linux · Network · Server · Cloud |
| ① LAC → ② TAC → ③ Data Studio → ④ ITOC | 리눅스 운영 → 원격 접속 → 개인 자유주제 → 기업 IT 티켓 시스템 |
| 개인 LLM Wiki | 개발 경험과 기술 문서 수집 → 네 제품 비교 → 공통 개발 표준 수립 |
| 기존 제품 개선 | 한 제품 이상을 개선하고 같은 조건에서 검증한 뒤 결과와 교훈을 위키에 추가 |
| ⑤ 보안 제품 | FAC, KSC, SOC 또는 자율 보안 주제 중 하나를 선택해 개발 |
| 최종 기술 발표와 포트폴리오 | 과거 경험을 활용해 무엇을 다르게 만들었는지 설명 |
| 선택 심화 | 멀티 에이전트 오케스트레이션 |

## 공개 기록 관리

Claude에서 최신화 요청을 받으면 projects.json의 id와 timeline.json의 project를 연결한다. recorded_on은 기록을 정리한 날짜다. 개발 완료일로 추정하지 않는다. 기존 웹사이트 디자인과 수동 작성 내용을 보존하고 동일 프로젝트·기록일·제목의 중복을 피한다. 기술 목록은 stack에서 집계한다. 검증 범위와 미검증 항목을 유지한다. 접근할 수 없는 자료나 결과는 추정하지 않는다.

## 발표 자료

PPT 6개의 원본 위치와 웹사이트용 그림, 영상은 [docs/presentation](docs/presentation/README.md)에 있다. 웹사이트에 발표 자료를 넣거나 최신화할 때 이 폴더의 `web/`을 사용한다.

## Claude 최신화 지침

웹사이트를 갱신할 때 [로드맵](roadmap.json)의 `llm-wiki` 항목을 메인 흐름으로 사용한다. 첫 화면에 전체 과정과 현재 집중하는 작업을 보여 주고 [프로젝트](projects.json) 및 [개발 이력](timeline.json)으로 연결한다. 제품 상세는 `lac`, `tac`, `data-studio` 등 해당 키의 기록을 따른다. 단계 번호는 수업 순서다. 2026-12-23부터 네 제품을 모두 비교한다. TAC는 `tac` 키의 개발 중 기록으로 표시하고 위키의 다섯 질문 비교에 포함한다. ITOC는 `itoc` 키의 개발 중 기록으로 표시한다. 상태가 바뀌면 로드맵의 근거를 우선한다.

제품 이름은 projects.json의 `name`을 따른다. PLAC, PTAC, PDAS, PIOC는 각각 LAC, TAC, Data Studio, ITOC의 새 이름이다. `id`와 로드맵의 product 값은 연결용이므로 이전 이름을 유지한다.

위키는 네 제품과 다섯 번째 보안 제품을 잇는 통합 과정으로 소개한다. 최종 보안 제품의 선택지는 향후 계획으로 표시한다. M 제품군의 확장 후보는 roadmap.json에 보관하고 웹사이트에는 표시하지 않는다. 사용자가 Claude에서 최신화를 요청할 때 공개 데이터만 사용한다.

사용자가 “최신화”라고 요청하면 GitHub의 andyr3135-oss/Portfolio-Data 기본 브랜치에서 projects.json과 timeline.json을 다시 읽는다. 프로젝트 소개와 기술 목록은 projects.json을 기준으로 갱신한다. 타임라인은 project와 commit 조합으로 중복을 제거하고 commit이 없으면 기록일과 제목을 사용한다. 같은 날짜에는 파일 순서를 유지한다. 커밋 날짜는 개발 기록일이다. 구성 변경이나 파일 수를 기능 완성 또는 성과로 해석하지 않는다. 기존 포트폴리오의 디자인과 직접 작성한 문구를 보존하고 변경 요약을 제시한다. 편집할 웹사이트 파일이 없으면 반영할 문안과 변경분을 제공한다. 공개 페이지에는 비공개 저장소 주소와 커밋 식별자를 노출하지 않는다.

## Network.Log 로드맵

최신화할 때 roadmap.json도 함께 읽는다. 배열의 project는 projects.json의 id 및 timeline.json의 project에 대응한다. phases는 표시 순서이며 단계와 기능은 각각 id로 식별한다. M 제품군의 계획은 LAC에 연결된 확장 범위다. 독립 출시 실적으로 집계하지 않는다.

웹사이트의 개발 로드맵은 두 열로 표시한다. ‘LAC 기반 구축’에는 `lac`의 product가 LAC인 단계만 넣고 단계 이름의 ‘M 제품군’은 빼고 쓴다. ‘LLM Wiki 및 고도화’에는 `llm-wiki`의 phases 전체를 순서대로 넣는다. 선택 심화인 멀티 에이전트 오케스트레이션은 마지막에 예정으로 둔다. 구성도와 기호 그림은 바꾸지 않는다.

- planned는 예정, in_progress는 개발 중, testing은 구현 후 검증 중, completed는 명시된 범위에서 구현과 검증을 마친 상태다. 완료 기능에는 evidence를 기록하고 단계 완료에는 모든 기능과 completion_criteria 충족을 요구한다.
- 계획·순서·범위·검증 결과가 바뀌면 해당 항목과 상위 상태, updated_on을 함께 갱신한다. updated_on은 기록 갱신일이다. confirmed_completion_date는 확정된 일정이 있을 때만 YYYY-MM-DD로 추가한다.
- 타임라인의 커밋과 파일 수로 완료를 추정하지 않는다. 기존 소개, 기술 목록, 타임라인의 연결·중복 제거·비공개 정보 제외 규칙을 유지한다.
