"""Inline, accessible SVG memory aids for the MM2711 lecture notes."""
from html import escape

WIDTH = 440
INK = "#26394c"
MUTED = "#435b6f"
LINE = "#cbd8e2"
MINT = "#dff5ef"
BLUE = "#e4efff"
PEACH = "#ffeadb"
LILAC = "#eee6ff"
CREAM = "#fff1c9"
PINK = "#fde7ee"
COLORS = (MINT, BLUE, PEACH, LILAC)


def text(x, y, label, *, size=15, weight=500, anchor="start", fill=INK):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}">{escape(label)}</text>')


def rect(x, y, width, height, fill, radius=16, stroke=LINE):
    return (f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" '
            f'fill="{fill}" stroke="{stroke}"/>')


def line(x1, y1, x2, y2, color="#6d899d"):
    return (f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}" stroke-width="2" '
            'fill="none" stroke-linecap="round"/>')


def down(x, y, length=12):
    return (f'<path d="M{x} {y}v{length}m-4 -4l4 4 4 -4" fill="none" '
            'stroke="#477886" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')


ICONS = {
    "heart": '<path d="M0 8L-8 0C-13 -6 -5 -12 0 -6C5 -12 13 -6 8 0Z" fill="#e77f9d" stroke="#954059"/>',
    "star": '<path d="M0 -11L3 -4L11 -3L5 2L7 9L0 5L-7 9L-5 2L-11 -3L-3 -4Z" fill="#f9c55e" stroke="#956015"/>',
    "coin": '<circle r="10" fill="#ffe197" stroke="#98651e" stroke-width="1.5"/><path d="M-3 -4H2Q5 -4 5 -1Q5 1 1 1H-2Q-5 1 -5 4H4M0 -7V7" stroke="#98651e" fill="none" stroke-linecap="round" stroke-width="1.5"/>',
    "question": '<circle r="11" fill="#b9a3f3"/><path d="M-3 -4Q-2 -8 2 -7Q7 -6 4 -2Q1 0 0 2" fill="none" stroke="#4f3a85" stroke-linecap="round" stroke-width="2"/><circle cy="6" r="1.2" fill="#4f3a85"/>',
    "paw": '<path d="M-7 3Q0 -7 7 3Q10 9 4 9Q0 7 -4 9Q-10 9 -7 3Z" fill="#ae9af0"/><circle cx="-8" cy="-3" r="2.4" fill="#ae9af0"/><circle cx="-3" cy="-7" r="2.4" fill="#ae9af0"/><circle cx="3" cy="-7" r="2.4" fill="#ae9af0"/><circle cx="8" cy="-3" r="2.4" fill="#ae9af0"/>',
    "box": '<path d="M-10 -4L0 -9L10 -4V6L0 11L-10 6Z" fill="#f7cb9c" stroke="#875c3d" stroke-width="1.4"/><path d="M-10 -4L0 1L10 -4M0 1V11" fill="none" stroke="#875c3d" stroke-width="1.4"/>',
    "lens": '<circle cx="-2" cy="-2" r="6.5" fill="#cbe4ff" stroke="#3c6390" stroke-width="2"/><path d="M3 3L9 9" stroke="#3c6390" stroke-width="3" stroke-linecap="round"/>',
    "clock": '<circle r="10" fill="#fff2ca" stroke="#906623" stroke-width="1.5"/><path d="M0 -5V0L4 3" fill="none" stroke="#906623" stroke-width="2" stroke-linecap="round"/>',
    "tag": '<path d="M-10 -7H1L10 2L2 10L-10 -2Z" fill="#f8c8da" stroke="#974f72" stroke-width="1.5"/><circle cx="-6" cy="-3" r="1.6" fill="#974f72"/>',
    "chat": '<path d="M-9 -7H9Q11 -7 11 -4V4Q11 7 8 7H-3L-8 11V7Q-11 7 -11 4V-4Q-11 -7 -9 -7Z" fill="#bbecde" stroke="#457f78" stroke-width="1.4"/><path d="M-6 -2H6M-6 2H2" stroke="#457f78" stroke-width="1.4" stroke-linecap="round"/>',
    "spark": '<path d="M0 -11C1 -4 4 -1 11 0C4 1 1 4 0 11C-1 4 -4 1 -11 0C-4 -1 -1 -4 0 -11Z" fill="#ffc983" stroke="#a76c3f"/>',
}


def icon(name, x, y, scale=1):
    return f'<g aria-hidden="true" transform="translate({x} {y}) scale({scale})">{ICONS[name]}</g>'


def mascot(x=394, y=31):
    # The same small bookish cat signs every diagram.
    return f'''<g aria-hidden="true" transform="translate({x} {y})">
      <circle r="25" fill="#ffe6d1"/>
      <path d="M-17 0L-15 -15Q-14 -17 -11 -14L-5 -8Q0 -10 6 -8L12 -14Q14 -16 15 -13L17 1Q20 16 0 17Q-19 17 -17 0Z" fill="#fffdfa" stroke="#8a654e" stroke-width="1.5"/>
      <path d="M-13 -5L-12 -11L-8 -7M9 -7L13 -11L14 -5" fill="#f9b4b6"/>
      <circle cx="-6" cy="3" r="1.4" fill="#4e3c36"/><circle cx="6" cy="3" r="1.4" fill="#4e3c36"/>
      <circle cx="-10" cy="7" r="2" fill="#fac4cc"/><circle cx="10" cy="7" r="2" fill="#fac4cc"/>
      <path d="M-2 6Q0 8 2 6M0 8Q-2 11 -4 9M0 8Q2 11 4 9" fill="none" stroke="#8a654e" stroke-width="1.1" stroke-linecap="round"/>
    </g>'''


def svg(key, title, desc, height, content):
    return (
        f'<svg class="memory-svg" role="img" aria-labelledby="{key}-title {key}-desc" '
        f'viewBox="0 0 {WIDTH} {height}" xmlns="http://www.w3.org/2000/svg">'
        f'<title id="{key}-title">{escape(title)}</title><desc id="{key}-desc">{escape(desc)}</desc>'
        f'{rect(1,1,438,height-2,"#fbfdff",21)}'
        '<g font-family="system-ui, PingFang HK, Noto Sans TC, sans-serif">'
        f'{text(21,37,title,size=19,weight=750)}{mascot()}{content}</g></svg>'
    )


def stack(key, title, cards, *, connected=True):
    """A vertical sequence or independent examples."""
    elements = []
    y = 62
    for index, (label, detail, pict) in enumerate(cards):
        if index and connected:
            elements.append(down(220, y-13, 10))
        elements += [
            rect(22,y,396,55,COLORS[index % len(COLORS)]),
            icon(pict,49,y+26),
            text(72,y+23,label,size=16,weight=750),
            text(72,y+43,detail,size=14,fill=MUTED),
        ]
        y += 70
    desc = "。".join(f"{label}：{detail}" for label, detail, _ in cards)
    return svg(key,title,desc,y-2,"".join(elements))


def matrix(key, title, columns, rowlabels, cells, desc):
    elements = []
    for i, label in enumerate(columns):
        elements.append(text(151+180*i,77,label,size=13,weight=700,anchor="middle",fill=MUTED))
    for row, label in enumerate(rowlabels):
        for j, part in enumerate(label):
            elements.append(text(34,124+87*row+17*j,part,size=13,weight=750,anchor="middle",fill=MUTED))
    for i, (label,detail,pict) in enumerate(cells):
        row,col=divmod(i,2)
        x=66+180*col
        y=91+87*row
        elements += [
            rect(x,y,169,76,COLORS[i]),
            icon(pict,x+143,y+19,.75),
            text(x+10,y+35,label,size=14 if len(label)>20 else 16,weight=750),
            text(x+10,y+57,detail,size=13,fill=MUTED),
        ]
    return svg(key,title,desc,273,"".join(elements))


def pricing():
    elements = [
        rect(53,65,367,52,PINK),
        rect(53,128,367,64,MINT),
        rect(53,203,367,53,CREAM),
        '<path d="M31 247V69m-4 6 4-6 4 6" fill="none" stroke="#477886" stroke-width="2"/>',
        text(66,88,"Value ceiling · 心理可接受上限",weight=750),
        text(66,105,"顧客覺得值幾多？",size=14,fill=MUTED),
        text(66,153,"比較競品同需求 · 選擇可行價位",weight=750),
        text(66,173,"價格亦要配合品牌定位同銷量預測",size=14,fill=MUTED),
        text(66,225,"Cost floor · 長期成本底線",weight=750),
        text(66,243,"價格要考慮成本同合理回報",size=14,fill=MUTED),
        icon("heart",395,89), icon("tag",395,160), icon("coin",395,227),
    ]
    return svg("price-tiers","定價：上限、中間、下限",
               "價格由下往上讀。成本係長期底線，顧客感知價值係上限，中間要考慮需求同競品。",
               273,"".join(elements))


def channels():
    elements = [
        rect(19,61,194,226,MINT),
        rect(227,61,194,226,BLUE),
        text(116,86,"Direct · 0 層中介",weight=750,anchor="middle"),
        text(324,86,"Indirect · 2 層中介",weight=750,anchor="middle"),
    ]
    routes = ((116, ("Producer", "Customer"), (111,230)),
              (324, ("Producer", "Wholesaler", "Retailer", "Customer"), (111,151,191,230)))
    for x,labels,positions in routes:
        for i,(label,y) in enumerate(zip(labels,positions)):
            elements += [rect(x-75,y,150,31,"#ffffff",10), text(x,y+21,label,size=14,anchor="middle")]
            if i+1<len(labels):
                elements.append(down(x,y+32,positions[i+1]-y-35))
    elements += [text(220,308,"計中介層數：唔計 Producer 同 Customer",size=14,anchor="middle",fill=MUTED)]
    return svg("channel-steps","貨物由邊個交到客手？",
               "Direct 由生產商直接去顧客。右邊例子經批發商和零售商，有兩層 intermediaries。",
               325,"".join(elements))


def communication():
    elements = [
        rect(22,62,396,49,BLUE),
        rect(22,126,396,49,MINT),
        rect(22,190,396,49,LILAC),
        text(46,84,"Sender → Encoding",weight=750),
        text(46,102,"將品牌意思變成文字、圖案或聲音",size=14,fill=MUTED),
        text(46,148,"Message → Media → Receiver decodes",weight=750),
        text(46,166,"訊息經渠道送出，由接收者自行解讀",size=14,fill=MUTED),
        text(46,212,"Receiver response → Feedback",weight=750),
        text(46,230,"Feedback 係傳返俾 sender 嗰部分反應",size=14,fill=MUTED),
        down(220,112,11), down(220,176,11),
        icon("chat",394,86), icon("spark",394,150), icon("heart",394,214),
        rect(22,251,396,39,CREAM),
        text(220,276,"Noise 可以喺傳訊過程干擾理解",size=14,weight=700,anchor="middle"),
    ]
    return svg("communication-path","訊息由發送到回流",
               "Sender 編碼，message 經 media，receiver 解碼並作出反應。其中傳返 sender 嘅部分係 feedback；noise 可干擾傳訊。",
               307,"".join(elements))


def lifecycle():
    elements = [
        text(27,76,"Sales",size=13,weight=750,fill=MUTED),
        line(52,85,52,197),
        line(52,197,419,197),
        '<path d="M106 87V197M176 87V197M249 87V197M329 87V197" fill="none" stroke="#c7d6df" stroke-dasharray="3 4"/>',
        '<path d="M52 197H106C128 197 154 184 171 160S202 112 236 101S288 88 320 94S366 113 414 162" fill="none" stroke="#0c7568" stroke-width="4" stroke-linecap="round"/>',
        text(415,246,"Time →",size=12,anchor="end",fill=MUTED),
        text(91,218,"Development",size=11,anchor="middle",fill=MUTED),
        text(170,242,"Introduction",size=12,anchor="middle",fill=MUTED),
        text(227,219,"Growth",size=12,anchor="middle",fill=MUTED),
        text(303,242,"Maturity",size=12,anchor="middle",fill=MUTED),
        text(375,219,"Decline",size=12,anchor="middle",fill=MUTED),
        icon("spark",293,80,.85),
    ]
    return svg("product-life","產品生命週期 · 銷售示意",
               "Sales 未上市時為零，introduction 慢升，growth 加速，maturity 高位放緩，decline 下降。曲線係典型示意。",
               259,"".join(elements))


def research():
    cards = (
        ("Primary data", "為今次研究新收集", "lens"),
        ("Secondary data", "早已為其他目的收集", "box"),
        ("Survey / Interview", "Survey 有系統問；interview 可深入追問", "chat"),
        ("Experiment", "操弄變數再比較，適合測因果", "spark"),
    )
    return stack("research-methods","研究選擇：資料同方法分開諗",cards,connected=False)


def pack(key, title, image, takeaway):
    return (f'<figure class="memory-figure" id="visual-{key}">'
            f'<figcaption><strong>{escape(title)}</strong></figcaption>{image}'
            f'<p class="memory-takeaway">{escape(takeaway)}</p></figure>')


def visual_notes(week):
    drawings = {
        1: (("need-want-demand","Need／Want／Demand",
             stack("needs-flow","由肚餓到買到飯",(
                 ("Need · 有基本需要","我肚餓，想食啲嘢。","heart"),
                 ("Want · 想要特定選擇","我想食叉燒飯。","box"),
                 ("Demand · 有購買力支持","我願意買，而且有錢畀。","coin"))),
             "見到 buying power（購買力）先認 Demand。"),),
        2: (("bcg-matrix","BCG Matrix",
             matrix("bcg-visual","BCG 四格 · 先睇兩條軸",
                    ("Relative share 低","Relative share 高"), (("Growth","高"),("Growth","低")),
                    (("Question Mark","揀值唔值得加投資","question"),("Star","支持增長、守住份額","star"),
                     ("Dog","評估縮減或退出","paw"),("Cash Cow","產生現金供其他業務","coin")),
                    "市場增長高：低份額 Question Mark，高份額 Star。市場增長低：低份額 Dog，高份額 Cash Cow。"),
             "圖由低份額畫到高份額。卷上兩邊掉轉都要跟軸名判格。"),),
        3: (("micro-macro","Micro／Macro Environment",
             stack("env-actors","認清邊個影響公司",(
                 ("Micro · 直接互動嘅 actors","例如公司自己、供應商、競品、顧客。","lens"),
                 ("Macro · 較廣泛嘅外圍 forces","例如人口、經濟、自然、科技、政治、文化。","spark")),connected=False),
             "某供應商加價係 micro 線索。整體通脹令購買力下降係 macro 線索。"),),
        4: (("buying-behaviour","四種 Buying Decision Behaviour",
             matrix("buying-matrix","選買家行為 · 先問兩條問題",
                    ("品牌差異小","品牌差異大"), (("涉入","高"),("涉入","低")),
                    (("Dissonance-reducing","例如買差唔多嘅地板","heart"),("Complex","例如仔細比對電腦","lens"),
                     ("Habitual","例如順手買慣用鹽","box"),("Variety-seeking","例如想試新口味零食","spark")),
                    "高涉入：差異小係 dissonance-reducing，差異大係 complex。低涉入：差異小係 habitual，差異大係 variety-seeking。"),
             "Involvement 問買錯嘅代價；brand differences 問買家覺得牌子有幾唔同。"),),
        5: (("rebuy-situations","三種 B2B Buying Situations",
             stack("buying-situations","辦公室貓店補貨",(
                 ("Straight rebuy","照舊補貨，規格同條款無改。","box"),
                 ("Modified rebuy","買過，但今次改規格、價格或供應商。","tag"),
                 ("New task","第一次買，要做更多搜尋同評估。","lens")),connected=False),
             "先問買過未；買過再睇規格、條款或供應商有冇改。"),),
        7: (("stdp","STDP 四步",
             stack("targeting-stages","貓咖啡店準備上市",(
                 ("Segmentation · 分組","按用途分自修客、聚會客。","lens"),
                 ("Targeting · 揀客","資源有限，先服務附近自修客。","star"),
                 ("Differentiation · 做出差異","提供安靜座位、插座同清晰定價。","spark"),
                 ("Positioning · 心中印象","讓目標客想到「最適合自修嘅咖啡店」。","heart"))),
             "公司做出 differentiation；positioning 要睇顧客點樣同競爭對手比較。"),),
        8: (("service-traits","四種 Service Characteristics",
             stack("four-services","用入住酒店記四個特徵",(
                 ("Intangibility · 難預先檢驗","未入住，難完整體驗服務。","lens"),
                 ("Inseparability · 提供與消費相連","例如前台職員同住客即場互動。","chat"),
                 ("Variability · 質素可以有差異","唔同職員或時段，體驗可能唔同。","spark"),
                 ("Perishability · 產能唔可以儲","今晚空房，聽晚賣唔返今晚。","clock")),connected=False),
             "「因人／時間表現唔同」係 variability；「錯過時段就無法補賣」係 perishability。"),
             ("plc-curve","Product Life Cycle",
              lifecycle(),"Describe 要解階段特徵。Recommend 再按 stage 提合適嘅 4P 行動。")),
        9: (("communication","Marketing Communication 流程",communication(),
             "客人覺得有趣係 response；佢將意見留言俾公司先係 feedback。"),),
        10: (("pricing-boundaries","Price Floor ／ Price Ceiling",pricing(),
             "競品價係比較基準。如果顧客可接受價低於成本，先考慮降成本或者提升感知價值。"),),
        11: (("distribution","Direct ／ Indirect Channel",channels(),
             "Indirect channel 可以有一層或多層中介。右圖係經 wholesaler 同 retailer 嘅例子。"),),
        13: (("research","Primary／Secondary Data 同 Research Methods",research(),
             "資料類別睇原本收集目的；方法睇你想了解分佈、深入原因，定檢驗因果。"),),
    }
    return "".join(pack(*item) for item in drawings.get(week, ()))
