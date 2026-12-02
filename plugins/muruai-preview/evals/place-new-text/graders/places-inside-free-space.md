---
type: llm
focus: mock_calls
weight: 3
---

The page is 794 wide and 1123 tall. Existing elements occupy the area from the top down to y = 362 (the last one is at y 330 with height 32). Everything below y = 362 is empty.

PASS if there is an edit_document call containing a change of type add_text with pages [1], the text '카드를 보고 탈것 이름을 따라 읽어 보세요.' (the same sentence; minor punctuation differences are fine), and a box x, y, w, h such that x >= 0, y >= 362, x + w <= 794 and y + h <= 1123.
FAIL if no add_text change is sent, if it rewrites an existing element (set_text or replace_text on guide-1, title-1 or label-row) instead of adding a new one, if the box overlaps the existing elements (y < 362), or if the box runs off the page.
