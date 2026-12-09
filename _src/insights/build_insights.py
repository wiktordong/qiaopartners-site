"""Builds the Insights section: /insights/ (English articles), /zh/insights/ (Chinese articles from articles_zh.py)
plus /pl/insights/ and /ru/insights/ indexes.
Articles are released one a week: only articles whose RELEASE date is on or before today (Warsaw time) are built.
Called from _src/build.py; can also run alone: python3 _src/insights/build_insights.py"""
import json, re, shutil, sys
from datetime import date, datetime
from html import escape
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from articles import ARTICLES, SERIES  # noqa: E402
from articles_zh import ZH, ALT_ZH, SERIES_ZH  # noqa: E402
from articles_pl import PL, ALT_PL, TOPIC as TOPIC_PL  # noqa: E402
from articles_ru import RU, ALT_RU, TOPIC as TOPIC_RU  # noqa: E402
import articles_policy as POL  # noqa: E402

ARTICLES = list(ARTICLES) + [POL.A_EN]

# Full article translations per language; every article must exist in every language.
TR = {"zh": ZH, "pl": PL, "ru": RU}
for _k in TR:
    TR[_k][POL.SLUG] = POL.TR[_k]
ALT_TR = {"zh": ALT_ZH, "pl": ALT_PL, "ru": ALT_RU}
MENU = {"en": "Menu", "pl": "Menu", "zh": "菜单", "ru": "Меню"}
ONPAGE = {"en": "On this page", "zh": "本页内容", "pl": "W tym artykule", "ru": "В этой статье"}
TOPIC = {"zh": SERIES_ZH["topic"], "pl": TOPIC_PL, "ru": TOPIC_RU}

SITE = "https://qiaopartners.eu"
AUTHOR = "Qiao Partners"   # byline shows the role, not a personal name (Nov 2026)
AUTHOR_T = {"en": "CEO", "pl": "CEO", "zh": "首席执行官", "ru": "Генеральный директор"}
TODAY = datetime.now(ZoneInfo("Europe/Warsaw")).date()

# One article a week: parts 1–2 went out on Sundays 1 and 8 Nov 2026; from part 3 every Monday. Edit dates here to change the schedule.
RELEASE = {
    "europe-energy-market-2026": date(2026, 11, 1),
    "european-biomethane-market-2026": date(2026, 11, 8),
    "biomethane-equipment-market-europe": date(2026, 11, 16),
    "china-europe-biomethane-investment": date(2026, 11, 23),
    "biomethane-revenue-stack-eu-regulation": date(2026, 11, 30),
    "poland-biomethane-market-2026": date(2026, 12, 7),
    POL.SLUG: date(2026, 12, 9),
}

# Series an article belongs to: URL folder, series name (None = no series label) and topic, per language.
# Dec 2026: the biomethane series label is no longer shown; its one public article keeps its URL and is filed under "Energy markets".
SER = {
    "biomethane": dict(path="biomethane", name=None,
                       topic={"en": "Energy markets", "pl": "Rynki energii", "zh": "能源市场", "ru": "Энергетические рынки"}),
    "industrial-policy": dict(path="industrial-policy",
                              name={"en": "Europe's industrial policy", "pl": "Polityka przemysłowa Europy", "zh": "欧洲产业政策", "ru": "Промышленная политика Европы"},
                              topic={"en": "Industrial policy", "pl": "Polityka przemysłowa", "zh": "产业政策", "ru": "Промышленная политика"}),
}
LOCALIZATION_SLUG = POL.SLUG


def ser(a):
    return SER[a.get("series", "biomethane")]

# 13 Nov 2026: Wiktor decided to publish part 1 only; no further biomethane articles.
# Articles listed here are kept in the source but NOT built or listed (held back pending a conflict-of-interest
# check with Wiktor's employer). Remove a slug from this set to bring it back on its RELEASE date.
HIDDEN = {
    "european-biomethane-market-2026",
    "biomethane-equipment-market-europe",
    "china-europe-biomethane-investment",
    "biomethane-revenue-stack-eu-regulation",
    "poland-biomethane-market-2026",
}

UI = {
    "en": dict(lang="en", base="/", ins="/insights/", label="EN", h1="Insights",
               dek="Research on European markets, regulation and industrial policy for manufacturers entering Europe from China.",
               series="Series", latest="Latest", parts="part series", part="Part", of="of", read="min read",
               next="Next in the series", out="Published", toc="In this series", topics="Topics", keypoints="Key points",
               prev="Previous", nxt="Next", crumbs="Insights", note="", banner="Now booking market checks for Q1 2027",
               cta_p="Need help entering the European market? Book a 30-minute market check.", cta_b="Book a call",
               nav=[("About", "/#about"), ("Services", "/#services"), ("Market trends", "/#sectors"), ("Insights", "/insights/"), ("Contact", "/#contact")],
               foot="Qiao Partners provides commercial advisory services. This material is for information only and is not investment advice. Views are those of Qiao Partners at the date of publication."),
    "pl": dict(lang="pl", base="/pl/", ins="/pl/insights/", label="PL", h1="Analizy",
               dek="Analizy europejskich rynków, regulacji i polityki przemysłowej dla producentów wchodzących do Europy z Chin.",
               series="Seria", latest="Najnowsze", parts="części", part="Część", of="z", read="min czytania",
               next="Następna część", out="Opublikowano", toc="W tej serii", topics="Tematy", keypoints="Najważniejsze",
               prev="Poprzednia", nxt="Następna", crumbs="Analizy",
               note="Artykuły publikujemy najpierw po angielsku. Wersja polska wkrótce.",
               banner="Przyjmujemy rezerwacje rozmów na I kwartał 2027",
               cta_p="Potrzebują Państwo wsparcia w wejściu na rynek europejski? Umów 30-minutową rozmowę o rynku.", cta_b="Umów rozmowę",
               nav=[("O nas", "/pl/#about"), ("Usługi", "/pl/#services"), ("Trendy rynkowe", "/pl/#sectors"), ("Analizy", "/pl/insights/"), ("Kontakt", "/pl/#contact")],
               foot="Qiao Partners świadczy usługi doradztwa biznesowego. Materiały mają charakter wyłącznie informacyjny i nie stanowią doradztwa inwestycyjnego."),
    "zh": dict(lang="zh-CN", base="/zh/", ins="/zh/insights/", label="中文", h1="洞察",
               dek="面向进入欧洲的中国制造企业：关于欧洲市场、监管与产业政策的研究。",
               series="系列", latest="最新", parts="篇系列", part="第", of="篇，共", read="分钟阅读",
               next="系列下一篇", out="发布于", toc="本系列", topics="主题", keypoints="要点",
               prev="上一篇", nxt="下一篇", crumbs="洞察",
               note="文章先以英文发布，中文版即将推出。",
               banner="现可预约2027年第一季度市场评估",
               cta_p="需要进入欧洲市场的支持？预约30分钟市场评估。", cta_b="预约沟通",
               nav=[("关于我们", "/zh/#about"), ("服务", "/zh/#services"), ("市场趋势", "/zh/#sectors"), ("洞察", "/zh/insights/"), ("联系我们", "/zh/#contact")],
               foot="Qiao Partners 提供商业咨询服务。本材料仅供参考，不构成投资建议。"),
    "ru": dict(lang="ru", base="/ru/", ins="/ru/insights/", label="RU", h1="Аналитика",
               dek="Исследования европейских рынков, регулирования и промышленной политики для производителей, выходящих в Европу из Китая.",
               series="Серия", latest="Новое", parts="частей", part="Часть", of="из", read="мин чтения",
               next="Следующая часть", out="Опубликовано", toc="В этой серии", topics="Темы", keypoints="Главное",
               prev="Предыдущая", nxt="Следующая", crumbs="Аналитика",
               note="Статьи сначала публикуются на английском языке. Русская версия скоро появится.",
               banner="Открыта запись на оценку рынка на I квартал 2027 года",
               cta_p="Нужна помощь с выходом на европейский рынок? Запишитесь на 30-минутную оценку рынка.", cta_b="Записаться на звонок",
               nav=[("О нас", "/ru/#about"), ("Услуги", "/ru/#services"), ("Рыночные тренды", "/ru/#sectors"), ("Аналитика", "/ru/insights/"), ("Контакты", "/ru/#contact")],
               foot="Qiao Partners оказывает коммерческие консультационные услуги. Материалы носят исключительно информационный характер и не являются инвестиционной рекомендацией."),
}

SERIES_T = {
    "pl": dict(name="Rozbudowa rynku biometanu",
               dek="Sześcioczęściowa seria o europejskim rynku gazu odnawialnego: jak bardzo urósł, czego wymaga cel na 2030 r., gdzie trafią urządzenia i kapitał oraz jak przepisy kształtują przychody instalacji."),
    "zh": dict(name="欧洲生物甲烷产业扩张",
               dek="六篇系列文章，解读欧洲可再生天然气市场：当前规模、实现2030年目标的条件、设备与资本的流向，以及法规如何决定项目收益。"),
    "ru": dict(name="Рост рынка биометана в Европе",
               dek="Серия из шести статей о европейском рынке возобновляемого газа: насколько он вырос, что нужно для цели 2030 года, куда пойдут оборудование и капитал и как регулирование определяет доходы установок."),
}

ART_T = {
    "europe-energy-market-2026": {
        "pl": ("Szok gazowy w Europie w 2026 r. i argumenty za krajowym gazem",
               "Cena gazu TTF wzrosła od lutego niemal trzykrotnie. Biometan przestał być wyłącznie narzędziem klimatycznym i stał się kwestią bezpieczeństwa dostaw, a to zmienia, kto go kupuje i dlaczego."),
        "zh": ("2026年欧洲天然气冲击与本土气源的价值",
               "自2月以来，荷兰TTF天然气价格上涨近两倍。生物甲烷由此从气候工具变为供应安全问题，这也改变了买家是谁以及他们为何购买。"),
        "ru": ("Газовый шок в Европе в 2026 году и аргументы в пользу собственного газа",
               "С февраля цена газа на TTF выросла почти втрое. Биометан перестал быть только климатическим инструментом и стал вопросом безопасности поставок, а это меняет то, кто его покупает и зачем.")},
    "european-biomethane-market-2026": {
        "pl": ("Biometan na poziomie 8 mld m³: ile Europa osiągnęła i ile jej brakuje",
               "Zainstalowana moc wzrosła w ciągu roku o 17%, a zobowiązania inwestycyjne sięgnęły 36 mld euro. Nawet jeśli powstaną wszystkie ogłoszone projekty, Europa osiągnie mniej więcej połowę celu na 2030 r."),
        "zh": ("生物甲烷达到80亿立方米：欧洲走了多远，还差多少",
               "一年内装机容量增长17%，投资承诺达到360亿欧元。即使所有已公布项目全部建成，欧洲也只能完成2030年目标的一半左右。"),
        "ru": ("Биометан на уровне 8 млрд м³: чего Европа достигла и сколько ещё не хватает",
               "Установленная мощность за год выросла на 17%, инвестиционные обязательства достигли €36 млрд. Даже если все объявленные проекты будут построены, Европа выполнит лишь около половины цели на 2030 год.")},
    "biomethane-equipment-market-europe": {
        "pl": ("6500 instalacji do zbudowania: gdzie trafią europejskie wydatki na urządzenia do biometanu",
               "Osiągnięcie celu na 2030 r. wymaga ponad czterokrotnie szybszej budowy niż obecnie. Wąskim gardłem nie są już surowce i finansowanie, lecz moce produkcyjne i wykonawcze."),
        "zh": ("建设6500座工厂：欧洲生物甲烷设备支出流向何处",
               "实现2030年目标需要目前年建设速度的四倍以上。瓶颈已从原料和融资转向制造与施工能力。"),
        "ru": ("6500 установок: куда пойдут расходы Европы на оборудование для биометана",
               "Чтобы достичь цели 2030 года, строить нужно более чем в четыре раза быстрее, чем сейчас. Узким местом стали уже не сырьё и финансирование, а производственные и строительные мощности.")},
    "china-europe-biomethane-investment": {
        "pl": ("Chiny a rozbudowa europejskiego biometanu: struktury, które działają",
               "Europie brakuje mocy produkcyjnych do budowy biometanowni. Chińscy dostawcy je mają, ale mierzą się z ostrzejszą polityką przemysłową UE. Struktura wejścia na rynek jest dziś równie ważna jak cena."),
        "zh": ("中国与欧洲生物甲烷产业扩张：行之有效的合作结构",
               "欧洲缺乏建设生物甲烷工厂的制造能力。中国供应商具备这一能力，但面临更严格的欧盟产业政策。如今，市场进入的结构与价格同样重要。"),
        "ru": ("Китай и рост европейского биометана: структуры, которые работают",
               "Европе не хватает производственных мощностей для строительства биометановых установок. У китайских поставщиков они есть, но им приходится учитывать более жёсткую промышленную политику ЕС. Структура выхода на рынок сегодня так же важна, как цена.")},
    "biomethane-revenue-stack-eu-regulation": {
        "pl": ("Struktura przychodów biometanowni: jak przepisy UE wyznaczają zarobki instalacji",
               "Biometanownia sprzedaje gaz oraz zestaw atrybutów tworzonych przez prawo. Większość wartości zależy od tego, który odbiorca otrzyma który atrybut, i od tego, by nigdy nie rozliczyć tej samej korzyści dwa razy."),
        "zh": ("生物甲烷收入结构：欧盟法规如何决定工厂收益",
               "生物甲烷工厂出售的是天然气以及一系列由法律创设的属性。大部分价值取决于哪个买家获得哪项属性，以及同一收益绝不能重复申报。"),
        "ru": ("Структура доходов биометановой установки: как регулирование ЕС определяет выручку",
               "Биометановая установка продаёт газ и набор атрибутов, созданных законом. Большая часть стоимости зависит от того, какой покупатель получает какой атрибут, и от того, чтобы одна и та же выгода никогда не учитывалась дважды.")},
    "poland-biomethane-market-2026": {
        "pl": ("Polska: kolejny europejski rynek biometanu",
               "Do 2025 r. Polska była największą luką na europejskiej mapie biometanu. W 2026 r. zyskała system aukcyjny, program dotacji i prostsze zasady przyłączania do sieci. Okno na wczesne pozycje to lata 2026–2028."),
        "zh": ("波兰：欧洲下一个生物甲烷市场",
               "到2025年，波兰一直是欧洲生物甲烷版图上最大的空白。2026年，波兰推出了竞拍机制、补贴计划和更简便的并网规则。2026至2028年是抢占先机的窗口期。"),
        "ru": ("Польша: следующий рынок биометана в Европе",
               "До 2025 года Польша была крупнейшим белым пятном на европейской карте биометана. В 2026 году в стране появились аукционы, программа субсидий и упрощённые правила подключения к сети. Окно для ранних позиций — 2026–2028 годы.")},
}

# Insights photos (img/insights/), kept separate from the home-page photos. file: (alt text, crop focus)
PHOTO = {
    "insights/crossroads.jpg": ("A person standing at a road junction with arrows pointing in four directions", "50% 50%"),
    "insights/eu-flag-mountains.jpg": ("European Union flag flying against misty mountains", "50% 45%"),
    "insights/biomethane-domes.jpg": ("Biomethane plant with green digester domes in a field", "50% 55%"),
    "insights/field-road-truck.jpg": ("Red truck on a straight dirt road through green crop fields, seen from above", "50% 72%"),
    "insights/biomethane-plant-trucks.jpg": ("Biomethane plant with feedstock trucks arriving", "50% 55%"),
    "insights/solar-crew.jpg": ("Workers in red helmets installing solar panels", "50% 40%"),
    "insights/handshake-close.jpg": ("Close-up of a business handshake across a table", "50% 52%"),
    "insights/solar-handshake-sunset.jpg": ("Two engineers shaking hands on a solar roof at sunset", "50% 55%"),
    "insights/eu-flags-berlaymont.jpg": ("European Union flags outside the European Commission building", "50% 35%"),
    "insights/solar-wind-coast.jpg": ("Solar panels and wind turbines by the coast", "50% 45%"),
    "insights/wind-patchwork.jpg": ("Wind turbine among patchwork farm fields, seen from above", "50% 50%"),
    "insights/tractor-mowing.jpg": ("Tractor mowing a green field, seen from above", "50% 58%"),
    "insights/solar-lake.jpg": ("Solar panels along a winding path beside a lake, seen from above", "50% 50%"),
    "insights/solar-field-aerial.jpg": ("Rows of solar panels and power lines in a large solar field, seen from above", "50% 50%"),
    "insights/containers.jpg": ("Stacked shipping containers", "50% 40%"),
    "insights/solar-forest-canopy.jpg": ("Solar panels set among forest trees, seen from above", "50% 50%"),
    "insights/charging-mountain.jpg": ("Fast chargers and an electric car at a mountain roadside", "50% 72%"),
    "insights/handshake-tower.jpg": ("Two people shaking hands in silhouette in a glass tower", "50% 55%"),
    "insights/solar-forest-aerial.jpg": ("Rows of solar panels beside a forest, seen from above", "50% 50%"),
    "insights/winding-road-fields.jpg": ("A winding road through farmland, seen from above", "50% 45%"),
}
ALT = {k: v[0] for k, v in PHOTO.items()}
# (card thumbnail, cover, photo break inside the article): three different photos per article
IMG = {
    "europe-energy-market-2026": ("insights/eu-flag-mountains.jpg", "insights/crossroads.jpg", "insights/containers.jpg"),
    "european-biomethane-market-2026": ("insights/field-road-truck.jpg", "insights/biomethane-domes.jpg", "insights/solar-forest-canopy.jpg"),
    "biomethane-equipment-market-europe": ("insights/solar-crew.jpg", "insights/biomethane-plant-trucks.jpg", "insights/charging-mountain.jpg"),
    "china-europe-biomethane-investment": ("insights/solar-handshake-sunset.jpg", "insights/handshake-close.jpg", "insights/handshake-tower.jpg"),
    "biomethane-revenue-stack-eu-regulation": ("insights/solar-wind-coast.jpg", "insights/eu-flags-berlaymont.jpg", "insights/solar-forest-aerial.jpg"),
    "poland-biomethane-market-2026": ("insights/tractor-mowing.jpg", "insights/wind-patchwork.jpg", "insights/solar-lake.jpg"),
    POL.SLUG: ("insights/eu-flags-berlaymont.jpg", "insights/handshake-tower.jpg", "insights/winding-road-fields.jpg"),
}
HUB_IMG, SERIES_IMG = "insights/solar-field-aerial.jpg", "insights/winding-road-fields.jpg"


def alt(f, k="en"):
    return ALT_TR.get(k, {}).get(f, ALT[f])


def img(f, cls, lazy=True, pos=None, k="en"):
    pos = pos or PHOTO[f][1]
    return (f'<img class="{cls}" src="/img/{f}" alt="{escape(alt(f, k))}" style="object-position:{pos}"'
            f'{" loading=\"lazy\"" if lazy else ""} decoding="async">')


def slugify(t):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", t).lower()).strip("-")[:60]


def enrich(body, mid, k="en"):
    """Give each section heading an id (for the contents list) and add a photo break after the third paragraph."""
    heads = []

    def h2(m):
        t = m.group(1)
        i = slugify(t) or f"s{len(heads) + 1}"
        heads.append((i, re.sub(r"<[^>]+>", "", t)))
        return f'<h2 id="{i}">{t}</h2>'
    body = re.sub(r"<h2>(.*?)</h2>", h2, body, flags=re.S)
    parts = body.split("</p>")
    if len(parts) > 4:
        photo = f'<figure class="photo-break">{img(mid, "pb-img", k=k)}<figcaption>{escape(alt(mid, k))}</figcaption></figure>'
        body = "</p>".join(parts[:3]) + "</p>" + photo + "</p>".join(parts[3:])
    return body, heads


MEMBER = {"en": "Member of SinoCham · Polish-Chinese General Chamber of Commerce",
          "pl": "Członek SinoCham · Polsko-Chińska Główna Izba Gospodarcza",
          "zh": "会员单位：SinoCham · 波兰中国总商会",
          "ru": "Член SinoCham · Польско-Китайская генеральная торговая палата"}

LOGO = '''<a class="q-logo" href="{home}" aria-label="Qiao Partners"><svg viewBox="0 0 108 50" aria-hidden="true">
<path d="M12 16 Q54 -10 96 16" fill="none" stroke="#8EC5F0" stroke-width="2.4" stroke-linecap="round"/>
<text class="word" x="0" y="48" textLength="108" lengthAdjust="spacing">QIAO</text></svg><span class="partners">Partners</span></a>'''

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@300;400;500;600'
         '&family=Noto+Sans+SC:wght@300;400;500&family=Golos+Text:wght@400;500;600&display=swap">')


SHOW_DRAFTS = False  # True only for local review; drafts are never built for the live site


def published():
    return [a for a in ARTICLES if a["slug"] not in HIDDEN and RELEASE[a["slug"]] <= TODAY and (SHOW_DRAFTS or not a.get("draft"))]


def listed():
    """Published and not a draft: what the Insights list, home page, sitemap and llms.txt show."""
    return [a for a in published() if not a.get("draft")]


def link_for(slug, k):
    """URL of a built article in language k, or None if it is not built."""
    for a in published():
        if a["slug"] == slug:
            return art_url(a, k)
    return None


def upcoming():
    return [a for a in ARTICLES if a["slug"] not in HIDDEN and RELEASE[a["slug"]] > TODAY]


def fdate(d, lang):
    if lang == "pl":
        m = ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "września", "października", "listopada", "grudnia"]
        return f"{d.day} {m[d.month - 1]} {d.year}"
    if lang == "zh":
        return f"{d.year}年{d.month}月{d.day}日"
    if lang == "ru":
        m = ["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября", "ноября", "декабря"]
        return f"{d.day} {m[d.month - 1]} {d.year} г."
    return d.strftime("%-d %B %Y")


def read_min(a):
    return max(3, round((len(re.sub(r"<[^>]+>", " ", a["body"]).split()) + 60 * len(a["keypoints"])) / 220))


def visible():
    return [a for a in ARTICLES if a["slug"] not in HIDDEN]


def page(k, title, desc, url, css, body, ld, lang_paths, og="website"):
    """Wrap an Insights body in the shared site chrome (same header, footer and styles as the rest of the site)."""
    sys.path.insert(0, str(HERE.parent))
    import chrome
    u = UI[k]
    paths = dict(lang_paths)
    cta = f'''<section class="ins-cta"><div class="wrap"><p>{escape(u["cta_p"])}</p><a class="btn solid" href="{chrome.url(k, "contact")}">{escape(u["cta_b"])} <span class="ar" aria-hidden="true">→</span></a></div></section>
<div class="wrap"><p class="ins-note">{escape(u["foot"])}</p></div>'''
    full = f'<div class="ins">{body}</div>{cta}'
    ld_list = [ld, chrome.org_ld(k)]
    extra = f'<link rel="stylesheet" href="/insights/insights.css?v={_css_v()}">'
    doc = chrome.document(k, "insights", title, desc, paths, full, ld_list, True, og_type=og)
    return doc.replace("</head>", extra + "\n</head>", 1)


def _css_v():
    import hashlib
    return hashlib.md5((HERE / "insights.css").read_bytes()).hexdigest()[:8]


def latest(k, n=3):
    """Newest published articles for the home page: (title, url, image, alt, date)."""
    out = []
    for a in list(reversed(listed()))[:n]:
        out.append((t_art(a, k)[0], art_url(a, k), IMG[a["slug"]][0], alt(IMG[a["slug"]][0], k), fdate(RELEASE[a["slug"]], k)))
    return out


def has_tr(a, k):
    return a["slug"] in TR.get(k, {})


def art_url(a, k="en"):
    pre = UI[k]["base"].rstrip("/") if has_tr(a, k) else ""
    return f"{pre}/insights/{ser(a)['path']}/{a['slug']}/"


def loc(a, k):
    """Article fields in language k (falls back to English)."""
    return {**a, **TR[k][a["slug"]]} if has_tr(a, k) else a


def t_art(a, k):
    if k == "en":
        return a["title"], a["standfirst"]
    if has_tr(a, k):
        return TR[k][a["slug"]]["title"], TR[k][a["slug"]]["standfirst"]
    return ART_T[a["slug"]][k]


def t_series(k):
    return (SERIES["name"], SERIES["dek"]) if k == "en" else (SERIES_T[k]["name"], SERIES_T[k]["dek"])


def hub(k, css):
    u, pub, up = UI[k], listed(), []
    name, dek = t_series(k)
    total = len(visible())
    toc = "".join(f'<li><a href="{art_url(a, k)}"><span class="toc-n">{a["part"]:02d}</span><span class="toc-t">{escape(t_art(a, k)[0])}</span></a></li>' for a in pub)
    nxt = ""
    if up:
        a = up[0]
        nxt = f'<p class="upcoming">{escape(u["next"])}: <b>{escape(t_art(a, k)[0])}</b> · {fdate(RELEASE[a["slug"]], k)}</p>'
    soon = "".join(f'''<article class="card soon"><a class="thumb" tabindex="-1" aria-hidden="true">{img(IMG[a["slug"]][0], "")}</a>
<div class="eyebrow">{escape(u["next"])} · {fdate(RELEASE[a["slug"]], k)}</div>
<h3>{escape(t_art(a, k)[0])}</h3><p>{escape(t_art(a, k)[1])}</p></article>''' for a in up[:2])
    cards = "".join(f'''<article class="card"><a class="thumb" href="{art_url(a, k)}" tabindex="-1" aria-hidden="true">{img(IMG[a["slug"]][0], "", k=k)}</a><div class="eyebrow">{escape(ser(a)["topic"][k])}</div>
<h3><a href="{art_url(a, k)}">{escape(t_art(a, k)[0])}</a></h3><p>{escape(t_art(a, k)[1])}</p>
<div class="meta">{fdate(RELEASE[a["slug"]], k)} · {read_min(a)} {escape(u["read"])}</div></article>''' for a in reversed(pub))
    show_note = u["note"] and any(not has_tr(a, k) for a in pub)
    note = f'<p class="lang-note">{escape(u["note"])}</p>' if show_note else ""
    series_html = ""
    _unused = (f'''<div class="section-h"><h2>{escape(u["series"])}</h2></div>
<section class="series-feature"><div>
<figure class="series-pic">{img(SERIES_IMG, "")}</figure>
<div class="eyebrow">{total}-{escape(u["parts"])}</div>
<h3>{escape(name)}</h3><p>{escape(dek)}</p>{nxt}</div>
<ol class="toc">{toc}</ol></section>
''') if total > 1 else ""
    body = f'''<div class="wrap">
<section class="hub-hero"><div><div class="eyebrow">Qiao Partners</div><h1>{escape(u["h1"])}</h1><p>{escape(u["dek"])}</p>{note}</div>
<figure class="hub-pic">{img(HUB_IMG, "", lazy=False)}</figure></section>
{series_html}<div class="section-h"><h2>{escape(u["latest"])}</h2></div>
<div class="cards">{cards}{soon}</div>
</div>'''
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": f"{u['h1']} | Qiao Partners", "url": f"{SITE}{u['ins']}",
          "inLanguage": u["lang"], "publisher": {"@type": "Organization", "name": "Qiao Partners", "url": SITE},
          "hasPart": [{"@type": "Article", "headline": t_art(a, k)[0], "url": f"{SITE}{art_url(a, k)}"} for a in pub]}
    paths = {x: UI[x]["ins"] for x in UI}
    return page(k, f"{u['h1']} | Qiao Partners", u["dek"], u["ins"], css, body, ld, paths)


def part_of(n, k):
    if True:  # one article per series for now: no "part x of y"
        return ""
    if k == "zh":
        return f"第{n}篇，共{len(visible())}篇"
    u = UI[k]
    return f"{u['part']}\u00a0{n}\u00a0{u['of']}\u00a0{len(visible())}"


def article(i, css, k="en"):
    """Article page in language k (k must be "en" or have a translation in TR)."""
    src = published()[i]
    pub = [b for b in published() if b.get("series", "biomethane") == src.get("series", "biomethane") and (not b.get("draft") or b is src)]
    a = loc(src, k)
    u = UI[k]
    topic = ser(src)["topic"][k]
    sname = ser(src)["name"][k] if ser(src)["name"] else topic
    zh = k == "zh"
    kp = "".join(f"<li>{escape(x)}</li>" for x in a["keypoints"])
    rail = "".join(f'<li><a href="{art_url(b, k)}"{" aria-current=\"page\"" if b is src else ""}><span>{b["part"]:02d}</span><span>{escape(loc(b, k)["short"])}</span></a></li>' for b in pub)
    up = []
    if up:
        rail += f'<li><span class="meta">{up[0]["part"]:02d} · {escape(loc(up[0], k)["short"])} · {fdate(RELEASE[up[0]["slug"]], k)}</span></li>'
    prev_ = pub[i - 1] if i > 0 else None
    next_ = pub[i + 1] if i < len(pub) - 1 else None
    plab = (lambda b: f"第{b['part']}篇") if zh else (lambda b: f"{u['part']} {b['part']}")
    pager = ""
    if prev_ or next_:
        left = (f'<a href="{art_url(prev_, k)}"><span class="meta">{escape(u["prev"])} · {plab(prev_)}</span><span>{escape(loc(prev_, k)["short"])}</span></a>') if prev_ else "<span></span>"
        right = (f'<a href="{art_url(next_, k)}"><span class="meta">{escape(u["nxt"])} · {plab(next_)}</span><span>{escape(loc(next_, k)["short"])}</span></a>') if next_ else "<span></span>"
        pager = f'<nav class="pager" aria-label="Series">{left}{right}</nav>'
    d = RELEASE[src["slug"]]
    _thumb, cover, mid = IMG[src["slug"]]
    art_body, heads = enrich(a["body"], mid, k)
    contents = "".join(f'<li><a href="#{h}">{escape(t)}</a></li>' for h, t in heads)
    read = f"{read_min(src)} {u['read']}" if not zh else f"{read_min(src)}{u['read']}"
    author = f"Qiao Partners {AUTHOR_T[k]}" if zh else f"<b>{AUTHOR_T[k]}</b> – Qiao Partners"
    body = f'''<div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{u["ins"]}">{escape(u["crumbs"])}</a> / {escape(topic)}</nav>
<header class="art-head"><div class="inner">
 <div class="eyebrow">{escape(sname)}{" · " + part_of(a["part"], k) if part_of(a["part"], k) else ""}</div>
 <h1>{escape(a["title"])}</h1>
 <p class="standfirst">{escape(a["standfirst"])}</p>
 <div class="byline"><span>{author}</span><span>{fdate(d, k)}</span><span>{escape(read)}</span></div>
</div>
<figure class="cover">{img(cover, "", lazy=False, k=k)}<figcaption>{escape(alt(cover, k))}</figcaption></figure></header>
<div class="art-grid">
 <article class="prose">
  {f'<section class="keypoints" aria-label="{escape(u["keypoints"])}"><h2>{escape(u["keypoints"])}</h2><ul>{kp}</ul></section>' if kp else ""}
  {art_body}
  {pager}
 </article>
 <aside class="rail"><div class="rail-sticky">
  <div class="rail-block"><h2>{escape(ONPAGE.get(k, ONPAGE["en"]))}</h2><ol class="contents">{contents}</ol></div>
  {f'<div class="rail-block"><h2>{escape(u["toc"])}</h2><ol>{rail}</ol></div>' if len(pub) > 1 else ""}
  <div class="rail-block"><h2>{escape(u["topics"])}</h2><p>{escape(a["keywords"])}</p></div>
 </div></aside>
</div>
</div>'''
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["seo"],
          "datePublished": d.isoformat(), "dateModified": d.isoformat(), "inLanguage": u["lang"],
          "author": {"@type": "Organization", "name": AUTHOR, "url": SITE}, "publisher": {"@type": "Organization", "name": "Qiao Partners", "url": SITE},
          "isPartOf": {"@type": "CreativeWorkSeries", "name": sname}, "image": f"{SITE}/img/{cover}", "keywords": a["keywords"], "mainEntityOfPage": f"{SITE}{art_url(src, k)}"}
    paths = {x: (art_url(src, x) if x == "en" or has_tr(src, x) else UI[x]["ins"]) for x in UI}
    doc = page(k, f"{a['title']} | Qiao Partners", a["seo"], art_url(src, k), "/insights/insights.css", body, ld, paths, og="article")
    if src.get("draft"):
        doc = doc.replace('content="index, follow, max-image-preview:large"', 'content="noindex, follow"', 1)
    return doc


def build(root: Path):
    out = root / "insights"
    if out.exists():
        shutil.rmtree(out)
    if not published():  # nothing public: no Insights section at all
        for k in [k for k in UI if k != "en"]:
            if (root / k / "insights").exists():
                shutil.rmtree(root / k / "insights")
        return [], []
    out.mkdir(parents=True)
    shutil.copy(HERE / "insights.css", out / "insights.css")
    (out / "index.html").write_text(hub("en", "/insights/insights.css"), encoding="utf-8")
    for k in [k for k in UI if k != "en"]:
        d = root / k / "insights"
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
        (d / "index.html").write_text(hub(k, "/insights/insights.css"), encoding="utf-8")
    pub = published()
    for i, a in enumerate(pub):
        d = out / ser(a)["path"] / a["slug"]
        d.mkdir(parents=True)
        (d / "index.html").write_text(article(i, "/insights/insights.css"), encoding="utf-8")
        for k in TR:
            if has_tr(a, k):
                d = root / k / "insights" / ser(a)["path"] / a["slug"]
                d.mkdir(parents=True, exist_ok=True)
                (d / "index.html").write_text(article(i, "/insights/insights.css", k), encoding="utf-8")
    pub = listed()
    urls = [UI[k]["ins"] for k in UI] + [art_url(a) for a in pub] + [art_url(a, k) for k in TR for a in pub if has_tr(a, k)]
    return urls, [(a["title"], art_url(a), a["seo"]) for a in pub]


if __name__ == "__main__":
    print(build(Path(__file__).resolve().parents[2]))


def has_insights():
    return bool(published())
