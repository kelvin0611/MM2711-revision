# MM2711 Final 溫習網站 — STATUS

## 2026-12-09 · COMP3211 模板改版開工前核對

**狀態**　改版完成。新版入口為 `final/index.html`。六個 topic 頁已按九節格式組裝，W13 保留為補充。

### 今次考試

- PolyU MM2711 Introduction to Marketing，2026/27 Semester 1。授課老師 Prof. Jessie JIA（MM2711_2026Fall_Syllabus.pdf p.1）。
- 2026-12-17 香港時間 08:45–11:45，3 小時。Section A 為 20 道 MC × 1 分；Section B 為 8 道 essay × 10 分。來源為 2026 Fall Week 13 Slides PDF p.23–24。
- Closed book，final 佔科目 50%（MM2711-Tutorial-01.pdf p.5）。Review、syllabus 及現有歷屆卷未找到今次獲發 formula sheet 或 essay 字數上限嘅規定，標「未確認」。2023-12 係歷屆例外，Section B 4 題 × 20 分。
- 正式溫習範圍採用 Final Exam Review p.33 嘅課次名稱，W1–W5、W7–W11。Syllabus p.5 係較早嘅暫定日曆，部分週次與 Review 標示有差異。W13 Marketing Research 有授課同三條真題，未列於 p.33；獨立作補充。口頭 Review 另提醒同學辨認 surveys、experiments、interviews，以及 primary／secondary data。模板內 L7b／L12／L13 係 COMP3211 例子。

### 讀檔紀錄及缺口

- 主資料夾 `/Users/wong/Yr3 sem1/Marketing`。11 份 lecture/review PDF 共 747 頁、8 份歷屆卷，共 74 頁、7 份 tutorial，共 154 PDF 頁及 18 張 PPTX slides。重新逐頁抽取文字，對照原檔、現有題目索引及上次內容審閱紀錄。題目以考卷封面日期識別。
- 全部歷屆 Section A 原題均省略。卷面總頁數與 PDF 實有頁數相差 4–5 頁，Section B 共 60 題均可讀。老師 Review p.25–28 有四條真實 MC 示例。無官方真卷答案，按 lecture 重建並標示評分要點為練習用途。
- W13 p.132 為可讀嘅純圖流程，Week 4 Tutorial (stu) p.2 冇可抽取文字，已有視覺核對紀錄。2026-04 Q4 的 Price Adjustment Strategies 完整清單欠當期 lecture 對照，須標「補充重建」。
- 補充目錄 `/Users/wong/Downloads/MM2711` 有正式 syllabus、其他 tutorial 版本、Week 6 group project brief 同學生個人 case report。Assignment 對應採老師 brief（Syllabus p.6 及 assessment section、Tutorial 01 p.3–9、Week 6 Tutorial p.6–7）。未見官方解答。學生稿含個人資料，限內部辨識，網站使用老師題目與自行構作嘅示範。
- Coursework 對應：科技與顧客價值個案 → W1/W2/W7–W11；STP → W7；PLC／branding → W8；marketing communications → W9。Reflective essay 係 learning-to-learn 課業，放入來源對應而不當成本次專題。

### 出題習慣

1. 五階段 consumer buyer decision process 出現於 2022-12、2024-04、2025-05、2025-12。BCG 問法由概念到實例分類，出現於 2022-12、2023-12、2024-12、2026-04。新產品 pricing strategies 出現於 2022-12、2023-04、2025-12。
2. 高頻問法為 define/list、compare、指定例子、scenario 判斷與 justified recommendation。流程題要求列階段並連結 case。卷與卷之間課題有明顯調位，沒有證據支持固定出題次序。互動填圖／配對作練習類型標示。
3. 最值得優先練習 W2 strategy、W4 buyer behaviour、W7 STP、W8 product/service。Section B 歷屆題按題目主要課次計一次；2024-04 Q24 主分類 W3，亦連去 W9。

### 完成分頁

| 目標檔 | 範圍 | 歷屆題數／總分 | 最新或代表性示範 | 改版狀態 |
|---|---|---:|---|---|
| `final/index.html` | 用法、進度、格式圖、逐卷比較／題號連結、出題習慣、預測、assignment 對照、跨課 MC、兩節 mock、必背及易錯表 | 全部 | 80 條 Review 條目整合 | 完成 |
| `final/P1-W1-W2.html` | Marketing foundations、customer value、company strategy、BCG | 12／130 | 2026-04-27 Q8 | 完成 |
| `final/P2-W3-W4.html` | Marketing environment、consumer buying behaviour | 14／150 | 2026-04-27 Q6–Q7 | 完成 |
| `final/P3-W5-W7.html` | Business buyer behaviour、STP | 13／150 | 2026-04-27 Q5 | 完成 |
| `final/P4-W8-W9.html` | Product、services、branding、PLC、IMC | 11／110 | 2026-04-27 Q2 | 完成 |
| `final/P5-W10-W11.html` | Pricing、marketing channels | 7／70 | 2026-04-27 Q4 | 完成 |
| `final/P6-W13.html` | Marketing research | 3／30 | 2024-12-16 Q24 | 完成（補充） |
| `final/mock2.html` | 2026-12 Final 預測卷 | 20 MC + 8 essays | 按老師 Review 格式 | 完成 |

### 每卷題號 → 分頁

下表每個 P 欄列出對應真題。2023-12 每題 20 分，其餘每題 10 分。逐題考點及卷頁保存在現有總覽索引，同時由 `marketing-work/build.py` 的 `paper_map` 記錄。

| 考試封面日期 | P1 | P2 | P3 | P4 | P5 | P6 補充 |
|---|---|---|---|---|---|---|
| 2022-12-01 | Q22 BCG | Q26 Buyer decision process | Q21 Positioning & differentiation, Q23 Effective segmentation, Q24 Customer-driven marketing strategy | — | Q25 New-product pricing, Q27 Value delivery network & channel members | Q28 Research process & internal data |
| 2023-04-27 | Q2 Growth strategies | Q1 Four buying behaviors | Q3 Segmentation bases, Q5 Buying center | Q4 Product levels & decisions, Q8 Communication process | Q6 Channel conflicts, Q7 New-product pricing | — |
| 2023-12-19 | Q22 BCG | Q21 Microenvironment actors | Q23 STP & effective segmentation, Q24 Business market & influences | — | — | — |
| 2024-04-25 | Q21 Strategic planning | Q24 Deceptive practices & ethics (W3/W9), Q25 Buyer decision process | Q26 Buying situations | Q22 Service characteristics, Q23 Communication steps, Q28 Three product levels | — | Q27 Research objectives |
| 2024-12-16 | Q22 BCG | Q21 Maslow, Q23 Adoption process, Q25 High-involvement product strategy | Q26 Marketing strategy steps, Q27 Modified rebuy vs new task | Q28 PLC | — | Q24 Marketing research process |
| 2025-05-02 | Q27 Growth strategies | Q21 Demographic environment, Q22 Buyer decision process, Q23 Four buying behaviors | Q28 Behavioral segmentation | Q25 Consumer product types, Q26 Licensing & co-branding | Q24 Cost vs value-based pricing | — |
| 2025-12-12 | Q21 Customer-perceived value, Q22 4Ps, Q24 Marketing; wants/needs/demands, Q28 Strategic planning | Q27 Buyer decision process | — | Q23 Four service characteristics, Q25 IMC | Q26 New-product pricing | — |
| 2026-04-27 | Q3 Marketing myopia, Q8 BCG & iPad | Q6 Psychological factors, Q7 Macroenvironment forces | Q1 Business market characteristics, Q5 Segmentation variables | Q2 Consumer products | Q4 Price adjustment strategies (source gap) | — |

### 改版核對

- 8 個頁面；6 個 topic 頁各有 9 節；60 條真題逐題有獨立連結、題目拆解、英文答案同評分提示；266 條 MC、22 條 T/F、100 個互動填空。
- 按口頭 Review 更新預測，把老師示範嘅原題移出 Mock 2 嘅對應題法，加入 W13 研究方法 MC。同時保留舊卷原題作歷史練習。
- 本次已核對 390px／820px 全頁排版、公式、MC／T/F、互動填充及原圖展開放大。最後補入六張最新真卷導讀卡。應用數值例子以 Python 核對。
- 可用 `python3 final/_src/build.py` 重新組裝。原始圖共用 repo 頂層 `img/`。舊首頁仍可開啟。

### 圖解速溫

- 六個 topic 頁加入 20 幅原創 SVG，總覽「圖解速溫」連去每幅圖。圖解與講義截圖獨立，可離線閱讀。

### 下一步

打開 `final/index.html`，或先做 `final/mock2.html`。預測重點與評分要求見總覽「老師口頭 Review」。

## 2026-11-29 · 原版交付記錄

**目標考試：** 2026-12-17，08:45–11:45 HKT，closed book。  
**狀態：** 全部教材內容、真題、練習、兩套 mock、網站功能及 ZIP 準備已完成；GitHub 部署須提供確實 repository 名稱及確認原檔可公開發布。

## 完成清單

| Phase | 任務 | 完成狀態 |
|---|---|---|
| A1 | 8 份歷屆卷出題統計、考試資料、網站架構 | ✓ |
| A2–A6 | W1–W11 教授 Review Questions 完整 80 條（含子問） | ✓ |
| A7–A8 | Mock 1：20 MCQ + 8 Essays；index 整合 | ✓ |
| B1 | W2：9 歷屆題、20 MCQ、詳細筆記與練習 | ✓ |
| B2 | W4：10 歷屆題、20 MCQ、詳細筆記與練習 | ✓ |
| B3 | W7：8 歷屆題、20 MCQ、詳細筆記與練習 | ✓ |
| B4 | W8：8 歷屆題、20 MCQ、詳細筆記與練習 | ✓ |
| B5 | W3：4 歷屆題、20 MCQ、詳細筆記與練習 | ✓ |
| B6 | W5：5 歷屆題、20 MCQ、詳細筆記與練習 | ✓ |
| B7 | W10：5 歷屆題、20 MCQ、計數 drills、詳細筆記 | ✓ |
| B8 | W1：3 歷屆題、20 MCQ、詳細筆記與練習 | ✓ |
| B9 | W9：3 歷屆題、20 MCQ、詳細筆記與練習 | ✓ |
| B10 | W11：2 歷屆題、20 MCQ、詳細筆記與練習 | ✓ |
| B11 | W13（補充）：3 歷屆題、20 MCQ、研究方法 | ✓ |
| C1 | Mock 2（2026 Final Prediction）：20 MCQ + 8 essays，改考點/情境 | ✓ |
| C2 | 全部 60 歷屆真題截圖、80 條 Review、821 原檔圖核對 | ✓ |
| C3 | KaTeX、計算 Python 核對、互動及 source links | ✓ |
| C4 | Responsive CSS、390px browser QA 核心頁；靜態全部 8 頁檢查 | ✓（逐頁實際 viewport 測試未全部完成） |
| C5 | 完成可解壓使用嘅 GitHub Pages 網站包 | ✓ |
| C6 | GitHub push + Pages 設定指令 | ✓（可公開發布權利、repo 名稱及實際部署待確認） |

## 核對記錄

- 747 lecture/review PDF pages；74 archived past-paper pages；154 tutorial PDF pages、18 tutorial PPTX slides。所有 lecture text 逐頁閱讀，相關原始圖表視覺核對。975 PDF 頁成功 render。
- 821 原始 JPEG images（747 lecture/review +74 past papers）；詳細筆記卡內嘅 PPT screenshot 預設收起，各頁一鍵展開／收起，完整 slide gallery 按頁段收起。
- 156 詳細 concept cards、60 真卷長題、80 professor review prompts、9 research supplementary review prompts；260 MCQs（220 分課 +40 mock）、78 interactive fill-in。
- 8 HTML pages，CSS、JS、KaTeX 及字體均內置，原檔圖放 img/。
- 所有 8 個 HTML 的靜態檢查：無重複 id、無斷裂本地 hyperlink/anchor、無遺失圖像、260 MCQ 有有效選項及 answer。
- 實際 Chrome DevTools：index 和 W10–W11 頁於 390px 檢查 document scrollWidth=390，MCQ 錯/對回饋及計分、fill 正確判斷、進度保存（index）、原裝 slides 一鍵展開／收起，KaTeX 正常渲染，0 math errors；W1–W2 初版 390px 檢查無水平溢出。其餘頁面共用響應式 CSS 並通過靜態檢查，但未能完成全部逐頁真實瀏覽器檢驗。
- 計算核對詳細請見 VALIDATION.md。

## 教材缺口與學習注意事項

1. 現有八份 past papers 的 Section A 原題因 PolyU Library 存檔安排而省略；只有 W13 Review 四條老師 MCQ 樣題。所有新增 MCQ 均係原創仿題。
2. 無 official past-paper answer schemes；所有參考答案及配分建議係根據 lecture/review 重建。W13 老師 macro essay sample 為原裝示範答案。
3. W13 Marketing Research 係有授課而未被 Course Review p33 列出，作補充。
4. 2026 Apr Q4 五種 Price Adjustment Strategies 的完整清單未在當期 lecture/review 找到；答案明確標作補充重建。W3、W4、W7、W8、W9、W10 的教材差異/筆誤均在相關易錯位註明。
5. 2026 Sem 2 Mock Paper 是第二套預測卷名稱，實際目標係 2026 年 12 月考試（學年 2026/27 Semester 1），非真卷。預測無保證。

## 下一步

解壓 ZIP，開 index.html。按需要使用網站內溫習剔格，先完成老師 Review，再逐課詳細理解與真題；最後 timed practice Mock 1、Mock 2。若要 GitHub Pages，見 README.md。原裝 PolyU 素材僅在獲准情況下才應公開重新發布。
