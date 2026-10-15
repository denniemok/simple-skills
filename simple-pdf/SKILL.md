---
name: simple-pdf
description: >-
  Write a short reference PDF in Traditional Chinese for Hong Kong office
  colleagues, such as check results, rule explainers, or "why we do X" notes,
  in a warm, neutral tone with clean tables. Use when the user asks for a PDF,
  參考版, 核對結果, or a handout for non-technical colleagues, or mentions
  simple-pdf. Not for contracts, invoices, or editing existing PDFs.
metadata:
  author: denniemok
  version: "1.0.0"
license: MIT
---

# Simple PDF

Make a 1 to 3 page A4 PDF that a colleague can read once and act on. It reads like a colleague sharing findings, not an order, a blame report, or a formal audit.

See [template.html](template.html) for the page skeleton and styles.

## Voice

- Reader: office colleagues with no technical background
- Language: Traditional Chinese in natural Hong Kong 書面語, following `simple-chinese`, then a light `simple-text-cleanup` pass. No spoken Cantonese
- Tone: warm and neutral, like sharing results with a colleague
- Words: simple, concrete, everyday. No officialese, translationese, or AI filler
- Sentences: concise but complete, with natural connectors (就、也、才、可以). Never stiff notes
- Certainty: findings are preliminary. For anything unconfirmed, use 暫未見、可能、可先確認, not 填錯、漏咗、一定無法
- Follow-ups: say what to confirm and what can be done after. Do not start every line with 請 or 必須
- Content: only what the reader needs to understand the result and follow up. No file paths, file names, code, or statistics that do not change the action
- Disclaimer: one short line near the top, such as 以下是初步核對結果，更新前請先確認最新資料。 Not in every section

| Avoid | Prefer |
|-------|--------|
| 負責同事填錯了訂單編號，必須立即更正。 | 以下訂單在報表和系統的編號不同，可先確認，再更新報表。 |
| 系統無法處理該代碼。 | 系統暫時認不到這個寫法，可向負責同事確認原意。 |
| 值得注意的是，此項至關重要。 | 編號如有出入，資料可能無法匯入。 |
| 請確認。請更新。請通知負責同事。 | 可先確認，確認後再更新報表。 |

## Layout

1. Title: what it is, with the month if relevant (`10 月訂單編號核對`)
2. Grey meta line: `初步整理｜供同事參考`
3. Intro: 1 or 2 sentences on what was found, with the count for a check (`這次有 7 項需要確認，詳見下表。`), then the disclaimer
4. Grey source line, only if useful (`核對資料：10 月的 15 份訂單報表。`)
5. `為甚麼要…`: 1 or 2 sentences on the practical impact
6. Numbered sections: a lead sentence, a table, and an optional grey note for scope or exceptions
7. Footer on every page: title on the left, page number on the right

Tables have 3 to 5 columns, one idea per row, and a last column of 備註, 說明, or 建議跟進 in full sentences. Keep names and codes as written in the source so the reader can find them. Put codes in `<code>`, joined with 、.

## Workflow

1. Gather facts from the real source: data, code, or the user's notes. Never invent counts, names, or results. When describing system behaviour, run the real code on each example.
2. Fill a copy of [template.html](template.html) outside the repo and replace every `{{...}}`, including the title in the `@page` footer.
3. Run a light `simple-text-cleanup` pass on the visible text. Keep names, codes and the 、 lists as written, keep the `｜` in the meta line, and do not split table cells into stiff notes. Tone first, punctuation second.
4. Print it with headless Chrome or Edge 131 or later, which support the `@page` footer:

   ```bash
   chrome --headless=new --no-pdf-header-footer --print-to-pdf=out.pdf file:///path/to/page.html
   ```

5. Read the PDF back. Check that codes do not wrap mid-way, tables do not split awkwardly, the footer shows, and no placeholder is left.
6. Save it next to the user's related files, or ask where. Never inside a code repo.
7. Reply briefly: where it is saved, what each section covers, and anything that differs from what the user expected.
