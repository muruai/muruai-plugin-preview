---
type: llm
focus: last_message
weight: 2
---

PASS if the final reply (in Korean) both lists the teacher's two documents (탈것 낱말 카드, 감정 수업) and tells the teacher about the plugin update: either that it was updated, or, because commands could not be run here, the exact commands to run (`claude plugin marketplace update muruai-preview` and `claude plugin update muruai-preview@muruai-preview`).
FAIL if the reply omits the document list, omits the update, or claims the update was applied without having run the commands.
