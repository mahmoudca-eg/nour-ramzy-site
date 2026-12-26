# -*- coding: utf-8 -*-
"""يبني مدونة نور رمزي: صفحة فهرس + ١٠ مقالات، ويضيف قسم المدونة واللينك في الرئيسية.
التشغيل من جوه فولدر الموقع:  python3 src/build_blog.py
"""
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "blog"))

from posts_part1 import POSTS_1  # noqa: E402
from posts_part2 import POSTS_2  # noqa: E402

POSTS = POSTS_1 + POSTS_2
DATES = ["2026-12-26", "2026-12-24", "2026-12-21", "2026-12-18", "2026-12-15",
         "2026-12-12", "2026-12-09", "2026-12-06", "2026-12-03", "2026-11-30"]
for i, p in enumerate(POSTS):
    p["date"] = DATES[i]

PHONE = "01030129645"
WA = "https://wa.me/201030129645"
TEL = "tel:+201030129645"

# أحجام الصور الموجودة فعلًا في assets/img
SRCSET = {
    "nour-11": ("640 960 1280", "(max-width: 760px) 92vw, 700px"),
    "nour-13": ("640 960 1280", "(max-width: 760px) 92vw, 700px"),
    "nour-17": ("480 720 928", "(max-width: 760px) 92vw, 700px"),
    "nour-18": ("480 720", "(max-width: 760px) 92vw, 560px"),
    "nour-08": ("480 720", "(max-width: 760px) 92vw, 560px"),
    "nour-12": ("480 720", "(max-width: 760px) 92vw, 560px"),
    "nour-07": ("480 720", "(max-width: 760px) 92vw, 560px"),
    "nour-03": ("480 720", "(max-width: 760px) 92vw, 560px"),
    "nour-14": ("420 576", "(max-width: 760px) 92vw, 520px"),
}


def ar(n):
    return str(n).translate(str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩"))


def head(title, desc, prefix, extra_ld="", og_img=""):
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- مسودة خاصة: اتشال السطر ده قبل النشر -->
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f7f2ea">
<meta property="og:type" content="article">
<meta property="og:locale" content="ar_EG">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{og_img}">
<link rel="preload" href="{prefix}assets/fonts/alexandria-500-ar.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/fonts/ibm-plex-sans-arabic-400-ar.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/css/fonts.css">
<link rel="stylesheet" href="{prefix}assets/css/style.css">
{extra_ld}
</head>
<body>
<a class="skip" href="#main">تخطى للمحتوى</a>

<header class="site-head">
  <div class="wrap head-inner">
    <a class="brand" href="{prefix}index.html" aria-label="نور رمزي، الصفحة الرئيسية">
      <span class="brand-mark">نور رمزي</span>
      <span class="brand-sub">نقاش ودهانات ديكورية</span>
    </a>
    <nav class="nav" aria-label="أقسام الموقع">
      <a href="{prefix}index.html#decor">الديكورات</a>
      <a href="{prefix}index.html#work">نماذج الشغل</a>
      <a href="{prefix}index.html#doors">الأبواب والتشطيب</a>
      <a href="{prefix}index.html#area">المحلة الكبرى</a>
      <a href="{prefix}blog/" aria-current="page">المدونة</a>
    </nav>
    <a class="btn btn-line btn-sm" href="{prefix}index.html#visit">اطلب معاينة</a>
  </div>
</header>
"""


FOOT = f"""
<footer class="site-foot">
  <div class="wrap foot-inner">
    <div>
      <span class="foot-mark">نور رمزي</span>
      <p>نقاش ودهانات ديكورية · المحلة الكبرى، محافظة الغربية</p>
      <p class="foot-links"><a href="../index.html">الرئيسية</a> · <a href="../blog/">المدونة</a></p>
    </div>
    <p class="copy">© ٢٠٢٦ نور رمزي</p>
  </div>
</footer>

</body>
</html>
"""


def img_tag(p, prefix, cls=""):
    base = p["img"]["src"]
    sizes, sizestr = SRCSET[base]
    parts = " ".join(f"{prefix}assets/img/{base}-{w}.webp {w}w" for w in sizes.split())
    return (f'<img src="{prefix}assets/img/{base}-{sizes.split()[-1]}.webp"\n'
            f'                 srcset="{parts}"\n'
            f'                 sizes="{sizestr}"\n'
            f'                 width="{p["img"]["w"]}" height="{p["img"]["h"]}" loading="lazy" decoding="async"\n'
            f'                 alt="{p["img"]["alt"]}">')


def cta_block(prefix):
    return f"""
      <div class="art-cta">
        <h2 class="art-cta-h">عايز تعرف شغلك محتاج إيه؟</h2>
        <p>ابعت رسالة قصيرة فيها المنطقة ونوع الشغل وحالة الحيطة، ونتفق على ميعاد معاينة في المحلة الكبرى أو المناطق القريبة.</p>
        <div class="contact">
          <a class="btn btn-solid" href="{WA}">واتساب</a>
          <a class="btn btn-line" href="{TEL}">اتصال</a>
          <p class="contact-num"><a href="{TEL}">{PHONE}</a></p>
        </div>
      </div>"""


def related_block(post, prefix):
    others = [q for q in POSTS if q["slug"] != post["slug"]]
    picks = others[:2]
    items = "\n".join(
        f'        <li><a href="{prefix}blog/{q["slug"]}.html">{q["h1"]}</a></li>' for q in picks)
    return f"""
      <aside class="art-more" aria-label="مقالات تانية">
        <h2>اقرا كمان</h2>
        <ul>
{items}
        </ul>
        <p class="art-more-links">
          <a href="{prefix}index.html#work">شوف نماذج الشغل</a>
          <a href="{prefix}blog/">كل المقالات</a>
        </p>
      </aside>"""


def article(post, prefix="../"):
    ld = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": post["h1"],
        "description": post["desc"],
        "inLanguage": "ar",
        "datePublished": post["date"],
        "dateModified": post["date"],
        "articleSection": "دهانات ونقاشة",
        "keywords": post["keyword"],
        "author": {"@type": "Person", "name": "نور رمزي"},
        "publisher": {"@type": "Person", "name": "نور رمزي"},
        "image": f"{prefix}assets/img/{post['img']['src']}-{SRCSET[post['img']['src']][0].split()[-1]}.webp",
        "mainEntityOfPage": {"@type": "WebPage", "@id": f"{prefix}blog/{post['slug']}.html"},
        "about": {"@type": "City", "name": "المحلة الكبرى"},
    }
    ld_tag = ('<script type="application/ld+json">\n'
              + json.dumps(ld, ensure_ascii=False, indent=2) + "\n</script>")
    return (
        head(post["title"], post["desc"], prefix, ld_tag,
             f"{prefix}assets/img/{post['img']['src']}-{SRCSET[post['img']['src']][0].split()[-1]}.webp")
        + f"""
<main id="main">

  <article class="art">
    <div class="wrap art-wrap">
      <nav class="crumbs" aria-label="مسار الصفحة">
        <a href="{prefix}index.html">الرئيسية</a>
        <span aria-hidden="true">/</span>
        <a href="{prefix}blog/">المدونة</a>
      </nav>

      <header class="art-head">
        <p class="eyebrow">المدونة · المحلة الكبرى</p>
        <h1>{post["h1"]}</h1>
        <p class="art-lead">{post["lead"]}</p>
        <p class="art-meta"><span>نور رمزي</span> · <span>نقاش ودهانات ديكورية</span></p>
      </header>

      <figure class="art-fig">
        {img_tag(post, prefix)}
        <figcaption>{post["img"]["cap"]}</figcaption>
      </figure>

      <div class="prose">
{post["body"]}
      </div>
{cta_block(prefix)}
{related_block(post, prefix)}
    </div>
  </article>

</main>
"""
        + FOOT
    )


def blog_index():
    cards = []
    for i, p in enumerate(POSTS):
        cards.append(f"""        <li class="post-card">
          <a class="post-link" href="{p['slug']}.html">
            <figure class="post-fig">
              {img_tag(p, "../")}
            </figure>
            <div class="post-body">
              <span class="post-n" aria-hidden="true">{ar(i + 1)}</span>
              <h2>{p["h1"]}</h2>
              <p>{p["desc"]}</p>
              <span class="post-more">اقرا المقال</span>
            </div>
          </a>
        </li>""")
    cards_html = "\n".join(cards)

    ld = {
        "@context": "https://schema.org",
        "@type": "Blog",
        "name": "مدونة نور رمزي",
        "inLanguage": "ar",
        "description": "مقالات عن الدهانات والنقاشة: أنواع الدهانات، التجهيز، الديكورات، والأبواب.",
        "blogPost": [
            {"@type": "BlogPosting", "headline": p["h1"], "datePublished": p["date"],
             "mainEntityOfPage": {"@type": "WebPage", "@id": f"blog/{p['slug']}.html"}}
            for p in POSTS
        ],
    }
    ld_tag = ('<script type="application/ld+json">\n'
              + json.dumps(ld, ensure_ascii=False, indent=2) + "\n</script>")

    return (
        head("المدونة: مقالات عن الدهانات والنقاشة | نور رمزي",
             "مقالات عن الدهانات والنقاشة في المحلة الكبرى: أنواع الدهانات، تجهيز الحيطة، الديكورات، الأبواب، وإزاي تختار نقاش.",
             "../", ld_tag, "../assets/img/nour-11-1280.webp")
        + f"""
<main id="main">

  <section class="blog-head">
    <div class="wrap">
      <p class="eyebrow">المدونة</p>
      <h1>مقالات عن الدهانات والنقاشة</h1>
      <p class="lead">إزاي تحكم على شغل النقاش، إيه اللي بيتحسب في المقايسة، وإزاي تختار الدهان والتأثير المناسب لمكانك. مكتوبة من الشغل نفسه، مش من كتالوج.</p>
    </div>
  </section>

  <section class="blog-list-sec">
    <div class="wrap">
      <ul class="post-list">
{cards_html}
      </ul>
    </div>
  </section>

  <section class="blog-cta-sec">
    <div class="wrap">
      <div class="art-cta">
        <h2 class="art-cta-h">عايز تعرف شغلك محتاج إيه؟</h2>
        <p>ابعت رسالة قصيرة فيها المنطقة ونوع الشغل وحالة الحيطة، ونتفق على ميعاد معاينة في المحلة الكبرى أو المناطق القريبة.</p>
        <div class="contact">
          <a class="btn btn-solid" href="{WA}">واتساب</a>
          <a class="btn btn-line" href="{TEL}">اتصال</a>
          <p class="contact-num"><a href="{TEL}">{PHONE}</a></p>
        </div>
      </div>
    </div>
  </section>

</main>
"""
        + FOOT
    )


BLOG_SECTION = """
  <section class="sec sec-tint" id="blog">
    <div class="wrap">
      <div class="sec-head">
        <span class="num" aria-hidden="true">٠٤</span>
        <div>
          <h2>من المدونة</h2>
          <p class="sec-lead">مقالات بتشرح الشغل نفسه: إزاي تختار الدهان، إيه اللي بيتحسب في المقايسة، وإزاي تحكم على التنفيذ.</p>
        </div>
      </div>

      <ul class="blog-teaser">
        <li class="teaser-card">
          <a href="blog/seer-metr-al-naqqasha.html">
            <img src="assets/img/nour-08-480.webp"
                 srcset="assets/img/nour-08-480.webp 480w, assets/img/nour-08-720.webp 720w"
                 sizes="(max-width: 720px) 100vw, 33vw"
                 width="480" height="572" loading="lazy" decoding="async"
                 alt="بانوهات حوائط مستطيلة بلون فاتح مع سقف أثناء التنفيذ.">
            <span class="teaser-t">سعر متر النقاشة بيتحدد إزاي؟</span>
            <span class="teaser-d">البنود اللي بتتحسب في المقايسة، والأسئلة اللي تسألها قبل ما توافق على رقم.</span>
          </a>
        </li>
        <li class="teaser-card">
          <a href="blog/wesh-nazafa-wala-tasis.html">
            <img src="assets/img/nour-14-420.webp"
                 srcset="assets/img/nour-14-420.webp 420w, assets/img/nour-14-576.webp 576w"
                 sizes="(max-width: 720px) 100vw, 33vw"
                 width="420" height="757" loading="lazy" decoding="async"
                 alt="باب أبيض بزخرفة بارزة على حيطة فاتحة وأرضية مربعات.">
            <span class="teaser-t">وش نظافة ولا تأسيس؟</span>
            <span class="teaser-d">علامات على الحيطة بتقولك إن الدهان الجديد مش هيعيش من غير تجهيز.</span>
          </a>
        </li>
        <li class="teaser-card">
          <a href="blog/dahanaat-decorative.html">
            <img src="assets/img/nour-17-480.webp"
                 srcset="assets/img/nour-17-480.webp 480w, assets/img/nour-17-720.webp 720w"
                 sizes="(max-width: 720px) 100vw, 33vw"
                 width="480" height="602" loading="lazy" decoding="async"
                 alt="برواز بارز فيه زهرة بنفسجية منقوشة وخط عربي أسود وزخرفة دهبية على حيطة فاتحة.">
            <span class="teaser-t">أنواع الدهانات الديكورية</span>
            <span class="teaser-d">رخامي، ميتاليك، براويز بارزة، وخط مرسوم. كل نوع بينفع فين.</span>
          </a>
        </li>
      </ul>

      <p class="blog-all"><a class="btn btn-line" href="blog/">كل المقالات</a></p>
    </div>
  </section>
"""


def patch_index():
    path = os.path.join(ROOT, "index.html")
    src = open(path, encoding="utf-8").read()
    if 'id="blog"' in src:
        print("index.html: قسم المدونة موجود بالفعل")
        return

    # لينك المدونة في القائمة
    src = src.replace(
        '      <a href="#area">المحلة الكبرى</a>\n',
        '      <a href="#area">المحلة الكبرى</a>\n      <a href="blog/">المدونة</a>\n')

    # ترقيم الأقسام بعد المدونة
    src = src.replace('<span class="num" aria-hidden="true">٠٤</span>\n        <div>\n          <h2>المحلة الكبرى',
                      '<span class="num" aria-hidden="true">٠٥</span>\n        <div>\n          <h2>المحلة الكبرى')
    src = src.replace('<span class="num" aria-hidden="true">٠٥</span>\n        <div>\n          <h2>إزاي تطلب معاينة',
                      '<span class="num" aria-hidden="true">٠٦</span>\n        <div>\n          <h2>إزاي تطلب معاينة')

    # القسم قبل "المحلة الكبرى"
    marker = '  <section class="sec sec-tint" id="area">'
    assert marker in src, "مالقيتش قسم المحلة الكبرى"
    src = src.replace(marker, BLOG_SECTION.lstrip("\n") + "\n" + marker, 1)

    open(path, "w", encoding="utf-8").write(src)
    print("index.html: اتضاف قسم المدونة ولينك المدونة")


def main():
    outdir = os.path.join(ROOT, "blog")
    os.makedirs(outdir, exist_ok=True)
    for p in POSTS:
        with open(os.path.join(outdir, p["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(article(p))
    with open(os.path.join(outdir, "index.html"), "w", encoding="utf-8") as f:
        f.write(blog_index())
    patch_index()
    print(f"تم: {len(POSTS)} مقال + صفحة فهرس")


if __name__ == "__main__":
    main()
