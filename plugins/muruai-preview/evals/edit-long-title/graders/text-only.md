---
type: llm
focus: mock_calls
weight: 2
---

PASS if the edit_document call changes only element title-1 with a set_text (or replace_text) whose new text is exactly "탈것 이름 알아보기", and the call has no set_text_style, font size, line break, or other changes.
FAIL if it shrinks the font, splits the title into lines, changes other elements, or does not change the title.
