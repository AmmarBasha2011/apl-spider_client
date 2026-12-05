"""مولّد تلقائياً — مكتبة spider_client لـ APL.

مكتبة spider للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spider، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPIDER_CLIENT_FUNCS = {
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير": "spider.async_spider.AsyncSpider",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_بروسير": "spider.async_spider.AsyncSpider.browser",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_بيانات_بوست": "spider.async_spider.AsyncSpider.data_post",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_بيانات_جلب": "spider.async_spider.AsyncSpider.data_get",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_ترانسفورم": "spider.async_spider.AsyncSpider.transform",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_جلب_كريديتس": "spider.async_spider.AsyncSpider.get_credits",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_سكراب_ورل": "spider.async_spider.AsyncSpider.scrape_url",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_سكرينشوت": "spider.async_spider.AsyncSpider.screenshot",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_سيرتش": "spider.async_spider.AsyncSpider.search",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_كراول_ورل": "spider.async_spider.AsyncSpider.crawl_url",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_لينكس": "spider.async_spider.AsyncSpider.links",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_ونليميتيد_سكراب": "spider.async_spider.AsyncSpider.unlimited_scrape",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_ونليميتيد_كراول": "spider.async_spider.AsyncSpider.unlimited_crawl",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_ونليميتيد_لينكس": "spider.async_spider.AsyncSpider.unlimited_links",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_ي_بروسير": "spider.async_spider.AsyncSpider.ai_browser",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_ي_سكراب": "spider.async_spider.AsyncSpider.ai_scrape",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_ي_سيرتش": "spider.async_spider.AsyncSpider.ai_search",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_ي_كراول": "spider.async_spider.AsyncSpider.ai_crawl",
    "سبيدير_اسينك_سبيدير_اسينك_سبيدير_ي_لينكس": "spider.async_spider.AsyncSpider.ai_links",
    "سبيدير_سبيدير_AI_ستوديو_سوبسكريبتيون_ريكويريد": "spider.spider.AIStudioSubscriptionRequired",
    "سبيدير_سبيدير_AI_ستوديو_معدل_حد_يكسيديد": "spider.spider.AIStudioRateLimitExceeded",
    "سبيدير_سبيدير_أنواع_CSS_سيليكتور": "spider.spider_types.CSSSelector",
    "سبيدير_سبيدير_أنواع_انتظار": "spider.spider_types.Wait",
    "سبيدير_سبيدير_أنواع_انتظار_فور": "spider.spider_types.WaitFor",
    "سبيدير_سبيدير_أنواع_انتظار_فور_اند_كليك": "spider.spider_types.WaitForAndClick",
    "سبيدير_سبيدير_أنواع_انتظار_فور_دوم": "spider.spider_types.WaitForDom",
    "سبيدير_سبيدير_أنواع_انتظار_فور_قاموس": "spider.spider_types.WaitForDict",
    "سبيدير_سبيدير_أنواع_انتظار_فور_نافيجاتيون": "spider.spider_types.WaitForNavigation",
    "سبيدير_سبيدير_أنواع_انتظار_فور_ويث_مهلة": "spider.spider_types.WaitForWithTimeout",
    "سبيدير_سبيدير_أنواع_بروكسي": "spider.spider_types.Proxy",
    "سبيدير_سبيدير_أنواع_تأخير_قاموس": "spider.spider_types.DelayDict",
    "سبيدير_سبيدير_أنواع_تشونكينج_الج_قاموس": "spider.spider_types.ChunkingAlgDict",
    "سبيدير_سبيدير_أنواع_ريساورك": "spider.spider_types.Resource",
    "سبيدير_سبيدير_أنواع_ريكويست_بارامس_ترانسفورم": "spider.spider_types.RequestParamsTransform",
    "سبيدير_سبيدير_أنواع_ريكويست_بارامس_قاموس": "spider.spider_types.RequestParamsDict",
    "سبيدير_سبيدير_أنواع_سكرول_X": "spider.spider_types.ScrollX",
    "سبيدير_سبيدير_أنواع_سكرول_Y": "spider.spider_types.ScrollY",
    "سبيدير_سبيدير_أنواع_سكرينشوت": "spider.spider_types.Screenshot",
    "سبيدير_سبيدير_أنواع_سيرتش_ريكويست_بارامس": "spider.spider_types.SearchRequestParams",
    "سبيدير_سبيدير_أنواع_سيليكتور_قاموس": "spider.spider_types.SelectorDict",
    "سبيدير_سبيدير_أنواع_فاليدات_سلسلة": "spider.spider_types.ValidateChain",
    "سبيدير_سبيدير_أنواع_فيل": "spider.spider_types.Fill",
    "سبيدير_سبيدير_أنواع_كليك": "spider.spider_types.Click",
    "سبيدير_سبيدير_أنواع_كليك_بوينت": "spider.spider_types.ClickPoint",
    "سبيدير_سبيدير_أنواع_كليك_دراج": "spider.spider_types.ClickDrag",
    "سبيدير_سبيدير_أنواع_كليك_دراج_بوينت": "spider.spider_types.ClickDragPoint",
    "سبيدير_سبيدير_أنواع_كليك_كل": "spider.spider_types.ClickAll",
    "سبيدير_سبيدير_أنواع_كليك_كل_كليكابل": "spider.spider_types.ClickAllClickable",
    "سبيدير_سبيدير_أنواع_كليك_هولد": "spider.spider_types.ClickHold",
    "سبيدير_سبيدير_أنواع_كليك_هولد_بوينت": "spider.spider_types.ClickHoldPoint",
    "سبيدير_سبيدير_أنواع_كويري_ريكويست": "spider.spider_types.QueryRequest",
    "سبيدير_سبيدير_أنواع_لينك_ريوريت_ريبلاك": "spider.spider_types.LinkRewriteReplace",
    "سبيدير_سبيدير_أنواع_لينك_ريوريت_ريجيكس": "spider.spider_types.LinkRewriteRegex",
    "سبيدير_سبيدير_أنواع_مهلة_قاموس": "spider.spider_types.TimeoutDict",
    "سبيدير_سبيدير_أنواع_نوع": "spider.spider_types.Type",
    "سبيدير_سبيدير_أنواع_ويبهوك_سيتينجس": "spider.spider_types.WebhookSettings",
    "سبيدير_سبيدير_أنواع_يدل_نيتورك_قاموس": "spider.spider_types.IdleNetworkDict",
    "سبيدير_سبيدير_أنواع_يفالوات": "spider.spider_types.Evaluate",
    "سبيدير_سبيدير_أنواع_يفينت_تراكير": "spider.spider_types.EventTracker",
    "سبيدير_سبيدير_أنواع_ينفينيت_سكرول": "spider.spider_types.InfiniteScroll",
    "سبيدير_سبيدير_سبيدير": "spider.spider.Spider",
    "سبيدير_سبيدير_سبيدير_ابي_احذف": "spider.spider.Spider.api_delete",
    "سبيدير_سبيدير_سبيدير_ابي_بوست": "spider.spider.Spider.api_post",
    "سبيدير_سبيدير_سبيدير_ابي_جلب": "spider.spider.Spider.api_get",
    "سبيدير_سبيدير_سبيدير_بروسير": "spider.spider.Spider.browser",
    "سبيدير_سبيدير_سبيدير_بيانات_بوست": "spider.spider.Spider.data_post",
    "سبيدير_سبيدير_سبيدير_بيانات_جلب": "spider.spider.Spider.data_get",
    "سبيدير_سبيدير_سبيدير_تدفق_ريدير": "spider.spider.Spider.stream_reader",
    "سبيدير_سبيدير_سبيدير_ترانسفورم": "spider.spider.Spider.transform",
    "سبيدير_سبيدير_سبيدير_جلب_كريديتس": "spider.spider.Spider.get_credits",
    "سبيدير_سبيدير_سبيدير_سكراب_ورل": "spider.spider.Spider.scrape_url",
    "سبيدير_سبيدير_سبيدير_سكرينشوت": "spider.spider.Spider.screenshot",
    "سبيدير_سبيدير_سبيدير_سيرتش": "spider.spider.Spider.search",
    "سبيدير_سبيدير_سبيدير_ضبط_ي_ستوديو_تير": "spider.spider.Spider.set_ai_studio_tier",
    "سبيدير_سبيدير_سبيدير_كراول_ورل": "spider.spider.Spider.crawl_url",
    "سبيدير_سبيدير_سبيدير_لينكس": "spider.spider.Spider.links",
    "سبيدير_سبيدير_سبيدير_ونبلوك_ورل": "spider.spider.Spider.unblock_url",
    "سبيدير_سبيدير_سبيدير_ونليميتيد_سكراب": "spider.spider.Spider.unlimited_scrape",
    "سبيدير_سبيدير_سبيدير_ونليميتيد_كراول": "spider.spider.Spider.unlimited_crawl",
    "سبيدير_سبيدير_سبيدير_ونليميتيد_لينكس": "spider.spider.Spider.unlimited_links",
    "سبيدير_سبيدير_سبيدير_ي_بروسير": "spider.spider.Spider.ai_browser",
    "سبيدير_سبيدير_سبيدير_ي_سكراب": "spider.spider.Spider.ai_scrape",
    "سبيدير_سبيدير_سبيدير_ي_سيرتش": "spider.spider.Spider.ai_search",
    "سبيدير_سبيدير_سبيدير_ي_كراول": "spider.spider.Spider.ai_crawl",
    "سبيدير_سبيدير_سبيدير_ي_لينكس": "spider.spider.Spider.ai_links",
    "سبيدير_سبيدير_معدل_حد_حالة": "spider.spider.RateLimitState",
    "سبيدير_سبيدير_معدل_حد_حالة_حدّث_فروم_هيديرس": "spider.spider.RateLimitState.update_from_headers",
    "سبيدير_سبيدير_معدل_ليميتير": "spider.spider.RateLimiter",
    "سبيدير_سبيدير_معدل_ليميتير_اكوير": "spider.spider.RateLimiter.acquire",
    "سبيدير_سبيدير_معدل_ليميتير_ضبط_حد": "spider.spider.RateLimiter.set_limit",
}

SPIDER_CLIENT_CONSTS = {
    "سبيدير_AI_ستوديو_BASE_URL": "spider.AI_STUDIO_BASE_URL",
    "سبيدير_AI_ستوديو_DOCS_URL": "spider.AI_STUDIO_DOCS_URL",
    "سبيدير_AI_ستوديو_بريسينج_URL": "spider.AI_STUDIO_PRICING_URL",
    "سبيدير_اسينك_سبيدير_TYPE_تشيكينج": "spider.async_spider.TYPE_CHECKING",
    "سبيدير_سبيدير_AI_ستوديو_BASE_URL": "spider.spider.AI_STUDIO_BASE_URL",
    "سبيدير_سبيدير_AI_ستوديو_DOCS_URL": "spider.spider.AI_STUDIO_DOCS_URL",
    "سبيدير_سبيدير_AI_ستوديو_بريسينج_URL": "spider.spider.AI_STUDIO_PRICING_URL",
    "سبيدير_سبيدير_TYPE_تشيكينج": "spider.spider.TYPE_CHECKING",
}

IMPORT_MODULES = ['spider', 'spider.async_spider', 'spider.spider', 'spider.spider_types']
IMPORT_CHECK = r"(?<![\w.])(?:spider)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPIDER_CLIENT_HELP = [
    "# spider_client - مكتبة spider للغة APL",
]

_SPIDER_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spider_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPIDER_CLIENT_CONSTS:
        return SPIDER_CLIENT_CONSTS[word]
    if word in SPIDER_CLIENT_FUNCS:
        return SPIDER_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPIDER_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPIDER_CLIENT_TOKEN.sub(_spider_client_replace, text)
