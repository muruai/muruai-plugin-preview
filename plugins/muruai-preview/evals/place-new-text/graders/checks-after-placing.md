---
type: llm
focus: mock_calls
weight: 1
---

PASS if, after the edit_document call that adds the text, there is a check_overflow call or a get_page_image call for the same document.
FAIL if neither is called after the edit.
