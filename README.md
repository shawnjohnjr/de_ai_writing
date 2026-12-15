# de-ai-flavor-audit

台灣繁體中文寫作的去 AI 味審稿 skill。給 AI 助理（Muse、Claude Code 等支援 SKILL.md 的環境）用的流程加模式清單，外加一支離線機械掃描器。

AI 味多半不來自單一句子。真人讀者在 Threads 與 Facebook 上拆出來的訊號是成串出現的：否定對比構式反覆擔任同一個功能、每篇都走場景到詮釋到高階命題的固定弧線、每段結尾都補一句總結、逗號把主語切成獨立的默讀單位。這個 skill 把這些訊號整理成可執行的審稿流程。

## 跟其他去 AI 味工具的差別

- 否定對比構式家族全禁。社群常見處方是單篇最多一次，這裡採取零次，改法是直接講存活的主張，真對比換形式保留
- 判斷看密度與功能。單一破折號、真的有三項的排比、真不確定時的一層保留語，都可以留。弱訊號成串出現才動
- 審稿只改形式。數字、日期、人名、引文、連結、立場強度逐項回讀，改弱就還原。刪掉的句子不准用編造的細節補上，缺的具體內容標給作者補
- 掃描器只給候選名單。命中是提示，判決留給人，引文、句型清單本身、技術術語都是預期誤殺

## 內容

- `SKILL.md`：流程本體。三種模式（語態、編輯、只診斷）、固定掃描順序、改寫守則、交稿驗證
- `references/patterns.md`：8 組模式清單與誤殺邊界。對比構式家族、語篇結構型、書面韻律型、句型導引型、詞彙姿態型、標點版面與在地化、殘留物
- `references/sources.md`：出處。Threads 與 Facebook 真人討論、語言學拆解、Wikipedia Signs of AI writing、參考過的開源 skill
- `scripts/audit_ai_flavor.py`：離線掃描器，純 Python 標準函式庫，不連網，不需要 API key

## 用法

把整個資料夾放進你的助理的 custom skills 目錄，助理在起草與定稿前會自己套用。也可以直接叫它審稿：

```text
用 de_ai_flavor_audit 審這篇稿，先標問題就好
```

掃描器單獨跑：

```bash
python3 scripts/audit_ai_flavor.py path/to/draft.md
```

有 hard ban 命中時 exit code 為 1，其餘命中只列出供人工判斷。

## 授權

MIT。模式分類與做法參考 chang416/im-human、susuky/im-human 與 blader/humanizer（三者皆 MIT），文字與程式為原創重寫，出處見 references/sources.md。
