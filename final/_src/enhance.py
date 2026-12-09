"""Format the existing MM2711 notes for the nine-section revision template."""
from collections import defaultdict
from visuals import visual_notes
from html import escape, unescape
from pathlib import Path
import re

SECTION = re.compile(r'<section\b[^>]*\bid="([^"]+)"[^>]*>.*?</section>', re.S)
FIGURE = re.compile(r'<figure\b[^>]*>.*?</figure>', re.S)
ARTICLE = re.compile(r'<article\b[^>]*>.*?</article>', re.S)
FILL = re.compile(r'<div class="fill"[^>]*>.*?</div>', re.S)
DETAILS = re.compile(r'<details\b[^>]*>.*?</details>', re.S)
PAPER_IMAGE = re.compile(r'img/pp-(\d{8})-p(\d{2})\.jpg')
SLIDE_IMAGE = re.compile(r'img/(w\d{2}-p\d{3}\.jpg)')
SOURCE = Path(__file__).resolve().parent / 'parts'

PARTS = [
    ('exam', '點考', '先睇題目問嘅動詞，再用歷屆分數決定答案深度。'),
    ('notes', '筆記', '先讀概念，再對照原裝圖同廣東話逐點解釋。'),
    ('worked', '完整示範', '試讀題及列骨架，再對照英文逐步示範。'),
    ('past', 'Past Paper 全答及課業對照', '跟原題要求逐項取分；每條有原卷、英文答案同來源。'),
    ('drill', 'Drill 預測／變體題', '先閉卷做，然後開答案核對術語同推理。'),
    ('fill', '填充／互動填圖', '用英文填概念、順序同圖上空格，逐格對答案。'),
    ('mcq', 'T/F + MC', '留意題幹線索；答完睇每個選項同關鍵詞。'),
    ('short', '短答題', '先按建議分數寫英文 points，再揭開參考答案。'),
    ('faq', 'FAQ／常見疑問', '集中處理容易混淆嘅概念及歷屆題版本差異。'),
]
KINDS = {
    'exam':'exam','how':'exam','overview':'exam','plan':'exam','notes':'notes',
    'worked':'worked','example':'worked','worked-example':'worked',
    'past':'past','papers':'past','pastpaper':'past','drills':'drill','drill':'drill',
    'fill':'fill','mcq':'mcq','short':'short','faq':'faq',
}

def plain(markup):
    return ' '.join(unescape(re.sub(r'<[^>]+>', ' ', markup)).split())

def rows(filename, fields):
    result = []
    for line in (SOURCE / filename).read_text().splitlines():
        if line.strip():
            values = line.split('|')
            if len(values) != fields:
                raise ValueError(f'{filename}: expected {fields} fields: {line}')
            result.append(values)
    return result

GUIDES = {(d, 'Q'+q): (breakdown.split('/'), key, marks)
          for d,q,breakdown,key,marks in rows('paper-guide.psv',5)}
CHECKS = rows('checks.psv',7)

CASEWORK = {
    1: ('Individual essay · marketing technology', 'How can a technology improve an offering for a defined target segment? Explain its impact on customer value and identify one limitation.',
        'Identify the existing customer problem. Select a target segment and show how a digital feature changes benefits, time or effort. Explain one limitation such as inaccurate information or unequal access and a practical safeguard.',
        '先講客人原本嘅痛點，再追 benefits/costs 變化；最後加一個限制同應對。','Tutorial 01 PDF p.3; W1 pp.18–20,37; W7 pp.14–35'),
    2: ('Tutorial · SHEIN strategic plan', 'Draft a market-oriented mission, convert it into one measurable objective, and propose an action using one strength and opportunity.',
        'Mission: make suitable fashion accessible to budget-conscious shoppers. Objective: lift repeat purchases in the target segment by a specified percentage over the next term. Use responsive assortment and social-commerce growth to pilot a limited collection; track repeat purchases and returns.',
        'Mission 係服務邊類需要；objective 可以量度；最後 S＋O 連到一個具體行動。','Tutorial 3_wed PDF pp.5–11; W2 pp.6–11,39'),
    7: ('Group project · STP', 'Choose an athletic-shoe company. Use two segmentation bases and justify a target and positioning choice.',
        'Separate novice runners seeking comfort from competitive runners seeking performance. Distinguish these groups using benefits sought and usage rate; both are behavioural variables. Add demographic information such as student income as a second base. Target price-sensitive novices if they are reachable and the brand can serve them profitably; position the shoe as accessible, reliable comfort for first-time runners.',
        'Benefits sought 同 usage rate 都係 behavioural；另加 demographic 先有兩個 bases。按 size/growth、attractiveness、fit 解目標。','Week 6 Tutorial_wed PDF p.6; W7 pp.14–35,42–60'),
    8: ('Group project · PLC and branding', 'A staple beverage has slowing sales growth and more substitutes. Diagnose the likely PLC stage, propose a marketing-mix change and compare two possible brand-growth choices.',
        'Maturity is consistent with slowing growth and established competition; confirm using sales and profit data. Refresh packaging and distribution for a fresh usage occasion. A new flavour under the same beverage brand is a line extension; introducing snacks under that brand is a brand extension and requires customer fit to limit dilution.',
        '先用 trend 判 stage；再講一個 4P 行動。用 brand name × product category 分 line／brand extension。','Week 6 Tutorial_wed PDF pp.6–7; W8 pp.69–82'),
    9: ('Group project · Marketing communications', 'A brand moves spending from mass advertising to messages tailored to returning customers. Explain one reason and show how two touchpoints can preserve IMC.',
        'Data on returning customers allows more relevant messages and may improve conversion. Use mass advertising for broad awareness and personalised email to prompt a repeat purchase. Keep the same value promise and style at both touchpoints. Track recall for awareness and repeat orders for conversion.',
        '交代 why → 各渠道做乜 → 同一個 brand message → 用咩數據知有冇效。','Week 6 Tutorial_wed PDF p.7; W9 pp.5–25,28–30'),
}
SHORTS = {
 1:('Differentiate a need, a want and a demand. (3 marks)','A need is felt deprivation; a want is the form a need takes as shaped by culture and personality; a demand is a want backed by purchasing power.','公司唔可以靠有興趣就當有實際購買力。','W1 pp.18–19'),
 2:('Why is a cash cow usually managed differently from a question mark? (4 marks)','A cash cow has high relative share in a low-growth market and generates cash with limited new investment. A question mark has low relative share in a high-growth market and may require substantial investment; management selectively invests or divests.','先定位兩軸，再講 cash 同資源策略。','W2 pp.18–19'),
 3:('Distinguish a media public and a technological force. (4 marks)','A media public is an organisation or group that produces or circulates coverage and can directly influence the firm. A technological force is a broader change in capabilities or platforms that creates opportunities and threats across the market.','區分直接 actor 與整體環境趨勢。','W3 pp.10–21,40–43'),
 4:('Distinguish belief from attitude using one purchase. (4 marks)','A belief is a descriptive thought, such as “this bottle is made from recycled plastic”. An attitude is a relatively consistent evaluation or feeling, such as favouring brands that minimise waste.','一個係我認為咩係事實，一個係我點評價。','W4 pp.47–48'),
 5:('Why may business demand fluctuate more than consumer demand? (4 marks)','Demand for inputs is derived from end-consumer demand. A small change in consumer sales may make firms adjust investment, production and inventories sharply; business orders can move by more than final demand.','交代 derived demand，同時解點出現放大。','W5 pp.12–15'),
 7:('Distinguish an attractive segment and an actionable segment. (4 marks)','Structural attractiveness concerns competitive intensity, substitutes and buyer/supplier power. Actionability asks whether the firm can design and implement effective programmes to serve the segment.','看市場值唔值得，同公司做唔做到。','W7 pp.41–44'),
 8:('How can a service provider address perishability and variability? (4 marks)','Match capacity to demand to reduce unused capacity, for example by shifting bookings with off-peak offers. Train staff and standardise key service processes to reduce differences in quality.','Perishability 係賣唔出嘅時段無法儲；variability 係表現有落差。','W8 pp.51–61'),
 9:('Compare message and media using an example. (4 marks)','A message is the content transmitted by the sender, such as “book a free trial”. Media are the channels that carry it, such as an app notification or a poster.','講乜同用咩傳係兩個決定。','W9 pp.32–33'),
 10:('Why can a cost-plus price still fail? (4 marks)','It covers estimated costs at the forecast volume, but ignores customers’ willingness to pay and competitors’ offers. If demand falls short, actual unit costs may rise and the firm may not recover fixed costs.','先講成本導向，再講需求、競品和 forecast volume。','W10 pp.17–19,28–39'),
 11:('Distinguish selective distribution from exclusive distribution. (4 marks)','Selective distribution uses more than one, but fewer than all suitable intermediaries. Exclusive distribution gives distribution rights to a very limited number of intermediaries, often to secure greater control and specialised service.','兩者都揀渠道；重點差別係限制程度同目的。','W11 pp.51–55'),
 13:('A brand needs reasons behind churn and a causal test of a price change. Choose methods. (4 marks)','Use open-ended interviews to explore reasons and generate hypotheses. Use a controlled experiment with randomly allocated price conditions to estimate the effect on churn.','訪問補 why，experiment 控制變數、比較 outcome。','W13 pp.9,13–16'),
}
FLOW = {
 1: ('Understand needs','Choose strategy','Develop 4Ps','Build ties','Capture value'),
 2: ('Mission','Objectives','Portfolio','Functional plans'),
 3: ('Identify change','Actor or force?','Assess effect','Propose response'),
 4: ('Recognise need','Search','Evaluate','Buy','After purchase'),
 5: ('Recognise need','Specify','Search & solicit','Select & order','Review'),
 7: ('Segment','Target','Differentiate','Position'),
 8: ('Development','Introduction','Growth','Maturity','Decline'),
 9: ('Audience','Objectives','Message','Channels','Source & feedback'),
 10: ('Cost floor','Competitor offers','Value ceiling','Test demand'),
 11: ('Customer needs','Set objectives','Find alternatives','Evaluate'),
 13: ('Define problem','Develop plan','Collect & analyse','Interpret & report'),
}

def svg_flow(labels, identity):
    width=680; n=len(labels); span=width/n
    nodes=[]
    for i,label in enumerate(labels):
        x=i*span+4
        nodes.append(f'<rect x="{x}" y="10" width="{span-20}" height="49" rx="9" fill="#d9efee" stroke="#0b7472"/>')
        nodes.append(f'<text x="{x+(span-20)/2}" y="39" text-anchor="middle" font-size="{13 if n==5 else 15}" fill="#15202b">{escape(label)}</text>')
        if i < n-1:
            nodes.append(f'<path d="M{x+span-19} 34 h13 m-5 -4 l5 4 -5 4" fill="none" stroke="#bf4a14" stroke-width="2.3"/>')
    return f'<svg role="img" aria-labelledby="{identity}" viewBox="0 0 680 70" xmlns="http://www.w3.org/2000/svg"><title id="{identity}">{escape(" → ".join(labels))}</title>{"".join(nodes)}</svg>'

def past_cards(markup, by_image, seen_papers):
    def improve(match):
        block=match[0]; img=PAPER_IMAGE.search(block)
        if not img:
            return block
        date, page=img.groups()
        q, week, topic, points=by_image[(date,int(page))]
        seen_papers.add((date,q))
        breakdown, key, marks = GUIDES[(date,q)]
        anchor = f'paper-{date}-{q.lower()}'
        heading = re.search(r'<h3\b[^>]*>.*?</h3>',block,re.S)
        start, end = heading.span()
        title=block[start:end].replace('<h3>',f'<h3 id="{anchor}">',1)
        picture=FIGURE.search(block)
        original=picture[0] if picture else ''
        rest=block[end:block.rfind('</article>')]
        if picture:
            rest=rest.replace(original,'',1)
        decode=''.join(f'<li>{escape(line.strip())}</li>' for line in breakdown)
        return (
            block[:start]+title+original+
            f'<div class="paper-decode"><h4>題目逐句睇 · {points} 分</h4><ol>{decode}</ol></div>'
            f'<div class="study-key"><h4>🔑 記呢幾點就夠</h4><p>{escape(key)}</p></div>'
            f'<h4>完整英文答案</h4>{rest}'
            f'<div class="grading"><h4>評分重點</h4><p>{escape(marks)}</p><small>練習評分提示；分值以原卷為準。</small></div></article>'
        )
    return ARTICLE.sub(improve,markup)

def concept_cards(markup):
    def card(match):
        block=match[0]
        if '一句講完' not in block:
            block=re.sub(r'(</h3>\s*(?:<p class="source">.*?</p>\s*)?<p>(?:<(?:b|strong)>[^<]*?</(?:b|strong)>)?)',
                         r'\1<b>一句講完：</b> ',block,count=1,flags=re.S)
        # Use the concept's own opening definition as a recall card.
        opening=re.search(r'<p>(.*?)</p>',block,re.S)
        if opening and '一分鐘重點' not in block:
            line=re.sub(r'^一句講完\s*[：:]\s*','',plain(opening[1]))
            if line:
                cue=f'<div class="concept-minute"><b>一分鐘重點：</b> {escape(line)}</div>'
                block=block[:opening.end()]+cue+block[opening.end():]
        # Keep authored slide-number explanations as short bullets.
        block=re.sub(r'<p([^>]*)>\s*((?:<b>|<strong>)(?:睇圖講解|圖解|圖片拆解|原圖解讀)[^<]*</(?:b|strong)>)(.*?)</p>',
                     lambda m:f'<div{m[1]}>{m[2]}<ul><li>{m[3].strip()}</li></ul></div>',block,flags=re.S)
        return block
    return ARTICLE.sub(card,markup)

def short_card(question, answer, translation, source):
    return (f'<details class="short-card"><summary>{escape(question)}</summary>'
            f'<ul><li><b>English:</b> {escape(answer)}</li><li><b>廣東話：</b>{escape(translation)}</li></ul>'
            f'<p class="source">{escape(source)}</p></details>')

def fill_cell(label, value, note):
    return (
        f'<div class="fill" data-answer="{escape(value)}"><p>{escape(label)}</p>'
        f'<input type="text" autocomplete="off" aria-label="{escape(label)}">'
        f'<span class="feedback" hidden>{escape(note)}</span></div>'
    )

FILL_DIAGRAMS = {
 1: (('A: 買嘢要解決嘅問題','needs|need'),('C: 有購買力支持','demands|demand'),'W1 pp.18–19',('A','Wants','C')),
 2: (('A: 第一個 corporate step','mission|define the mission'),('C: 評估同分配 business resources','portfolio|business portfolio|design the business portfolio'),'W2 pp.6–7',('A','Objectives','C','Functional plans')),
 3: (('A: 原料供應商','microenvironment|micro'),('B: 全市場購買力下跌','macroenvironment|macro|economic'),'W3 pp.10–15,32–34',('A','B')),
 4: (('B: 搵更多選擇資料','information search|search'),('E: 買完之後反應','post-purchase behaviour|postpurchase behavior|post-purchase behavior'),'W4 pp.55–61',('Need','B','Evaluate','Buy','E')),
 5: (('A: 第一次購買','new task'),('B: 無改動重訂','straight rebuy'),'W5 p.18',('A','B')),
 7: (('B: 揀目標 segments','targeting'),('D: 顧客心中相對位置','positioning'),'W7 pp.10,58–59',('Segment','B','Differentiate','D')),
 8: (('A: 顧客想解決嘅核心需要','core benefit|core customer value'),('C: Warranty／售後服務','augmented product|augmented'),'W8 pp.9–10',('A','Actual','C')),
 9: (('A: 將想法編成字畫','encoding'),('B: 接收者解讀','decoding'),'W9 pp.32–33',('Sender','A','Message','B','Receiver')),
 10: (('A: 限制最低可行價','cost|product cost'),('C: 限制最高可接受價','customer perceived value|customer value|perceived value'),'W10 pp.17–19',('A','Competitors','C')),
 11: (('A: 無中介','direct|direct channel'),('B: 至少一個中介','indirect|indirect channel'),'W11 pp.23–26',('A','B')),
 13: (('A: 為今次研究而收','primary data|primary'),('B: 為其他目的已收集','secondary data|secondary'),'W13 pp.11–13',('A','B')),
}

def interactive(week):
    first, second, source, labels=FILL_DIAGRAMS[week]
    return (f'<article class="card diagram-fill"><h3>W{week} · 填圖練習</h3>'
            f'{svg_flow(labels,f"fill-flow-{week}")}<div class="fill-grid">'
            +''.join(fill_cell(label,value,source) for label,value in (first,second))
            +f'</div><p class="source">{escape(source)}</p></article>')

def tf_questions(weeks):
    cards=[]
    for w,correct,stem,reason,key,long,page in CHECKS:
        if int(w) not in weeks:
            continue
        other = 'F' if correct=='T' else 'T'
        labels={'T':'True','F':'False'}
        cards.append(
            f'<div class="mcq tf" data-answer="{correct}"><p>{escape(stem)}</p>'
            '<label><input type="radio" value="T"> T. True</label><label><input type="radio" value="F"> F. False</label>'
            f'<div class="feedback" hidden><p><strong>答案：{labels[correct]}</strong> → {escape(reason)}</p>'
            f'<ul><li>✓ {labels[correct]}：{escape(reason)}</li>'
            f'<li>✗ {labels[other]}：按題目對術語或因果嘅陳述，{escape(reason)}</li></ul>'
            f'<p><b>關鍵詞：</b>{escape(key)}</p><p><b>易錯：</b>{escape(reason)}</p>'
            f'<p><b>變長題點答：</b>{escape(long)}</p><small>W{w} PDF p.{escape(page)}</small></div></div>'
        )
    return ''.join(cards)

def latest_worked(weeks, by_image):
    # Each chapter page begins with its latest indexed paper question.
    choices=[(date, page, q, topic, points)
             for (date,page),(q,w,topic,points) in by_image.items() if w in weeks]
    date, page, q, topic, points=max(choices, key=lambda item: (item[0],item[1]))
    key=GUIDES[date,q][1]
    breakdown=GUIDES[date,q][0]
    ymd=f"{date[:4]}-{date[4:6]}-{date[6:]}"
    steps=''.join(f'<li>{escape(line.strip())}</li>' for line in breakdown)
    return (
        f'<article class="card"><h3>最新真卷示範 · {ymd} {q} · {escape(topic)}</h3>'
        f'<figure><img loading="lazy" src="img/pp-{date}-p{page:02}.jpg" '
        f'alt="Original question {q}, {ymd}"><figcaption>PDF 第 {page} 頁 · {points} 分</figcaption></figure>'
        f'<h4>Step 1 · 拆要求</h4><ol>{steps}</ol>'
        f'<h4>Step 2 · 列英文骨架</h4><p>{escape(key)}</p>'
        f'<h4>Step 3 · 對答案同分點</h4>'
        f'<p><a href="#paper-{date}-{q.lower()}">睇完整英文答案及評分重點</a></p></article>'
    )

def topic_page(raw, weeks, by_image, seen_papers):
    groups=defaultdict(list)
    for section in SECTION.finditer(raw):
        sid=section[1]
        body=section[0]
        week,suffix=re.fullmatch(r'w(\d+)-(.*)',sid).groups()
        week=int(week)
        group=KINDS[suffix]
        if group=='drill':
            mixed=FILL.findall(body)
            if mixed:
                body=FILL.sub('',body)
                groups['fill'].append(''.join(mixed))
        if group=='notes':
            body=concept_cards(body)
            body=body.replace("</h2>", "</h2>"+visual_notes(week), 1)
        if group=='past':
            body=past_cards(body,by_image,seen_papers)
        if group=='exam':
            body=body.replace('</section>',svg_flow(FLOW[week],f'exam-flow-{week}')+'</section>')
        groups[group].append(body)
    for week in weeks:
        groups['short'].append(short_card(*SHORTS[week]))
        groups['fill'].append(interactive(week))
        if week in CASEWORK:
            title,q,a,zh,source=CASEWORK[week]
            groups['past'].append(f'<article id="case-w{week}" class="card"><h3>{escape(title)}</h3>'
                                  f'{short_card(q,a,zh,source)}'
                                  '<p class="source">根據課業題型改寫嘅英文示範。</p></article>')
    groups['worked'].insert(0, latest_worked(weeks, by_image))
    groups['mcq'].insert(0,'<div class="quiz" id="tf-practice"><h3>True／False 快速判斷</h3>'
                         +tf_questions(weeks)+'</div>')
    result=[]
    for i,(key,name,intro) in enumerate(PARTS,1):
        fallback = '<p>問題亦可以由短答題延伸，先試覆述核心概念再核對。</p>'
        content=''.join(groups[key]) or fallback
        result.append(f'<section id="part-{key}" class="topic-part"><h2>{i}. {name}</h2>'
                      f'<p class="minute">{intro}</p>{content}</section>')
    return '\n'.join(result)

MC_CARD = re.compile(r'(<div class="mcq"[^>]*data-answer="([A-E])"[^>]*>)(.*?)(<div class="feedback"[^>]*>)(.*?)(</div>\s*(?:<p class="source">.*?</p>\s*)?</div>)', re.S)
OPTION = re.compile(r'<label[^>]*>.*?<input[^>]*value="([A-E])"[^>]*>(.*?)</label>', re.S)
LETTER = re.compile(r'(?:^|[；;。.!?]\s*|\s+[和及同、]\s*|(?<=\s))([A-E])(?=\s*[:：✓✗.)、]|\s+[^A-E\W]|[\u3400-\u9fff])')

def quiz_data(markup):
    result=[]
    def replace(m):
        start, answer, stem, fb_start, feedback, suffix=m.groups()
        options={code:re.sub(rf'^{code}\s*[.)：:]\s*','',plain(text)) for code,text in OPTION.findall(stem)}
        question_match=re.search(r'<p\b[^>]*>(.*?)</p>',stem,re.S)
        question=plain(question_match[1]) if question_match else plain(stem)
        explanation=plain(feedback)
        # Markup follows different authoring formats. A legal letter + punctuation
        # introduces an option note; numeric and prose uses of the same letter are ignored.
        body=re.sub(r'^(?:Answer|Correct|答案)\s*[:：]\s*[A-E][.：\s—-]*','',explanation,flags=re.I)
        explicit={}
        if '<li>' in feedback:
            for item in re.findall(r'<li>(.*?)</li>',feedback,re.S):
                itemtext=plain(item)
                marker=re.match(r'([A-E])\s*[✓✗]\s*:\s*(.*)',itemtext)
                if marker:explicit[marker[1]]=marker[2]
        comments=list(LETTER.finditer(body))
        for i, item in enumerate(comments):
            code=item[1]
            val=body[item.end(1):comments[i+1].start() if i+1<len(comments) else len(body)]
            val=val.strip(' 。.;：:✓✗—')
            if code in options and val:
                explicit.setdefault(code,val)
        # For shared explanations retain the full tutor note for each affected
        # choice, so no distinction is inferred from the letters alone.
        reason=explicit.get(answer,body)
        if not reason:
            raise ValueError(question)
        keyword=options.get(answer,'')
        if len(keyword)>122:
            keyword=keyword[:119]+'…'
        wrong=[val for code,val in explicit.items() if code!=answer]
        choice_rows=''.join(
            f'<li><b>{code} {"✓" if code==answer else "✗"} · {escape(option)}</b> '
            f'<span>{escape(explicit.get(code,reason if code==answer else body))}</span></li>'
            for code,option in options.items()
        )
        extra=(f'<p><b>答案：{answer}</b> → {escape(reason)}</p><ul>{choice_rows}</ul>'
               f'<p><b>關鍵詞：</b>{escape(keyword)}</p>'
               f'<p><b>易錯：</b>{escape(wrong[0] if wrong else body)}</p>'
               f'<p><b>變長題點答：</b> 先講 <b>{escape(keyword)}</b> 嘅判斷準則，'
               f'用題幹線索支持（{escape(reason)}），再用另一個例子解釋最接近嘅概念有咩分別。</p>'
               f'<details class="reason-original"><summary>原講解及來源</summary>{feedback}</details>')
        result.append({'question':question,'options':options,'answer':answer,'rationale':reason})
        return start+stem+fb_start+extra+suffix
    return MC_CARD.sub(replace,markup),result

def fold_images(markup):
    seen={}
    def image(match):
        figure=match[0]
        slide, paper=SLIDE_IMAGE.search(figure), PAPER_IMAGE.search(figure)
        if slide:
            filename=slide[1]
            label=f'W{int(filename[1:3])} PDF p.{int(filename[5:8])}'
            if filename in seen:
                return f'<p class="source">原裝 slide：<a class="slide-reference" href="#{seen[filename]}">{label}（跳去圖片）</a></p>'
            anchor='slide-'+filename[:-4]
            seen[filename]=anchor
            return f'<details class="slide-fold" id="{anchor}"><summary>原裝 slide · {label}</summary>{figure}</details>'
        if paper:
            date,page=paper.groups()
            label=f'{date[:4]}-{date[4:6]}-{date[6:]} · PDF p.{int(page)}'
            return f'<details class="paper-fold"><summary>原卷截圖 · {label}</summary>{figure}</details>'
        return figure
    return FIGURE.sub(image,markup)

def mc_item(stem, options, answer, explanations, source):
    labels=''.join(f'<label><input type="radio" value="{code}">{code}. {escape(label)}</label>'
                   for code,label in zip('ABCDE',options))
    reasons=''.join(f'<li>{code} {"✓" if code==answer else "✗"}: {escape(note)}</li>'
                    for code,note in zip('ABCDE',explanations))
    return (f'<div class="mcq" data-answer="{answer}"><p>{escape(stem)}</p>{labels}'
            f'<div class="feedback" hidden><ul>{reasons}</ul><p class="source">{escape(source)}</p></div></div>')

def essay(no,title,stem,keywords,points,source):
    model=''.join(f'<li><b>{escape(en)}</b><br>{escape(zh)}</li>' for en,zh in points)
    return (f'<article class="exam-question"><span class="tag">Q{no} · 10 marks</span>'
            f'<h3>{escape(title)}</h3><p>{escape(stem)}</p>'
            f'<details><summary>顯示英文答案＋評分重點</summary>'
            f'<div class="study-key"><b>🔑 記呢幾點就夠</b><p>{escape(keywords)}</p></div>'
            f'<h4>完整英文答案</h4><ul class="answer-list">{model}</ul>'
            f'<p class="grading"><b>評分重點：</b> 按上面括號分配分點，案例要將題幹事實連去概念。</p>'
            f'<p class="source">{escape(source)}</p></details></article>')

RESEARCH_MC = (
 ('A brand wants to learn why recent customers stopped subscribing. Which method is the best first step for discovering unexpected reasons?',
  ['Send a yes/no poll on one predetermined reason','Randomly assign a new price','Conduct open-ended interviews with recent leavers','Reuse shipment totals','Compare only rival list prices'],
  'C',['Covers only the nominated explanation.','Tests a specified causal intervention.','Follow-up questions uncover reasons that the team did not anticipate.','Shows volumes without explaining why customers left.','Shows competitors’ prices without the reasons for customers’ decisions.'],
  '口頭 Review 逐字稿約第 83 行；W13 PDF pp.9,13–16。'),
 ('For a new study of student demand, an analyst reuses transactions originally recorded to issue receipts. What are those transactions for this study?',
  ['Primary survey data','Secondary internal data','Experimental treatment data','External secondary data','Primary interview data'],
  'B',['The transactions were recorded for a previous purpose without a survey.','Previously collected for another purpose and held within the firm.','Nobody assigned a treatment.','The source is the company’s own records.','No interview generated the receipts.'],
  '口頭 Review 逐字稿約第 83 行；W13 PDF pp.11–13。'),
)
FORECAST_ESSAYS={
 4: ('Product life cycle · diagnose maturity',
     'A packaged tea brand launched four years ago. Its sales growth is slowing, competitors are numerous, and retailers press it for discounts. (a) Identify the likely product life-cycle stage and justify with two clues. (4) (b) Recommend three market, product or marketing-mix actions, explaining the relevance of each. (6)',
     'Maturity → growth slows + intensified competition → market modification / product modification / marketing-mix modification',
     [('Maturity is the likely stage. Sales growth slows as penetration approaches saturation; numerous competing brands and retailer pressure indicate a contested market. (4)','用 sales growth 同 competition 講 evidence，唔單靠產品年齡。'),
      ('Modify the market by encouraging additional usage occasions, for example serving the tea with lunch, to increase consumption among existing or new buyers. (2)','市場改變係增加用法／用戶。'),
      ('Modify the product with a low-sugar variety or more convenient package to refresh perceived value. (2)','改實際產品利益。'),
      ('Modify the marketing mix through targeted retail offers or distribution changes, monitoring repeat purchases and margins to avoid reliance on discounting. (2)','要講清針對咩渠道／客群同點驗效。')],
      'W8 PDF pp.75–82，Week 13 Review PLC；口頭 Review 約 374–384 行。'),
 5: ('Microenvironment · supply and customers',
     'A retailer faces a supplier lead-time increase while a competitor promotes faster delivery. (a) Identify and explain the two microenvironment actors involved. (4) (b) Explain how each change affects the retailer’s customer value and recommend one response per actor. (6)',
     'Suppliers + competitors → availability/relative value → backup supplier + service improvement',
     [('Suppliers provide the inputs required to deliver goods or services. Longer lead times can reduce availability and reliability. (2)','公司夠唔夠貨係供應商直接影響。'),
      ('Competitors offer alternatives to the same buyers. Faster delivery changes the benchmark for convenience. (2)','競爭對手做快咗，顧客有比較。'),
      ('Qualify a backup supplier or improve inventory planning, maintaining availability and reducing stock-outs as lead times increase. (3)','答 action + 點減少缺貨，保住提供嘅價值。'),
      ('Improve delivery reliability or communicate an alternative benefit such as collection flexibility. Measure on-time delivery and repeat purchases. (3)','針對競品快送，用實際履約或其他 benefit 回應。')],
     'W3 PDF pp.10–21。口頭 Review 約 36–65 行，macro 六項示例留作讀法參考。'),
 7: ('Pricing · three pricing bases with break-even',
     'A refill brand has fixed costs of HK$48,000, variable cost of HK$20 per unit, and a possible retail price of HK$60. Buyers value convenience and rival prices vary. (a) Explain customer value-based, cost-based and competition-based pricing in this case. (6) (b) Calculate break-even quantity at HK$60 and explain one limitation of using break-even alone to choose a price. (4)',
     'Perceived benefits / cost and return / relative competitor offer → contribution HK$40 → 1,200 units',
     [('Customer value-based pricing starts from perceived convenience and willingness to pay. Test whether students perceive enough value to accept HK$60. (2)','由客覺得值幾多出發。'),
      ('Cost-based pricing starts from costs and adds a return. Estimate per-unit cost at the expected volume and include a target return. (2)','先睇成本同預期 volume。'),
      ('Competition-based pricing considers competitors’ prices, strategies and comparable value, adjusting for differences in convenience. (2)','競品價係參考，叫價唔一定要一樣。'),
      ('Contribution is HK$60 − HK$20 = HK$40 per unit. Break-even quantity is HK$48,000 ÷ HK$40 = 1,200 units. (3)','先減 variable cost，再用 fixed cost 除。'),
      ('Break-even is a financial threshold. It does not show that 1,200 customers will buy at HK$60. (1)','算到幾多先回本，市場需求要另外驗證。')],
      'W10 PDF pp.17–19,35–39。口頭 Review 423–441 行。數值已用 Python 核對。'),
}
assert 48000/(60-20)==1200

def revised_mock(markup):
    for no,(title,stem,keywords,points,source) in FORECAST_ESSAYS.items():
        pattern=re.compile(r'<article class="exam-question"><span class="tag">Q'+str(no)+r' · .*?</article>',re.S)
        markup,count=pattern.subn(essay(no,title,stem,keywords,points,source),markup,1)
        assert count==1,no
    # Preserve 20 questions. Chapter 13 coverage comes from the oral review.
    cards=list(MC_CARD.finditer(markup))
    assert len(cards)==20
    for i, item in reversed(list(zip((9, 17), RESEARCH_MC))):
        match=cards[i]
        markup=markup[:match.start()]+mc_item(f'{i+1}. '+item[0],*item[1:])+markup[match.end():]
    markup=re.sub(r'<p>使用者要求「2026 Sem 2 Mock Paper」；.*?</p>', '<p>2026 年 12 月 17 日 Final · 2026/27 Semester 1。</p>',markup,count=1,flags=re.S)
    markup=markup.replace('W13 research 未列入 Review list，作補充。',
        '口頭 Review 專門提醒 W13 研究方法同資料來源；放兩條 MC 作練習。')
    markup=markup.replace('W13 Research 未列入 Review list，作補充。',
        'W13 research 的口頭提示已加入兩條 MC。')
    return markup

def review_prediction():
    return '''<section id="oral-review"><h2>老師口頭 Review · 今次點押題</h2>
<p class="minute">先背標準分類名；每個解釋可用自己字眼，兩項比較題要寫得比六項列舉題深入。</p>
<ul><li><b>直接提示：</b>示範過嘅 macro forces、skimming vs penetration、Starbucks differentiation／positioning 題目今年唔會原題再出。分類名要準確；同章節嘅新問法仍值得練。</li>
<li><b>補入 W13：</b>老師口頭特別叫同學分清 surveys、experiments、interviews，以及 primary／secondary data。書面 Review 第 33 頁未將 W13 單獨列出，先做方法與資料 MC，三條舊 essay 放 P6 補充。</li>
<li><b>說明力度：</b>六項列舉逐項短解；只比較兩項就按同一維度寫差異、適用條件同例子。</li></ul>
<table><thead><tr><th>先練</th><th>推測題法</th><th>依據</th></tr></thead><tbody>
<tr><td>W7 Targeting</td><td>用新 case 評估 segment 的 size/growth、structural attractiveness 同 company fit，揀 targeting strategy。</td><td>口頭 Review 約 299–335 行；2026-04 Q5 考 segmentation variables。</td></tr>
<tr><td>W8 Product／PLC</td><td>根據 sales／competition 訊號辨 PLC，按階段選 4P 行動。MC 可用情境區分 variability／perishability。</td><td>口頭 Review 335–384 行；2024-12 Q28、2025-12 Q23。</td></tr>
<tr><td>W2 Strategy</td><td>BCG 分資源，或用 Ansoff 選增長路線及解風險。MC 辨別 mission vs objective、內外 SWOT。</td><td>口頭 Review W2 部分；2026-04 Q8、2025-05 Q27。</td></tr>
<tr><td>W3 Microenvironment</td><td>改問 supplier、competitor 或公众點影響公司，配應對措施。</td><td>口頭 Review macro 原題示例及其後的 micro／macro 講解；2023-12 Q21。</td></tr>
<tr><td>W4／W5</td><td>揀兩軸分類 buyer behaviour；或買新系統時判 straight／modified rebuy／new task 同角色。</td><td>口頭 Review consumer／business buyer 部分；2025-05 Q22–23，2026-04 Q1。</td></tr>
<tr><td>W9／W10／W11</td><td>做 IMC/AIDA 情境、三種 pricing bases 或 break-even、比較 VMS／direct channels。</td><td>口頭 Review 385–473 行；2025-12 Q25、2025-05 Q24、2022-12 Q27。</td></tr>
</tbody></table>
<p class="source">依據：你提供嘅 Revision Review 逐字稿、Final Exam Review PDF、八份歷屆卷。以上題法係練習預測。</p>
<p><a href="mock2.html">打開按口頭 Review 更新嘅 Mock 2 →</a></p></section>'''

def overview_extra():
    exam=svg_flow(('3 hours','20 MC / 20','8 essays / 80'),'exam-format-svg')
    cases=''.join(f'<tr><td>{escape(title)}</td><td>W{w}</td><td>{escape(values[-1])}</td>'
                  f'<td><a href="{WEEK_LINKS[w]}#case-w{w}">案例／英文示範</a></td></tr>'
                  for w,values in CASEWORK.items() for title in [values[0]])
    return f'''<section id="paper-format"><h2>考試格式及用法</h2>{exam}
<p>先做歷屆卷，再跟老師 revision 重溫。實戰計時可用 25 分鐘 MC、每條 essay 約 18 分鐘、最後 11 分鐘核對。老師講明 paper-and-pen。Formula sheet 同字數上限仍未確認。</p></section>
<section id="assignment-map"><h2>Assignment／Tutorial 對照</h2><table><thead><tr><th>課業</th><th>Week</th><th>出處</th><th>練習</th></tr></thead><tbody>{cases}</tbody></table>
<p>上面答案按 briefing 同 lecture 自製。Reflective essay 嘅 learning-to-learn 屬獨立 coursework。</p></section>
<section id="memory-check"><h2>入場前必背同易錯</h2><table><thead><tr><th>必背</th><th>最易錯</th></tr></thead><tbody>
<tr><td>BCG：relative share × growth</td><td>高增長、低相對份額係 question mark；先確認你使用邊個市場做分母。</td></tr>
<tr><td>W4：四類 buying behaviour；兩個五步流程</td><td>new-product adoption 同一般 buyer decision process 有唔同起點。</td></tr>
<tr><td>W7：STDP、MASDA</td><td>公司創造 differentiation；position 係客人心目中嘅比較。</td></tr>
<tr><td>W8：三層、四類產品、四項 service 特徵、PLC</td><td>保養係 augmented；空置 capacity 係 perishability；按題目決定計唔計 development。</td></tr>
<tr><td>W9：sender → encoding → message/media → decoding → response → feedback</td><td>Feedback 係傳返俾 sender 嘅 response；記得 noise。</td></tr>
<tr><td>W10：floor / ceiling，3 pricing bases，break-even</td><td>用單價減 variable cost per unit 計 contribution；留意 markup 分母。</td></tr>
<tr><td>W11：channel levels、三種 VMS、四個 logistics functions</td><td>數 intermediaries，conventional channel 嘅成員獨立。</td></tr>
<tr><td>W13：survey／interview／experiment；primary／secondary</td><td>Data 原本為另一目的而收，今次重用屬 secondary。</td></tr></tbody></table></section>'''

WEEK_LINKS={1:'P1-W1-W2.html',2:'P1-W1-W2.html',7:'P3-W5-W7.html',8:'P4-W8-W9.html',9:'P4-W8-W9.html'}
