#!/usr/bin/env python3
"""플러그인 버전이 적힌 곳이 모두 같은지 본다. 사용: python3 scripts/check_versions.py [--set X.Y.Z]

버전은 다섯 곳에 있다: 마켓플레이스(.claude-plugin/marketplace.json), Claude Code·Codex plugin.json,
스킬 본문의 `플러그인 버전:` 줄, 평가용 가짜 tool 목록의 plugin_update 설명.
스킬 본문 줄은 설치 버전으로 쓰인다(무루아이 서버가 알려 주는 최신 버전과 AI 도구가 비교, MURU-78).
--set을 주면 다섯 곳을 그 버전으로 바꾼다.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = next((ROOT / "plugins").iterdir())
VERSION = re.compile(r"^\d+\.\d+\.\d+$")
JSON_FILES = [ROOT / ".claude-plugin/marketplace.json", PLUGIN / ".claude-plugin/plugin.json", PLUGIN / ".codex-plugin/plugin.json"]
SKILL = PLUGIN / "skills/muruai/SKILL.md"
MOCK_TOOLS = PLUGIN / "evals/mocks" / PLUGIN.name / "_tools.json"  # 가짜 응답 폴더 이름은 MCP 서버 이름(플러그인 폴더 이름과 같다)
SKILL_LINE = re.compile(r"^플러그인 버전: (\S+)$", re.M)
MOCK_LINE = re.compile(r"(최신 무루아이 플러그인 버전은 )(\d+\.\d+\.\d+)(입니다)")
JSON_LINE = re.compile(r'("version": ")(\d+\.\d+\.\d+)(")')


def read() -> dict[str, list[str]]:
    found = {str(path.relative_to(ROOT)): JSON_LINE.findall(path.read_text(encoding="utf-8")) for path in JSON_FILES}
    found = {name: [m[1] for m in matches] for name, matches in found.items()}
    found[str(SKILL.relative_to(ROOT))] = SKILL_LINE.findall(SKILL.read_text(encoding="utf-8"))
    if MOCK_TOOLS.exists():
        found[str(MOCK_TOOLS.relative_to(ROOT))] = [m[1] for m in MOCK_LINE.findall(MOCK_TOOLS.read_text(encoding="utf-8"))]
    return found


def write(version: str) -> None:
    for path in JSON_FILES:
        path.write_text(JSON_LINE.sub(rf"\g<1>{version}\g<3>", path.read_text(encoding="utf-8")), encoding="utf-8")
    SKILL.write_text(SKILL_LINE.sub(f"플러그인 버전: {version}", SKILL.read_text(encoding="utf-8")), encoding="utf-8")
    if MOCK_TOOLS.exists():
        MOCK_TOOLS.write_text(MOCK_LINE.sub(rf"\g<1>{version}\g<3>", MOCK_TOOLS.read_text(encoding="utf-8")), encoding="utf-8")


def main() -> int:
    if len(sys.argv) == 3 and sys.argv[1] == "--set":
        if not VERSION.match(sys.argv[2]):
            print("버전은 MAJOR.MINOR.PATCH 형식이어야 합니다.")
            return 2
        write(sys.argv[2])
    found = read()
    problems = [f"{name}: 버전이 {len(values)}개" for name, values in found.items() if len(values) != 1]
    versions = {values[0] for values in found.values() if len(values) == 1}
    if len(versions) > 1:
        problems.append("버전이 서로 다름: " + ", ".join(f"{name}={values[0]}" for name, values in found.items() if values))
    for problem in problems:
        print("✗", problem)
    if problems:
        return 1
    print(f"✔ 버전 {versions.pop()} ({len(found)}곳 같음)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
