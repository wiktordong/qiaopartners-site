"""Series 'Europe's industrial policy'. Article 1 is a DRAFT placeholder: Wiktor writes the body.
While "draft" is True the page is built (the home page links to it) but marked noindex and left out of the
Insights list, the home-page cards, the sitemap and llms.txt. Set draft=False once the text is final."""

SLUG = "localization-entry-ticket-europe"
IAA = "https://commission.europa.eu/news-and-media/news/commission-proposes-new-measures-boost-eu-industry-and-jobs-2026-03-04_en"


def _body(note, sections):
    out = f'<div class="draft-note">{note}</div>'
    for h, p in sections:
        out += f'\n<h2>{h}</h2>\n<p class="draft">{p}</p>'
    return out


A_EN = dict(
    slug=SLUG, series="industrial-policy", part=1, draft=True,
    title="Why localization is becoming the entry ticket to Europe",
    short="Localization as the entry ticket",
    standfirst="EU industrial policy increasingly rewards companies that produce and employ in Europe. What this means for Chinese manufacturers, and how to prepare.",
    keypoints=[],
    seo="Why EU industrial policy is making local production and employment a condition for winning business in Europe, and what Chinese manufacturers can do.",
    keywords="Industrial Accelerator Act, Made in EU, local content, EU public procurement, foreign investment screening, localization in Europe",
    body=_body(
        "<b>Draft.</b> This article is being written. The outline below shows what it will cover; the text, dates and sources will be added before publication.",
        [("Europe is changing what it asks of foreign manufacturers",
          f'[Draft. Planned content: the shift towards production and jobs in Europe for strategic sectors; the Industrial Accelerator Act proposed by the '
          f'European Commission (<a href="{IAA}" rel="noopener" target="_blank">official announcement</a>).]'),
         ("What the rules say",
          "[Draft. Planned content: ‘Made in EU’ and low-carbon requirements in public procurement and support schemes; Net-Zero Industry Act criteria; "
          "conditions on major foreign investments in strategic sectors. Each fact dated and linked to its official source.]"),
         ("What it means for Chinese manufacturers",
          "[Draft. Planned content: why selling first and localizing on proven demand lowers the risk; which sectors are most affected; options from local "
          "assembly to joint ventures.]"),
         ("How to prepare",
          "[Draft. Planned content: practical steps for companies not yet selling in Europe, already selling, and planning a European site.]")]),
)

TR = {
    "pl": dict(
        title="Dlaczego lokalna obecność staje się biletem wstępu do Europy",
        short="Lokalna obecność jako bilet wstępu",
        standfirst="Polityka przemysłowa UE coraz bardziej premiuje firmy, które produkują i zatrudniają w Europie. Co to oznacza dla chińskich producentów i jak się przygotować.",
        keypoints=[],
        seo="Dlaczego polityka przemysłowa UE czyni lokalną produkcję i zatrudnienie warunkiem zdobywania kontraktów w Europie i co mogą zrobić chińscy producenci.",
        keywords="Industrial Accelerator Act, Made in EU, local content, zamówienia publiczne UE, kontrola inwestycji zagranicznych, lokalizacja w Europie",
        body=_body(
            "<b>Wersja robocza.</b> Artykuł jest w przygotowaniu. Poniższy plan pokazuje jego zakres; tekst, daty i źródła zostaną uzupełnione przed publikacją.",
            [("Europa zmienia oczekiwania wobec zagranicznych producentów",
              f'[Wersja robocza. Planowana treść: zwrot w stronę produkcji i miejsc pracy w Europie w sektorach strategicznych; akt o przyspieszeniu przemysłowym '
              f'zaproponowany przez Komisję Europejską (<a href="{IAA}" rel="noopener" target="_blank">oficjalny komunikat</a>).]'),
             ("Co mówią przepisy",
              "[Wersja robocza. Planowana treść: wymogi „Made in EU” i niskoemisyjności w zamówieniach publicznych i programach wsparcia; kryteria aktu o "
              "przemyśle neutralnym emisyjnie; warunki dla dużych inwestycji zagranicznych w sektorach strategicznych. Każdy fakt z datą i linkiem do oficjalnego źródła.]"),
             ("Co to oznacza dla chińskich producentów",
              "[Wersja robocza. Planowana treść: dlaczego sprzedaż na początek i lokalizacja oparta na potwierdzonym popycie zmniejszają ryzyko; których sektorów "
              "dotyczy to najbardziej; opcje od lokalnego montażu po joint venture.]"),
             ("Jak się przygotować",
              "[Wersja robocza. Planowana treść: praktyczne kroki dla firm, które jeszcze nie sprzedają w Europie, już sprzedają lub planują zakład w Europie.]")]),
    ),
    "zh": dict(
        title="为什么本地化正在成为进入欧洲的门票",
        short="本地化：进入欧洲的门票",
        standfirst="欧盟产业政策日益倾向于在欧洲生产和雇佣员工的企业。这对中国制造企业意味着什么，又该如何准备。",
        keypoints=[],
        seo="欧盟产业政策为何使本地生产和就业成为在欧洲赢得业务的条件，以及中国制造企业可以如何应对。",
        keywords="工业加速法案, 欧盟制造, 本地化含量, 欧盟公共采购, 外国投资审查, 欧洲本地化",
        body=_body(
            "<b>草稿。</b>本文正在撰写中。以下提纲说明文章将涵盖的内容；正文、日期和来源将在发布前补充。",
            [("欧洲对外国制造商的要求正在改变",
              f'[草稿。计划内容：欧洲在战略行业推动生产和就业回归本土；欧盟委员会提出的《工业加速法案》'
              f'（<a href="{IAA}" rel="noopener" target="_blank">官方公告</a>）。]'),
             ("相关规则的内容",
              "[草稿。计划内容：公共采购和扶持计划中的“欧盟制造”及低碳要求；《净零工业法案》标准；战略行业大型外国投资的附加条件。每项事实均注明日期并链接官方来源。]"),
             ("对中国制造企业的意义",
              "[草稿。计划内容：为什么先销售、再基于已验证需求推进本地化可以降低风险；受影响最大的行业；从本地组装到合资的各种方案。]"),
             ("如何做好准备",
              "[草稿。计划内容：针对尚未在欧洲销售、已在欧洲销售以及正在规划欧洲工厂的企业的具体步骤。]")]),
    ),
    "ru": dict(
        title="Почему локализация становится входным билетом в Европу",
        short="Локализация как входной билет",
        standfirst="Промышленная политика ЕС всё больше поощряет компании, которые производят и нанимают сотрудников в Европе. Что это значит для китайских производителей и как подготовиться.",
        keypoints=[],
        seo="Почему промышленная политика ЕС делает местное производство и занятость условием для бизнеса в Европе и что могут сделать китайские производители.",
        keywords="Industrial Accelerator Act, Сделано в ЕС, локальное содержание, госзакупки ЕС, проверка иностранных инвестиций, локализация в Европе",
        body=_body(
            "<b>Черновик.</b> Статья готовится. План ниже показывает, о чём она будет; текст, даты и источники будут добавлены перед публикацией.",
            [("Европа меняет требования к иностранным производителям",
              f'[Черновик. Планируемое содержание: поворот к производству и рабочим местам в Европе в стратегических отраслях; Акт об ускорении промышленности, '
              f'предложенный Европейской комиссией (<a href="{IAA}" rel="noopener" target="_blank">официальное сообщение</a>).]'),
             ("Что говорят правила",
              "[Черновик. Планируемое содержание: требования «Сделано в ЕС» и низкоуглеродные требования в госзакупках и программах поддержки; критерии Акта о "
              "нетто-нулевой промышленности; условия для крупных иностранных инвестиций в стратегических отраслях. Каждый факт с датой и ссылкой на официальный источник.]"),
             ("Что это значит для китайских производителей",
              "[Черновик. Планируемое содержание: почему продажи на старте и локализация на подтверждённом спросе снижают риск; какие отрасли затронуты больше всего; "
              "варианты от местной сборки до совместных предприятий.]"),
             ("Как подготовиться",
              "[Черновик. Планируемое содержание: практические шаги для компаний, которые ещё не продают в Европе, уже продают или планируют площадку в Европе.]")]),
    ),
}
