# MM2711 Final Exam Study Pack — STATUS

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
