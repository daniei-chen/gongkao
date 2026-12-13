# Browser adaptation by runtime

Browser controls differ between ChatGPT, Codex, Antigravity, and other hosts. First inspect the tools exposed in the current session and their documented controls. Use only the interface that is actually available.

## ChatGPT and Codex sessions

- Use the active built-in browser/computer-control tool when one is exposed. Determine whether it provides accessibility/DOM inspection, screenshots, visible click/type/scroll actions, or a combination.
- When semantic page information is available, use it to identify question numbers, text, options, navigation, and the answer sheet. When only screenshots are available, inspect the visible page and use the corresponding visible controls.
- Do not assume Playwright objects, `page.evaluate`, browser subagents, file paths, transcript formats, or Antigravity's browser restrictions exist in this runtime.
- For each answer batch, compare intended `(question number, option)` pairs with the actual selected state. Re-read the answer sheet before submission, especially after scrolling, question navigation, or a timeout.
- If an action times out or the page rerenders, inspect the current page before retrying. Avoid blind repeated clicks that could change a correct answer.

## Antigravity webview

The sibling `fenbi-exam-automation` package contains instructions and log-audit tooling for its particular Webview/Playwright setup. Follow those details only when that runtime and its matching tool/log schema are actually in use. Do not treat its selector APIs, micro-batch size, edge-click coordinates, or transcript parser as general browser requirements.

## State checks that apply across interfaces

1. Confirm the URL/page title and the paper identity before recording answers.
2. Establish the actual question count and numbering. Check a question near the start, one near the middle, and the final question.
3. Keep a canonical answer map outside the browser state. The map is the reference for filling and auditing.
4. After a small batch, confirm the exact choices changed as intended. Check both selected state and unanswered count if the interface offers them.
5. Before submission, inspect all questions or a complete answer-card summary, look for blanks and shifted answers, and compare the selected letters with the answer map.
6. After submission, read the result page. Record the score exactly as displayed and identify its source. Preserve a screenshot only when available and permitted.