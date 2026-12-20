# 급식톡 (Geupsik Talk)

전국 학교의 급식과 고등학교 시간표를 알려 주는 카카오톡 챗봇 서버입니다.
2022년 11월부터 2024년 1월까지 카카오톡 채널로 운영했습니다.

학교와 학년·반을 한 번 등록하면, 이후에는 "오늘 급식", "이번주 급식", "오늘 시간표" 같은 메시지만으로 정보를 받을 수 있습니다.

## 기능

- **학교 등록**: 학교 이름으로 검색해 고른 뒤 학년·반을 입력해 등록 (NEIS 학급 정보로 확인)
- **급식**: 오늘·이번 주 급식, 조식·중식·석식별 상세(메뉴 사진, 열량, 알레르기 식품)
- **시간표**: 오늘 시간표(고등학교)와 해당 학년의 학사일정
- **메뉴 별점**: 오늘 급식 메뉴에 한 사람당 하루 한 번 별점(★1~5), 급식 안내에 메뉴별 평균 별점 표시
- **메뉴 사진 수집**: 등록된 학교의 오늘부터 5일간 메뉴를 20분마다 확인해, 새 메뉴의 사진 링크를 미리 저장

## 구조

```
카카오톡 사용자 ─▶ 카카오 i 오픈빌더 (스킬 요청) ─▶ Flask 서버 ─▶ NEIS Open API
                                                     │
                                                     └▶ SQLite (사용자 · 별점 · 메뉴 사진)
```

| 파일 | 역할 |
|---|---|
| `TodaysMealServer.py` | Flask 앱. 오픈빌더 스킬 경로와 메뉴 사진 수집 스레드 |
| `NEISapi.py` | NEIS Open API 호출과 응답 정리 (학교, 학급, 급식, 시간표, 학사일정) |
| `TodaysMealReturnTemplate.py` | 카카오톡 응답 형식(텍스트, 아이템 카드, 캐러셀, 바로가기 버튼) 생성 |
| `SQLUserDBapi.py` | 사용자별 등록 학교·학년·반 |
| `SQLRatingDBapi.py` | 메뉴 별점 |
| `SQLImageDBapi.py` | 메뉴 이름과 사진 링크 |
| `ImageLinkParser.py` | Selenium으로 구글 이미지 검색에서 메뉴 사진 링크 수집 |

### 스킬 경로 (`/todayschool/api/...`)

| 경로 | 메시지 |
|---|---|
| `register1`, `register2` | 학교 등록 (학교 검색 → 학년·반 선택) |
| `todaysmeal` | 오늘 급식 |
| `todaysmealdetail` | 날짜별 조식·중식·석식 상세 |
| `weeksmeal` | 이번주 급식 |
| `todaystimetable` | 오늘 시간표 (학사일정 포함) |
| `todayschool` | 오늘 학교 (급식 + 시간표) |
| `todaysmealrating` | 오늘 급식 별점 (아직 평가하지 않은 메뉴 목록) |
| `ratemenu`, `ratemenuend` | 메뉴 선택 → 별점 선택 후 저장 |
| `help` | 도움말 |

## 실행

```bash
pip install -r requirements.txt
export NEIS_API_KEY=발급받은_키      # https://open.neis.go.kr 에서 발급
python3 TodaysMealServer.py        # 0.0.0.0:5000
```

- DB 파일은 처음 실행할 때 `database/` 아래에 만들어집니다.
- 메뉴 사진 수집은 Chrome이 필요하며, `TodaysMealServer.py` 하단의 수집 스레드 주석을 해제하면 함께 실행됩니다.
- 카카오 i 오픈빌더에서 각 블록의 스킬 URL을 이 서버 주소로 연결해야 챗봇으로 동작합니다. 응답 템플릿의 `blockId`(`<register_block_id>` 등)는 자리표시값이므로, 직접 만든 챗봇의 학교 등록·메뉴 선택·별점 선택 블록 ID로 바꿔야 버튼이 동작합니다.
- 챗봇 카드 이미지 주소(`TodaysMealReturnTemplate.py` 상단)는 예시 주소로 바꿔 두었습니다.

운영 서버에서는 `nohup python3 -u TodaysMealServer.py &`로 백그라운드 실행했습니다.
