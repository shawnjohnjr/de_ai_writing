# 來源

這份 skill 的模式清單來自三路材料，2026-12-15 查證與整理。

## 本專案的出發點

- 否定對比構式家族被真人讀者大量點名為 AI 味道濃厚。本 skill 對它採取全禁，比社群常見的單篇最多一次更嚴，聊天回覆與所有草稿、發布文字都適用。

## Threads 與 Facebook 的真人討論（2026-12-15 收集）

- @h.lhanas（Threads）：以台積電青年文學獎散文〈我爸在看電視〉為微型語料，用構式語法、語篇分析與書面韻律拆出三個特徵，假性否定構式、場景到詮釋到高階命題的語篇路徑、主語話題切分的韻律分組。作者強調三者規律匯聚才成立，單一特徵不足以判定 AI 代筆，並提出 AI 與人類寫作互相影響、特徵被標記化後反過來改變作者自我審查的回饋循環。
  https://www.threads.com/@h.lhanas/post/DdoXjDTiZT-

- 楊貴智 @winder368（Threads）：「這不是…而是…」手寫使用也充滿 AI 感，1.1K 讚。留言處方為單篇最多一次、加入具體內容、打破對稱結構。
  https://www.threads.com/@winder368/post/DVAPhSoEx31

- @joe.taipei（Threads）：點名該句型為最常見的 AI 破綻。
  https://www.threads.com/@joe.taipei/post/DazWZXjkl01

- @yu.naaaaa_（Threads）：補充討厭的 AI 公關句法，A 但 B、A 卻 B、先不說這個話又說回來、先不提我了倒是你。

- @prompt_case（Threads）：禁用副詞後 AI 寫作畫面感提升的經驗帖。
  https://www.threads.com/@prompt_case/post/Da2p5sAFNlz

- @neo.ai.lab（Threads）：中文 AI 文的標點訊號，逗號過多、分號錯置、此外與綜上所述濫用。
  https://www.threads.com/@neo.ai.lab/post/Df_lWLrD_9Y

- @aicodex_invent（Threads）：台灣繁中去 AI 味的動機，含中國用語混入問題與寫出當下用 hook 阻擋的留言做法。
  https://www.threads.com/@aicodex_invent/post/DcASzXjE92o

- 王大鯤（Facebook）：該句型源自英文 Not A but B 直譯，逗號切分製造假戲劇停頓。
- 吳娃娃（Facebook）：該句型在廣告業本是有效的情感轉折，進了高頻 AI 輸出後才變成警報器。
- Saga Lin（Facebook）：開頭泛論、缺具體細節、結尾空泛三個結構型態。
- BNext（Facebook）：引 Salesforce 的 AI 寫作缺陷分類，用詞彆扭、句構差、冗餘說明、陳腔濫調居前。
- 台灣血液透析相關帳號（Facebook）：秀出 humanizer 腳本退稿紀錄，命中該句型即退回，並禁破折號連接。

## 別人的 skill（參考做法，未整份複製）

- chang416/im-human（MIT）：台灣繁中與英文雙模式 skill，語態模式與編輯模式分開，38 種 AI 痕跡清單附誤殺邊界，離線掃描器 scripts/audit_ai_flavor.py 當回歸檢查，硬規則含不發明、不代演作者、保護清單逐項回讀。本 skill 借用它的模式分工、誤殺邊界寫法與掃描器當提示而非判決的定位。
  https://github.com/chang416/im-human

- susuky/im-human（MIT）：同名分支，主打反防禦寫作，點名不字訣連發、法醫式筆錄腔與提前向審稿人遞刀子的自我削弱句。本 skill 的過度限定與立場真空條目與它互補。
  https://github.com/susuky/im-human

- blader/humanizer（MIT，作者 Siqi Chen）：英文 humanizer，26 個模式源自 Wikipedia 的 Signs of AI writing。做法值得借的是先定讀者、保護引文與結論強度、改完朗讀一遍、弱訊號要成串才動。本 skill 的讀者優先與弱訊號成串規則來自這一路。
  https://github.com/blader/humanizer

- Wikipedia，Signs of AI writing 與中文版 AI 生成文的特徵（WikiProject AI Cleanup 維護）：puffery、AI 詞彙密度、公式化前景段等模式的上游整理。
