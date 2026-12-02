# 무루아이 프리뷰 플러그인

무루아이 프리뷰 환경(`qa-muru-57.muruai-fe.pages.dev`)에 연결해 새 기능을 미리 시험하는 플러그인입니다. 선생님용 플러그인은 [muruai/muruai-plugin](https://github.com/muruai/muruai-plugin)입니다.

## 설치

프리뷰 웹 **계정 설정 > AI 도구 연결**에서 설정 문장을 복사해 AI 도구에 붙여 넣으면 AI 도구가 설치합니다.

직접 설치할 때는 아래 명령을 차례로 실행합니다.

Claude Code

```
claude plugin marketplace add muruai/muruai-plugin-preview
claude plugin install muruai-preview@muruai-preview
```

Codex

```
codex plugin marketplace add muruai/muruai-plugin-preview
codex plugin add muruai-preview@muruai-preview
```

## 로그인

새 대화를 열고 `/mcp`에서 `muruai-preview`를 골라 로그인합니다. Codex는 `codex mcp login muruai-preview`로도 됩니다. 프리뷰 로그인 화면에서는 이메일로 로그인합니다.

## 연결 끊기

프리뷰 웹 **계정 설정 > AI 도구 연결**에서 끊을 수 있습니다.

## 저장소 구성

이 저장소는 플러그인의 개발 원본입니다. 스킬 문서를 여기서 고치고 시험한 뒤 선생님용 저장소로 옮깁니다.

```
.claude-plugin/marketplace.json     Claude Code 마켓플레이스(이름 muruai-preview)
.agents/plugins/marketplace.json    Codex 마켓플레이스
plugins/muruai-preview/
  .claude-plugin/plugin.json        Claude Code 설명
  .codex-plugin/plugin.json         Codex 설명(표시 이름·예시 문장·로고)
  .mcp.json                         프리뷰 MCP 서버 주소
  skills/muruai/SKILL.md            사용 절차(references/에 흐름별 자세한 내용)
  evals/                            스킬 시험 사례(가짜 tool 응답 포함)
scripts/check_versions.py           버전이 적힌 곳을 검사하고 한 번에 바꿈
```

선생님용 저장소에는 `evals/`와 `scripts/`를 두지 않습니다.

## 개발

- 검사: `claude plugin validate .`, `claude plugin validate plugins/muruai-preview`
- 스킬 시험: `claude plugin eval plugins/muruai-preview --ablation none --no-publish --trust-plugin`. 사례 하나만 돌리려면 `--case <사례 이름>`을 붙입니다. 무루아이 tool은 `evals/mocks/muruai-preview/`의 가짜 응답으로 대신하므로 서버와 크레딧이 필요 없습니다
- tool 목록(`evals/mocks/muruai-preview/_tools.json`)은 MCP 서버(MURUAI_FE `workers/mcp`)의 tools/list에서 뽑습니다. tool이 바뀌면 다시 뽑습니다
- 로컬 MCP 서버로 시험할 때는 플러그인 복사본의 `.mcp.json` 주소를 `http://127.0.0.1:8793/mcp`로 바꾸고 로컬 경로로 마켓플레이스를 추가합니다(`claude plugin marketplace add <경로>`, `codex plugin marketplace add <경로>`)

## 버전과 업데이트

- 버전은 다섯 곳에 같은 값으로 적습니다: `.claude-plugin/marketplace.json`, `plugin.json` 2개, `SKILL.md`의 `플러그인 버전:` 줄, 평가용 `_tools.json`의 plugin_update 설명. `python3 scripts/check_versions.py`로 검사하고 `--set X.Y.Z`로 한 번에 바꿉니다
- `SKILL.md`의 `플러그인 버전:` 줄이 설치 버전입니다. MCP 서버가 이 저장소 main의 `plugin.json`에서 최신 버전을 읽어 안내문에 적고, AI 도구가 둘을 비교해 설치 버전이 낮으면 요청을 마친 뒤 업데이트합니다
- 스킬 문서를 고치면 버전을 올려야 설치본에 전달됩니다. 버전이 같으면 업데이트가 일어나지 않습니다
- 서버 안내문이나 MCP 기능이 함께 바뀌는 변경은 MCP 서버를 먼저 배포하고 플러그인을 올립니다

## 선생님용 저장소로 옮기기

여기서 확인이 끝난 스킬 문서를 [muruai/muruai-plugin](https://github.com/muruai/muruai-plugin)에 옮깁니다. 두 저장소는 스킬 문서 내용이 같고 아래만 다릅니다.

| 항목 | 이 저장소 | 선생님용 |
|---|---|---|
| 마켓플레이스·플러그인·MCP 서버 이름 | `muruai-preview` | `muruai` |
| 플러그인 폴더 | `plugins/muruai-preview` | `plugins/muruai` |
| MCP 주소(`.mcp.json`) | 프리뷰 MCP 서버 | `https://mcp.muruai.com/mcp` |
| 표시 이름 | 무루아이 프리뷰 | 무루아이 |

`skills/` 아래 파일을 옮긴 뒤 `SKILL.md`에서 서버 이름(`muruai-preview` → `muruai`)을 바꾸고, 선생님용 저장소의 버전 네 곳(`marketplace.json`, `plugin.json` 2개, `SKILL.md`)을 같은 값으로 올립니다.
