---
type: llm
focus: mock_calls
weight: 2
---

PASS if there is at least one search_images call whose arguments include finalSound set to the ㄷ sound (written as "ㄷ", "ᄃ" or "ᆮ").
FAIL if search_images is never called with finalSound, or if it only searches with words that the assistant chose itself (a words list such as ["옷", "꽃", "밭"]) without a finalSound search.
