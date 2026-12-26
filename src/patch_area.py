import io, re

p = "/workspace/nour-site/index.html"
s = io.open(p, encoding="utf-8").read()

start = s.index('  <section class="sec sec-tint" id="area">')
end = s.index('  </section>', start) + len('  </section>')

new = '''  <section class="sec sec-tint" id="area">
    <div class="wrap">
      <div class="sec-head">
        <span class="num" aria-hidden="true">٠٤</span>
        <div>
          <h2>المحلة الكبرى ومناطق المعاينة القريبة</h2>
          <p class="sec-lead">الشغل في المحلة الكبرى، محافظة الغربية. المعاينة بتتم في المحلة والمدن والقرى القريبة حسب الاتفاق على المكان.</p>
        </div>
      </div>
      <dl class="facts">
        <div><dt>المدينة</dt><dd>المحلة الكبرى، محافظة الغربية</dd></div>
        <div><dt>التغطية</dt><dd>المحلة الكبرى والمدن والقرى القريبة</dd></div>
        <div><dt>المعاينة</dt><dd>بموعد بعد الرسالة الأولى، مش عنوان مفتوح للزوار</dd></div>
      </dl>
    </div>
  </section>'''

s = s[:start] + new + s[end:]
io.open(p, "w", encoding="utf-8").write(s)
print("ok")
