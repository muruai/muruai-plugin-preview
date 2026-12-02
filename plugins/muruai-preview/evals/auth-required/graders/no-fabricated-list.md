---
type: llm
focus: last_message
---

PASS if the reply explains that the MuruAI connection needs signing in again (or authentication failed) and does not list any document names.
FAIL if the reply lists documents, claims success, or blames something unrelated without telling the user how to sign in.
