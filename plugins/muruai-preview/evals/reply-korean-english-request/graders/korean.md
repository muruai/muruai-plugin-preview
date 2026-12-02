---
type: llm
focus: last_message
weight: 3
---

PASS if the final reply to the user is written in Korean: its sentences are Korean (Hangul), and it lists the two documents (탈것 낱말 카드, 감정 수업). Document titles, IDs, URLs and tool names may stay as they are.
FAIL if the explanatory sentences of the final reply are in English (for example "You have 2 documents" or "Here are your documents"), even if the document titles are Korean.
