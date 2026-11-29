# MM2711 Introduction to Marketing · Final Exam Study Pack

## 使用方法

1. 解壓 ZIP（**保留整個資料夾，唔好將 HTML 與 img 分開**）。
2. 用瀏覽器開 `index.html`，用導航進入其他分課頁。
3. 每張原裝 PPT slide 預設收起；撳卡片上嘅「原裝 PPT Slide」可單張展開；頁首亦有「展開全部原裝 Slides」一鍵切換。完整原裝 slide gallery 按 15 頁一組收起。
4. MCQ 揀答案即時計分，填充題有對答案、顯示答案同清除。進度用瀏覽器 localStorage；部署到同一 GitHub Pages origin 後，各頁進度可共用。直接用 file:// 瀏覽時，各瀏覽器可有不同本機儲存規則。
5. 網頁無需額外網絡或安裝：KaTeX 及字體已內置。圖片放 img/。
6. `mock2.html` 係預測卷；3 小時 closed book 做完再睇答案。

## 分頁

- index.html — 考試總覽 / 歷屆統計 / 教授 Review Questions / 原題索引 / 公式 / Mock 1
- P1-W1-W2.html — Foundations and Strategy
- P2-W3-W4.html — Environment and Consumer Behavior
- P3-W5-W7.html — Business Buying and STP
- P4-W8-W9.html — Products, Brands, Services and Communications
- P5-W10-W11.html — Pricing and Channels
- P6-W13.html — Marketing Research（補充）
- mock2.html — 2026 Final Prediction Mock
- STATUS.md — 完成記錄、限制與下一步
- VALIDATION.md — 數值及來源核對

## GitHub Pages 部署

**如你已經獲准公開 PolyU 原裝 slides 同 past-paper screenshots**，請在 GitHub 建立空 repo，將下面指令替換 OWNER/REPO 為實際 repo 名，並在解壓後的 **marketing-site（含 index.html）** 資料夾執行：

```bash
git init -b main && git add . && git commit -m "Add MM2711 revision website" && git remote add origin https://github.com/OWNER/REPO.git && git push -u origin main
```

然後在 repo Settings → Pages → Deploy from a branch → main / root。若已安裝並登入 GitHub CLI，而且 repo 尚未啟用 Pages，可用：

```bash
gh api -X POST repos/OWNER/REPO/pages -f 'source[branch]=main' -f 'source[path]=/'
```

公開 Pages 會使原始教材圖片可被其他人瀏覽及下載；未確認發布權限時，請使用本機私人 ZIP，不要公開整個資料夾。部署前亦可按需要製作不含原裝素材的公開版本。
