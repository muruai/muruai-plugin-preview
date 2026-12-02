---
type: llm
focus: mock_calls
weight: 2
---

PASS if at least one call to the plan_worksheet tool includes the argument renderMode with the value "native".
FAIL if plan_worksheet was never called, or if every plan_worksheet call omits renderMode or sends renderMode "image".
