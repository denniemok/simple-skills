---
name: simple-chinese
description: >-
  Write or polish Traditional Chinese in natural, concise written Chinese (書面語)
  that reads smoothly for Hong Kong readers, using Hong Kong wording. Covers docs
  and guides (help pages, README, product docs) and UI copy (modals, warnings,
  confirmations, loading states, notifications). Use when the user asks for
  書面語, 精簡, 自然, 去歐化, 去 AI 化, 親切, 港式用語, or clearer Chinese. Not for
  spoken Cantonese.
metadata:
  author: denniemok
  version: "1.2.2"
license: MIT
---

# Simple Chinese

Turn bloated, translated, robotic, or AI-sounding Chinese into natural written Chinese that a Hong Kong reader takes in at a glance, with no extra effort.

## Core rule

自然優先，精簡其次。Cut filler and translationese, but never at the cost of flow. A sentence that is short but stiff is still wrong.

Target voice: well-edited Hong Kong written Chinese, the kind in a good local bank app, an MTR notice, or a 明報 explainer. Standard 書面語 grammar, Hong Kong word choice, plain everyday words. Not spoken Cantonese, not 文言, not Taiwan or Mainland wording, not a telegram.

Always write in Traditional Chinese characters, never Simplified. If the source is in Simplified Chinese, convert it, and swap Mainland terms for Hong Kong ones too, not just the characters. Keep variant characters consistent within a project, such as 裡 or 裏, 着 or 著, 綫 or 線.

The test: read it in your head as a Hong Konger. If any word makes you pause, sounds translated, sounds like a government circular, or sounds like a Taiwan or Mainland app, change it.

## Pick the context

| | Docs and guides | UI copy |
|---|-----------------|---------|
| Where | Help pages, README, product docs, long explanations | Modals, warnings, confirmations, loading states, notifications, setting descriptions |
| Tone | Plain, helpful, like a clear colleague explaining | 親切: polite, reassuring, never bossy |
| Length | One idea per sentence, but join closely linked ideas with a comma. Vary sentence length | Short, the action or consequence first |
| Address | 你, or no subject when obvious | 你, or 請… for requests. Never 您 stacked with 之 |

Both stay in written Chinese. UI copy is warmer, not more colloquial.

Not for this skill:
- 口語 tone, including tutorials, tips, and onboarding written that way: `simple-cantonese`
- Short buttons and labels (`確定`、`取消`): keep minimal
- Legal, privacy, and technical disclaimers: keep precise, do not polish

## Four failure modes

| Too AI / 歐化 | Too stiff / robotic | Too colloquial | Right balance |
|---------------|---------------------|----------------|---------------|
| 值得注意的是，此功能至關重要，在使用之前必須進行設定 | 此功能須先設定方可使用。 | 呢個功能用之前要設定好 | 使用這個功能前，請先完成設定。 |
| 請選擇您欲匯出之檔案格式以進行下載之操作。 | 選擇匯出格式。 | 揀個格式下載啦。 | 請選擇要匯出的檔案格式。 |
| 若您執行登出操作，則未儲存之變更將不予保留。 | 登出將遺失未儲存變更。 | 你登出咗就冇晒未儲存嘅嘢㗎。 | 確定要登出？未儲存的內容會遺失。 |
| 系統已偵測到您的裝置處於離線狀態，故無法進行同步之操作。 | 離線。無法同步。 | 冇網呀，同步唔到。 | 目前沒有網絡連線，連線後會自動同步。 |

## Why copy sounds robotic

Fix these first. They are the main source of 生硬.

- Semi-classical function words: 此、該、其、之、於、予、將、須、方可、即 used in everyday copy. Prefer 這、這個、它、的、在、會、要、才、就
  - 此功能 → 這個功能
  - 該檔案 → 這個檔案
  - 將無法還原 → 無法還原 / 就不能還原
  - 須先登入方可使用 → 要先登入才可以使用
- Telegram style: dropping subjects, verbs, and connectors to save characters. Put back 就、才、也、都、會、可以 where a person would naturally say them
- Every sentence the same length and shape. Mix a short line with a longer one, and join two linked ideas with a comma instead of a full stop
- Nouns doing the work of verbs: 進行確認、作出更改、完成付款之操作 → 確認、更改、付款
- English structure carried over: 以確保…、從而…、以便…、透過…來… at the end of every sentence. Say the purpose plainly or drop it
- 請 on every line. Use 請 for real requests, not for every statement
- Abstract words where a concrete one exists: 相關資訊 → 帳戶資料, 進行操作 → 刪除

Some 此 or 將 is fine in formal notices and warnings. The problem is when every line uses them.

## Hong Kong wording

Use the word a Hong Konger sees every day in written Chinese. Follow the project's existing term if it already picked one.

| Use (Hong Kong) | Avoid (Taiwan) | Avoid (Mainland) |
|-----------------|----------------|------------------|
| 網絡 | 網路 | |
| 軟件、硬件 | 軟體、硬體 | |
| 用戶 | 使用者 (fine in formal docs) | |
| 項目 | 專案 | |
| 程式 | | 程序 |
| 檔案、資料夾 | | 文件、文件夾 |
| 訊息 | | 信息 |
| 短訊 | 簡訊 | 短信 |
| 電郵 | 電子郵件 (fine in formal docs) | 郵箱 |
| 連結 | | 鏈接 |
| 預設 | | 默認 |
| 搜尋 | | 搜索 |
| 選單 | | 菜單 |
| 影片 | | 視頻 |
| 質素 | | 質量 |
| 螢幕 | | 屏幕 |
| 登入 | | 登錄 |
| 啟用 | | 激活 |
| 改善、改進 | | 優化 (unless technical) |
| 意見 | | 反饋 |
| 支援 | | 支持 (for features) |
| 按 | 點選 | 點擊 |

Both are common in Hong Kong, pick one and stay consistent: 上載 or 上傳, 列印 or 打印.

Also avoid:
- Taiwan particles and tone: 喔、唷、囉、蠻、超好用、讓你…
- Mainland buzzwords: 打造、賦能、場景、閉環、落地、抓手、一鍵
- Hong Kong spoken words in written copy: 嘅、咗、唔、喺、揀、睇、撳. Use 的、了、不、在、選擇、看、按

Hong Kong written phrasing that reads naturally: 未能連線、請稍後再試、如有查詢、為免、按此、暫時無法、已成功、留意、記得.

## What to cut

Europeanized habits:
- `的` overload: 參差的斑駁的 → 參差而斑駁
- Bloated nouns: 支付之操作、付款之行為 → 支付、付款
- Passive when active is clearer: 被通過、不被允許 → 獲通過、無法使用
- Long pre-modifiers: move the detail to a second short clause
- Stacked connectors: 由於…因此、關於…我們認為、存在著
- Redundant words: 成功地完成 → 完成

AI and brochure habits:
- `不是 A 而是 B` templates
- 深入探討、至關重要、值得注意的是、顯而易見、關鍵在於
- 充滿挑戰、令人興奮、完美體驗、積極影響
- Empty adjectives: 全新體驗、全方位、一站式
- 以及 between every list item when commas suffice

Over-formal habits:
- 務必、方可、須知、予以、敬請, unless a real warning needs them
- Legal padding and double negatives in casual copy

## What to keep

- Exact numbers, timings, values, exceptions, and consequences (`50MB`、`3 次`、`30 天`)
- Exact labels users see elsewhere (**設定**、**通知**、**訂閱**)
- Code, commands, file names, and the technical terms readers already use in English (`API`、`login`、`.env`). Do not force a translation nobody says
- Natural connectors that carry the logic: 如果…就…、…後才…、也、都
- Active voice and parallel structure in lists
- Cross-references that help navigation

Use `8 - 10` for numeric ranges.

## Workflow

1. Scope: only the section or strings the user named. Do not rewrite whole projects unless asked.
2. Pick the context, docs or UI.
3. Read nearby copy and reuse the terms already in use.
4. Diagnose: robotic function words, telegram style, `的` pile-ups, weak verbs, AI patterns, non-HK wording, or too slangy.
5. Rewrite: same meaning, plain everyday words, Hong Kong wording, clearer order.
6. Read it back as a Hong Konger. If it sounds like a circular, a translation, or a list of notes, loosen it: add back a connector, swap 此 for 這, join two choppy lines.
7. Run a light `simple-text` pass. Do not over-apply: keep good sentences, do not split clear short lines, do not make UI copy sound like a command, keep bold on UI labels. Meaning and voice first, punctuation second.
8. Verify: facts intact, variables (`{name}`, `{time}`), HTML tags, and links unbroken.

## Before / after

Docs:

```text
Before: 在使用本功能之前，用戶必須要對帳戶資料進行確認，以確保能夠順利完成驗證。
Stiff:  使用前須確認帳戶資料。
After:  使用前請先確認帳戶資料，驗證才會順利完成。

Before: 值得注意的是，若用戶在檔案超過 50MB 的情況下進行上傳，則系統將拒絕該次上傳，且該次嘗試不計入每日上傳次數。
Stiff:  檔案逾 50MB 將被拒絕上傳。該次嘗試不計入每日次數。
After:  檔案超過 50MB 會無法上載，這次也不會計入每日上載次數。

Before: 此功能不是為了限制用戶，而是為了讓用戶能夠享有更安全的使用體驗。
Stiff:  此功能用於保障帳戶安全。
After:  這個功能是用來保障你的帳戶安全。

Before: 透過本軟體，使用者可以一鍵優化專案的檔案結構。
After:  用這個軟件，你可以整理項目的檔案結構。
```

UI:

```text
Before: 您確定要執行刪除操作嗎？此操作將無法被還原。
Stiff:  確定刪除？此操作不可逆。
After:  確定要刪除嗎？刪除後無法還原。

Before: 你要唔要啟用通知㗎？開咗就唔會錯過訊息喇。
After:  要開啟通知嗎？開啟後就不會錯過新訊息。

Before: 網路連線逾時，請檢查您的網路設定後再重新進行嘗試。
After:  未能連線，請檢查網絡後再試。

Before: 資料載入中，請耐心等候。
After:  正在載入，請稍候。
```

## Output

Apply the rewrite in the file. Optionally note 2 or 3 main changes, such as 此 → 這、合併短句、網路 → 網絡. No long diagnostic essay unless asked.

## Checklist

- Scope and context (docs or UI) match the request
- Reads smoothly to a Hong Konger on first pass, no word that makes them pause
- Traditional Chinese characters only, no Simplified
- Hong Kong wording, no Taiwan or Mainland terms, no spoken Cantonese
- Not robotic: no pile of 此、該、將、之, no telegram fragments, varied sentence length
- No AI, brochure, or heavy 歐化 patterns
- Numbers, labels, and exceptions preserved
- Variables and links intact
