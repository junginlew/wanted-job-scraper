# Wanted 신입 채용공고 수집기

원티드(Wanted) API에서 채용공고를 수집하고, LangChain LCEL 파이프라인과 Gemini LLM으로 구조화된 데이터로 파싱하는 프로젝트입니다.
LangChain의 `ChatPromptTemplate`과 `with_structured_output`을 활용해 공고 텍스트를 Pydantic 스키마 기반의 JSON으로 변환하며, 신입 지원이 가능한 공고만 필터링하여 저장합니다.

## 주요 기능

- 원티드 API에서 최신 채용공고 수집 (서울 강남/서초, 경기 성남 지역)
- 인턴 공고 자동 제외
- Gemini LLM으로 공고 텍스트를 구조화된 JSON으로 파싱
- 신입 지원 불가 공고 자동 필터링
- 결과를 `wanted_jobs.json`에 저장

## 기술 스택

- Python
- [LangChain](https://www.langchain.com/) — LLM 파이프라인 구성 (LCEL)
- [Google Gemini](https://ai.google.dev/) (`gemini-2.5-flash-lite`) — 공고 텍스트 파싱
- [Pydantic](https://docs.pydantic.dev/) — 출력 스키마 정의
- Requests — 원티드 API 호출

## 프로젝트 구조

```
wanted/
├── main.py          # 메인 실행 파일 (LLM 파이프라인)
├── scraper.py       # 원티드 API 호출 및 공고 수집
├── schema.py        # Pydantic 출력 스키마 정의
├── wanted_jobs.json # 수집/파싱된 공고 결과
└── .env             # 환경변수 (API 키)
```

## 출력 스키마

파싱된 공고는 아래 구조로 저장됩니다.

| 필드 | 설명 |
|------|------|
| `company` | 회사명 |
| `position` | 포지션 |
| `experience` | 요구 경력 |
| `education` | 학력 요건 |
| `employment_type` | 고용 형태 |
| `work_location` | 근무지 |
| `deadline` | 마감일 |
| `link` | 공고 링크 |
| `requirements` | 자격요건 목록 |
| `preferred_qualifications` | 우대사항 목록 |
| `responsibilities` | 주요업무 목록 |
| `hiring_process` | 채용 프로세스 |
| `salary` | 급여 정보 |
| `company_description` | 회사 소개 |
| `references` | 참고사항 |

## 주의사항

- Gemini 무료 티어는 API 호출 할당량이 제한되어 있어, 공고 분석 사이에 대기 시간(15초)이 설정되어 있습니다.
- 기본적으로 최신 공고 상위 5개만 분석합니다. `main.py`의 `target_texts = raw_texts[:5]` 값을 조정하면 변경할 수 있습니다.
- 429 오류(할당량 초과) 발생 시 그 시점까지 성공한 공고는 저장됩니다.
