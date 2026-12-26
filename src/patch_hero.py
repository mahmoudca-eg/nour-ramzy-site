import io

p = "/workspace/nour-site/index.html"
s = io.open(p, encoding="utf-8").read()

start = s.index('  <section class="hero" id="top">')
end = s.index('  </section>', start) + len('  </section>')

new = '''  <section class="hero" id="top">
    <div class="wrap">
      <div class="hero-copy">
        <p class="eyebrow">المحلة الكبرى · محافظة الغربية</p>
        <h1>نور رمزي، نقاش ودهانات ديكورية في المحلة الكبرى</h1>
        <p class="lead">رسم أسقف، تأثيرات رخامية، وتشطيبات ديكورية في المحلة الكبرى والمناطق القريبة. شوف التفاصيل من الشغل المصوّر.</p>
        <div class="cta-row">
          <a class="btn btn-solid" href="#visit">اطلب معاينة</a>
          <a class="btn btn-line" href="#work">شوف نماذج الشغل</a>
        </div>
      </div>
      <figure class="hero-fig">
        <div class="hero-img">
          <img src="assets/img/nour-11-960.webp"
               srcset="assets/img/nour-11-640.webp 640w, assets/img/nour-11-960.webp 960w, assets/img/nour-11-1280.webp 1280w"
               sizes="(max-width: 1240px) 92vw, 1160px"
               width="1280" height="666" fetchpriority="high" decoding="async"
               alt="حيطة بتأثير رخامي بلون بيج فاتح وبانوهين بارزين فيهما زهور كالا بيضاء بإطارات دهبية.">
        </div>
        <figcaption>تأثير رخامي وبانوهين بارزين بإطارات دهبية.</figcaption>
      </figure>
    </div>
  </section>'''

s = s[:start] + new + s[end:]
io.open(p, "w", encoding="utf-8").write(s)
print("ok")
