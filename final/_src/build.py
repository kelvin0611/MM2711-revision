from pathlib import Path
from html import escape as esc
import re,json,collections
from enhance import (MC_CARD, GUIDES, topic_page, quiz_data, fold_images, revised_mock,
                     review_prediction, overview_extra, mc_item, RESEARCH_MC)

WORK=Path(__file__).resolve().parent
SITE=WORK.parent
FRAG=WORK/'parts'
SITE.mkdir(exist_ok=True)
manifest=json.loads((WORK/'image-manifest.json').read_text())
m={x['prefix']:x for x in manifest}
pages=[
 ('index.html','總覽','MM2711 Final Exam 溫習總覽','Final Exam · 17 December 2026','由零開始，先掌握最值分嘅概念，再練真題、互動題同原創模擬卷。全部重建答案以英文 point form 配中文理解。',[]),
 ('P1-W1-W2.html','W1–W2','Marketing Foundations & Company Strategy','Unit 01 · W1 / W2','由 customer value 開始，理解公司策略、BCG、Ansoff、Marketing Mix 同 SWOT。',[1,2]),
 ('P2-W3-W4.html','W3–W4','Marketing Environment & Consumer Behavior','Unit 02 · W3 / W4','理解微觀與宏觀環境、消費者心理、購買行為矩陣及決策流程。',[3,4]),
 ('P3-W5-W7.html','W5–W7','Business Buying & Segmentation, Targeting, Positioning','Unit 03 · W5 / W7','Business buying situations 與 buying center；STP 由分市場到建立定位。',[5,7]),
 ('P4-W8-W9.html','W8–W9','Products, Services, Brands & Marketing Communications','Unit 04 · W8 / W9','產品三層、品牌、服務特徵、PLC、IMC 與 promotion mix。',[8,9]),
 ('P5-W10-W11.html','W10–W11','Pricing & Marketing Channels','Unit 05 · W10 / W11','Price approaches、break-even、elasticity、channel structures 與 logistics。',[10,11]),
 ('P6-W13.html','W13 補充','Marketing Research · 補充課題','Unit 06 · W13','書面 Review 未單獨列 W13；口頭 Review 提醒三種 research methods 同兩種資料來源。',[13]),
 ('mock2.html','預測 Mock 2','2026/27 Semester 1 · Final Prediction Mock','Mock 2 · 2026 Final','根據歷屆及老師 Review，原創新考點與情境；請在 closed-book 條件完成 100 分預測卷。',[]),
]
paper_map={
'20221201': [('Q21',7,'Positioning & differentiation',2),('Q22',2,'BCG',3),('Q23',7,'Effective segmentation',4),('Q24',7,'Customer-driven marketing strategy',5),('Q25',10,'New-product pricing',6),('Q26',4,'Buyer decision process',7),('Q27',11,'Value delivery network & channel members',8),('Q28',13,'Research process & internal data',9)],
'20230427': [('Q1',4,'Four buying behaviors',3),('Q2',2,'Growth strategies',4),('Q3',7,'Segmentation bases',5),('Q4',8,'Product levels & decisions',6),('Q5',5,'Buying center',7),('Q6',11,'Channel conflicts',8),('Q7',10,'New-product pricing',9),('Q8',9,'Communication process',10)],
'20231219': [('Q21',3,'Microenvironment actors',3),('Q22',2,'BCG',4),('Q23',7,'STP & effective segmentation',5),('Q24',5,'Business market & influences',6)],
'20240425': [('Q21',2,'Strategic planning',3),('Q22',8,'Service characteristics',4),('Q23',9,'Communication steps',5),('Q24',3,'Deceptive practices & ethics (W3/W9)',6),('Q25',4,'Buyer decision process',7),('Q26',5,'Buying situations',8),('Q27',13,'Research objectives',9),('Q28',8,'Three product levels',10)],
'20241216': [('Q21',4,'Maslow',3),('Q22',2,'BCG',4),('Q23',4,'Adoption process',5),('Q24',13,'Marketing research process',6),('Q25',4,'High-involvement product strategy',7),('Q26',7,'Marketing strategy steps',8),('Q27',5,'Modified rebuy vs new task',9),('Q28',8,'PLC',10)],
'20250502': [('Q21',3,'Demographic environment',3),('Q22',4,'Buyer decision process',4),('Q23',4,'Four buying behaviors',5),('Q24',10,'Cost vs value-based pricing',6),('Q25',8,'Consumer product types',7),('Q26',8,'Licensing & co-branding',8),('Q27',2,'Growth strategies',9),('Q28',7,'Behavioral segmentation',10)],
'20251212': [('Q21',1,'Customer-perceived value',3),('Q22',2,'4Ps',4),('Q23',8,'Four service characteristics',5),('Q24',1,'Marketing; wants/needs/demands',6),('Q25',9,'IMC',7),('Q26',10,'New-product pricing',8),('Q27',4,'Buyer decision process',9),('Q28',2,'Strategic planning',10)],
'20260427': [('Q1',5,'Business market characteristics',2),('Q2',8,'Consumer products',3),('Q3',1,'Marketing myopia',4),('Q4',10,'Price adjustment strategies (source gap)',5),('Q5',7,'Segmentation variables',6),('Q6',4,'Psychological factors',7),('Q7',3,'Macroenvironment forces',8),('Q8',2,'BCG & iPad',9)]
}
week_page={w:p[0] for p in pages for w in p[-1]}
by_image={(d,p):(q,w,topic,80//len(qs)) for d,qs in paper_map.items() for q,w,topic,p in qs}
assert set(GUIDES)=={(d,q) for d,qs in paper_map.items() for q,*_ in qs}
seen_papers=set()
body={}
for ix,p in enumerate(pages[1:7],1):
  raw=(FRAG/f'P{ix}.html').read_text()
  body[p[0]]=topic_page(raw,p[-1],by_image,seen_papers)
assert len(seen_papers)==60
# Discover section IDs for paper index so links land in the appropriate source-answer section.
past_section={}
for k,v in body.items():
 for s in re.finditer(r'<section\b[^>]*\bid=["\'](w(\d+)-[^"\']+)["\']',v):
  if 'past' in s[1] or 'paper' in s[1]:past_section[int(s[2])]=s[1]
def fig(prefix,n):
  digits=3 if prefix.startswith('w') else 2
  f=f'{prefix}-p{n:0{digits}d}.jpg'
  return f'<figure><img loading="lazy" decoding="async" src="img/{f}" alt="{esc(m[prefix]["source"])} · PDF page {n}"><figcaption>{esc(m[prefix]["source"])} · PDF p.{n}</figcaption></figure>'
def gallery(prefix,nums):
 return '<div class="gallery">'+''.join(fig(prefix,n) for n in nums)+'</div>'
def source_gallery(weeks):
 s=['<section class="no-track" id="original-slides"><div class="minute">原裝 slides 全頁圖庫（補充查閱）。已按 PDF 實體頁數排列；可點擊放大查看標籤。</div><h2>原裝 Lecture Slides 完整圖庫</h2><p>詳細筆記已逐概念連到最相關 slide；此圖庫另外保留本課全部原裝頁面，含課程首頁、例子、過場頁。</p>']
 for w in weeks:
  prefix=f'w{w:02d}'; count=m[prefix]['pages']
  s.append(f'<details><summary>Week {w} · {esc(m[prefix]["source"])} · {count} slides</summary>')
  # break into 15-page ranges so phones don't get all 100 pictures at once
  for start in range(1,count+1,15):
   end=min(start+14,count);s.append(f'<details><summary>PDF p.{start}–{end}</summary>{gallery(prefix,range(start,end+1))}</details>')
  s.append('</details>')
 s.append('</section>');return ''.join(s)
for p in pages[1:7]:body[p[0]]+=source_gallery(p[-1])
# Source tables and past-paper map in the index, with one row per original question.
source=['<h3>Lecture & Review files</h3><table><thead><tr><th>Week</th><th>原檔</th><th>PDF pages</th><th>圖庫</th></tr></thead><tbody>']
for w,p in sorted(week_page.items()):
 prefix=f'w{w:02d}';info=m[prefix];source.append(f'<tr><td>W{w}</td><td>{esc(info["source"])}</td><td>{info["pages"]}</td><td><a href="{p}#original-slides">原圖及筆記</a></td></tr>')
source.append('</tbody></table><h3>Past Papers：原裝頁數與題目索引</h3><p>PDF page 係電子檔實體頁數，唔係試卷印刷頁碼。每道題連到其分課所有相關真題答案，亦可直接睇原圖。</p>')
for date,qs in paper_map.items():
 prefix='pp-'+date;d=f'{date[:4]}-{date[4:6]}-{date[6:]}';info=m[prefix]
 source.append(f'<details><summary>{d} · {esc(info["source"])} · {info["pages"]} PDF pages · {len(qs)} essays</summary><table><thead><tr><th>真題</th><th>Marks</th><th>主要考點</th><th>來源及答案</th></tr></thead><tbody>')
 for q,w,topic,n in qs:
  p=week_page[w]; anchor=f"paper-{date}-{q.lower()}"
  source.append(f'<tr><td>{q}</td><td>{80//len(qs)}</td><td>W{w} · {esc(topic)}</td><td><a href="{p}{"#"+anchor if anchor else ""}">分課答案</a> · <a href="img/{prefix}-p{n:02}.jpg">PDF p.{n} 原圖</a></td></tr>')
 source.append('</tbody></table><details><summary>展開整份真卷現有頁面</summary>'+gallery(prefix,range(1,info["pages"]+1))+'</details></details>')
source.append((FRAG/'tutorial-inventory.html').read_text())
# Review snippets have their own IDs. 80 bullet prompts in teacher's actual review.
rev=''.join((FRAG/f'rev-P{x}.html').read_text() for x in range(1,6))
def cross_quiz():
 return '<section class="quiz" id="cross-mc"><h2>跨課 MC · 混合自測</h2><p>以跨章連結練應用，作答後即時核對。</p>'+ (FRAG/'cross-mc.html').read_text()+'</section>'

index=(FRAG/'index-base.html').read_text().replace('79 個','80 個').replace('79 條','80 條').replace('<!-- REVISION_CONTENT -->',rev).replace('<!-- SOURCE_INVENTORY -->',''.join(source))
index=index.replace('<section id="prediction">',review_prediction()+'<section id="prediction">')
index=index.replace('老師 R29–31 提供 macro essay 示範；同期最近卷幾乎同題','老師以舊題示範答法並話示例不原題再出；保留六項概念，改練 micro／macro case')
index=index.replace('老師 R29–31 提供 macro essay 示範','老師口頭 Review 示範 macro essay')
visual_topics = [
 (1, 'need-want-demand', 'Need／Want／Demand'),
 (2, 'bcg-matrix', 'BCG 四格'),
 (3, 'micro-macro', 'Micro／Macro environment'),
 (4, 'buying-behaviour', '四類購買行為'),
 (5, 'rebuy-situations', '三類 B2B 採購'),
 (7, 'stdp', 'STDP 四步'),
 (8, 'service-traits', '服務四特徵'),
 (8, 'plc-curve', 'Product Life Cycle'),
 (9, 'communication', '傳訊流程'),
 (10, 'pricing-boundaries', '價格下限與上限'),
 (11, 'distribution', 'Direct／Indirect channel'),
 (13, 'research', 'Research 方法與資料'),
]
visual_links = ''.join(
 f'<li><a href="{week_page[week]}#visual-{slug}">W{week} · {esc(label)}</a></li>'
 for week, slug, label in visual_topics)
visual_index = ('<section id="visual-notes" class="no-track"><h2>圖解速溫</h2>'
                '<ul class="visual-links">' + visual_links + '</ul></section>')
index = index.replace('<section id="prediction">', visual_index + '<section id="prediction">', 1)
index+=overview_extra()+(FRAG/'rev-P6.html').read_text()+cross_quiz()+(FRAG/'mock1.html').read_text()
body['index.html']=index
body['mock2.html']=review_prediction()+revised_mock((FRAG/'mock2.html').read_text())
# Install the same question format in the chapter and mock banks.
banks={}
for key,t in body.items():
 t=t.replace('P2-W3-W4.html#w03-papers','P2-W3-W4.html#w03-past')
 t=t.replace('79 個 Review','80 個 Review').replace('79個 Review','80個 Review')
 t=t.replace('書面 Review 未單獨列 W13；口頭 Review 提醒三種 research methods 同兩種資料來源。',
             '書面 Review 未單獨列 W13；口頭 Review 有提醒 research methods 同資料來源。')
 t, banks[key]=quiz_data(fold_images(t))
 body[key]=re.sub(r'(?<=["\'])img/', '../img/', t)
keys=[]
for key,t in body.items():
 for mo in re.finditer(r'<section\b[^>]*>',t):
  tag=mo.group();i=re.search(r'\bid=["\']([^"\']+)',tag)
  if i and 'no-track' not in tag:keys.append(key+'#'+i[1])
css=(FRAG/'style.css').read_text()
css=css.replace('.minute::before{content:"一分鐘重點 · ";font-weight:800}','')
css+='\n.slide-fold{background:#f3f7fb;border-style:dashed}.slide-fold summary{color:#365b80}.slide-fold figure{margin:10px 0 0}.warn{background:#fff2e8;border-left:4px solid #BF4A14;padding:12px;border-radius:8px;margin:10px 0}.table-wrap{max-width:100%;overflow-x:auto}.explain{color:#334e68}.past,.pastpaper{border-left:3px solid #c66c3e}.card.revision{border-top:2px solid #c3d8ea}'
css+=(FRAG/'template.css').read_text()
visual_css=(FRAG/'visuals.css').read_text()
katex_css=(FRAG/'katex-offline.css').read_text()
katex_js=(FRAG/'katex-offline.js').read_text()
js=(FRAG/'app.js').read_text()
js=js.replace('showProgress();\nconst toc','showProgress();\ndocument.querySelectorAll(".minute").forEach(m=>{if(!m.textContent.trim().startsWith("一分鐘重點")){const b=document.createElement("b");b.textContent="一分鐘重點 · ";m.prepend(b)}});\nconst toc')
for name,short,title,eyebrow,desc,weeks in pages:
 nav=''.join(f'<a class="{"active" if p[0]==name else ""}" href="{p[0]}" {"aria-current=page" if p[0]==name else ""}>{esc(p[1])}</a>' for p in pages)
 if name=='index.html':footer='Start → <a href="P1-W1-W2.html">W1–W2</a> · <a href="mock2.html">預測卷</a>'
 elif name=='mock2.html':footer='<a href="index.html">返回總覽</a>'
 else:
  i=[p[0] for p in pages].index(name);footer=f'<a href="{pages[i-1][0]}">← {esc(pages[i-1][1])}</a> <a href="{pages[i+1][0]}">{esc(pages[i+1][1])} →</a>'
 document=f'''<!doctype html>
<html lang="yue-Hant-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#F2F4F7"><title>{esc(title)} | MM2711</title>
<style>{css}{visual_css if weeks or name=='index.html' else ""}</style>
<style>{katex_css}</style>
<script>{katex_js}</script>
</head><body data-page="{name}" data-layout="{"topic" if weeks else "overview"}"><header class="top"><div class="top-inner"><div class="brandrow"><a href="index.html" class="brand">MM2711 <small>FINAL STUDY PACK</small></a><div class="progresslabel" data-progress-text>0 / {len(keys)} sections</div></div><div class="progressbar"><span data-progress-bar></span></div><nav aria-label="網站頁面">{nav}</nav></div></header>
<main><div class="hero"><div class="eyebrow">{esc(eyebrow)}</div><h1>{esc(title)}</h1><p>{esc(desc)}</p><div class="btnrow"><a class="btn primary" href="#toc">本頁目錄</a><a class="btn" href="index.html">考試總覽</a>{("<button id=\"toggle-slides\" type=\"button\">展開全部原裝 Slides</button>" if 'class="slide-fold"' in body[name] else "")}</div></div>
<details class="toc" id="toc" open><summary>本頁快速導航</summary><div class="toc-list" id="toc-links"></div></details>
{body[name]}<footer><span>MM2711 · PolyU · 2026 Fall · 自學用重建溫習資料</span><span>{footer}</span></footer></main>
<script type="application/json" id="mc-data">{json.dumps(banks[name],ensure_ascii=False).replace(chr(60),chr(92)+"u003c")}</script>
<script>window.STUDY_TRACK_KEYS={json.dumps(keys,ensure_ascii=False)};</script><script>{js}</script>
<script>document.addEventListener("DOMContentLoaded",()=>{{if(typeof renderMathInElement==="function")renderMathInElement(document.querySelector("main"),{{delimiters:[{{left:"$$",right:"$$",display:true}},{{left:"\\\\(",right:"\\\\)",display:false}}],throwOnError:false}})}});</script>
</body></html>'''
 (SITE/name).write_text(document)
print('Built',len(pages),'pages;',len(keys),'trackable sections;',sum(v.count('class="mcq"') for v in body.values()),'MCQs.')
print('Validated MC data:',sum(len(x) for x in banks.values()),'multiple-choice items')
# Assert totals code-based.
assert sum(len(x) for x in paper_map.values())==60
assert sum(80 for _ in paper_map)==640
