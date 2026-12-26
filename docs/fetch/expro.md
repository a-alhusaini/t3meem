# هيئة كفاءة الإنفاق والمشروعات الحكومية (EXPRO) — expro

## الطريقة الأفضل
الموقع الرسمي <https://expro.gov.sa/> منصة **Nuxt** تعرض الصفحات كـ SSR HTML مع حمولة JSON مدمجة داخل `<script id="__NUXT_DATA__">`. الطريقة الرسمية المباشرة والأفضل هي استخدام صفحات **مركز المعرفة** (والأخبار للإعلانات) عبر `html-section`:

1. **قسم الاتفاقيات الإطارية للشراء الموحد** — <https://expro.gov.sa/knowledge/sections/a-1>
   - يضم **16 كتابًا/تصنيفًا** ووصف القسم ينص صراحة على «أدلة وتعاميم»، وكل كتاب يقود إلى صفحة مجلد `/knowledge/sections/books/<book>/volume-<id>` تحتوي على روابط تحميل `PDF/DOCX/XLSX` مباشرة من `/api/uploads/...` وعناوينها تعاميم صريحة.
2. **قسم الضوابط والسياسات والأدلة الارشادية** — <https://expro.gov.sa/knowledge/sections/alsyasat-walnmadhj>
   - 6 كتب للسياسات والضوابط واللوائح والأدلة الإرشادية والنماذج (مثل «ضوابط التعاقد والشراء والكميات في المشتريات الحكومية» و«الأدلة الارشادية للمشتريات الحكومية»).
3. **الأخبار/الإعلانات** — <https://expro.gov.sa/media-center/news>
   - صفحة HTTP 200 مع حمولة `articles-ar` تحوي العنوان والتاريخ والوسوم والوسائط والمتن.
4. **خريطة الموقع** — <https://expro.gov.sa/__sitemap__/ar-SA.xml> (عبر `sitemap_index.xml`)
   - 48 صفحة ثابتة فقط ولا تشمل صفحات الكتب/المجلدات؛ تصلح كفهرس احتياطي للصفحات العامة.

### مسار الاستكشاف
```
/knowledge/sections/a-1
  → /knowledge/sections/books/book-16
    → /knowledge/sections/books/book-16/volume-1
      → /api/uploads/temym_alatfaqyt_alataryt_lltamyn_alshy_d4d2a0fb41.pdf
```
صفحة القسم تعرض روابط الكتب، وصفحة الكتاب تعرض روابط المجلدات، وصفحة المجلد تعرض روابط المرفقات في أزرار «تحميل المرفق» (`href="/api/uploads/..."`). يمكن أيضًا قراءة الحمولة `__NUXT_DATA__` مباشرة.

## الأدلة والروابط المكتشفة (المسح الحي 2026-12-26)
- **TLS والترويسات**: التحقق الطبيعي يعمل (`tls_insecure=false`)، وطلب `curl` مع UA المتصفح يعيد HTTP 200 بدون WAF ولا ترويسات إلزامية.
- **قسم a-1**: 16 كتابًا: `book-16, 17, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 31, 49, 51`، ولكل منها صفحة مجلد (معظمها `volume-1`، و`book-51` مجلده `volume-17`).
- **أمثلة تعاميم ومرفقات مباشرة**:
  - «تعميم الاتفاقية الإطارية لتقديم خدمات التأمين الطبي - 2025» — <https://expro.gov.sa/knowledge/sections/books/book-16/volume-1> — PDF: <https://expro.gov.sa/api/uploads/temym_alatfaqyt_alataryt_lltamyn_alshy_d4d2a0fb41.pdf> (HTTP 206، `application/pdf`، نحو 1.1MB).
  - «تعميم الاتفاقية الإطارية - تأمين المركبات الحكومية» — <https://expro.gov.sa/knowledge/sections/books/book-17/volume-1> — PDF: <https://expro.gov.sa/api/uploads/temym_alatfaqyt_alataryt_ltamyn_almrkbat_alhkwmyt_c337b695fd.pdf>.
  - «تعميم الإتفاقية الإطارية لتقنية المعلومات» — <https://expro.gov.sa/knowledge/sections/books/book-24/volume-1> — PDF: <https://expro.gov.sa/api/uploads/EXP_LT_001954_temym_alitfaqyt_alitaryt_ltqnyt_almelwmat_33918a8198.pdf>.
  - «تعميم الاتفاقية الاطارية لتوريد المركبات بنظام الإيجار» (طويل وقصير المدى) — <https://expro.gov.sa/knowledge/sections/books/book-31/volume-1> — PDF: <https://expro.gov.sa/api/uploads/temym_alatfaqyt_alataryt_ltwryd_almrkbat_bnzam_alajar_twyl_almda_298bbe4f00.pdf>.
  - «تعميم الاتفاقية الإطارية لشواحن المركبات الكهربائية» — <https://expro.gov.sa/knowledge/sections/books/book-49/volume-1> — PDF: <https://expro.gov.sa/api/uploads/EXP_LT_001955_temym_alatfaqyt_alitaryt_lshwahn_almrkbat_alkhrbayyt_f9151b3bc5.pdf>.
  - «تعميم الاتفاقية الإطارية لرخص وبرامج البنية التحتية والبيانات» — <https://expro.gov.sa/knowledge/sections/books/book-51/volume-17> — PDF: <https://expro.gov.sa/api/uploads/EXP_LT_001950_1_58fa46d36a.pdf>.
  - بقية الكتب تشمل الطابعات والأحبار، الحوسبة السحابية، الدوائر الرقمية، الهواتف ورسائل المجموعات، مايكروسوفت، العمالة المساندة، المستلزمات المكتبية، القاعات والضيافة، مستهلكات النظافة، وصيانة الأجهزة الطبية.
- **قسم alsyasat-walnmadhj**: كتاب «دليل الفروقات لمواد نظام المنافسات والمشتريات الحكومية» — <https://expro.gov.sa/knowledge/sections/books/book-6/volume-3> — PDF منشور 2026-09-30: <https://expro.gov.sa/api/uploads/dlyl_alfrwqat_lmwad_nzam_almnafsat_walmshtryat_alhkwmyt_sbtmbr_2026m_7630c0b40b.pdf> (HTTP 206، `application/pdf`، نحو 10.1MB). وكتاب «ضوابط وأدلة التعاقد والشراء والكميات لخدمات فئة نظافة المدن» — <https://expro.gov.sa/knowledge/sections/books/book-48/volume-111> — يضم عدة مرفقات PDF/XLSX/DOCX.
- **الحقول في الحمولة**: الأقسام (`sections-ar[]`: id, title, slug, description, booksCount, updatedAt)، الكتب (`volumes-<book>-ar[]`: id, title, bookName, bookSlug, publishedAt, order)، المجلدات (`chapters-<n>-<book>-ar[]`: chapterName, volumeName, files[].{fileId, title, code, fileUrl}, bookSlug, sectionSlug)، الأخبار (`articles-ar[]`: id, title, body, date, tags, slug, image, updatedAt).
- **ملاحظة مسار الملفات**: `fileUrl` داخل الحمولة يبدأ بـ `/uploads/<name>` بينما الرابط الفعلي في HTML هو `/api/uploads/<name>` على `https://expro.gov.sa`.
- **الأخبار**: أحدث خبر ظاهر بتاريخ 2026-09-14 حول انضمام «طيران ناس» لخدمة الإركاب الحكومي.
- **الخلاصات والواجهات**: `rss.xml` و`/feed` و`/atom.xml` و`/circulars` و`/regulations` و`/news` و`/announcements` و`/api` كلها ترجع 404. نطاق الواجهة `knowledge-api-prd.expro.gov.sa` الظاهر في إعدادات Nuxt لا يحل عبر DNS العام، فلا يمكن استدعاء JSON API مباشرة. خريطة الموقع `sitemap_index.xml` تحيل إلى `__sitemap__/ar-SA.xml` و`__sitemap__/en-US.xml` بكل منهما 48 رابطًا ثابتًا فقط.

## القيود
- لا يوجد قسم منفرد باسم «التعاميم» ولا خلاصة RSS/Atom؛ التعاميم موزعة داخل صفحات المجلدات التابعة لكتب مركز المعرفة، أساسًا قسم `a-1` للاتفاقيات الإطارية وأقسام السياسات/المنهجيات للأدلة والضوابط.
- صفحات الكتب والمجلدات غير مدرجة في `sitemap.xml`؛ يجب الاستكشاف بالتتابع: القسم → الكتاب → المجلد → `/api/uploads/...`، مع الاعتماد على حمولة `__NUXT_DATA__` أو HTML.
- مستخرج الروابط العام وحده قد لا يلتقط روابط PDF لأنها داخل زر «تحميل المرفق» بنص فارغ، و`fileUrl` يحتاج تحويل `/uploads/` إلى `/api/uploads/`؛ لذا يلزم استخراج `href` من `/api/uploads/` أو قراءة `fileUrl`.
- الصفحات تعرض المحتوى الحالي دون ترقيم تاريخي واضح للتعاميم القديمة، والملفات كبيرة الحجم (10MB+) **لا تُنزل ولا تُعاد استضافتها** — يُكتفى برابطها الرسمي (انظر قسم الامتثال أدناه).
- لا يوجد WAF ولا حاجة إلى TLS fallback غير آمن أو ترويسات خاصة.

## الامتثال (إلزامي لكل تشغيل قادم)
- **الوكيل**: يستخدم فقط `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`. **يُمنع انتحال متصفح Chrome أو محاكاة ترويسات المتصفح** لهذا المضيف؛ الموقع لا يتطلب ذلك.
- **robots.txt**: يُفحص برمجيًا وفق RFC 9309 (مطابقة User-agent + longest-match) قبل كل طلب في `common.fetch_page`/`inspect_websites.py`/`verify_site_profile.py`، ويُحترم Crawl-delay/الحد المهذب. الوضع الحالي: `User-agent: * / Allow: /` بلا Crawl-delay — كل مسارات البروفايل مسموحة.
- **TLS**: التحقق من الشهادة ينجح دائمًا؛ **يُحظر `curl -k`/`insecure_fallback`** لـ expro.gov.sa ويُمنع السقوط الصامت إلى اتصال غير متحقق.
- **الوتيرة**: طلب واحد متسلسل لكل مضيف مع تأخير مهذب بين الصفحات (القسم → الكتاب → المجلد)؛ **لا تنزيل جماعي للمرفقات** ولا استدعاء متوازٍ.
- **لا إعادة استضافة**: ممنوع نشر ملفات PDF/DOCX/XLSX كاملة أو لقطات HTML من expro.gov.sa علنًا دون إذن كتابي من الهيئة. سجلات الأرشيف **link-only**: بيانات وصفية + رابط المصدر الرسمي `https://expro.gov.sa/...` مع إسناد «هيئة كفاءة الإنفاق والمشروعات الحكومية (EXPRO)»، دون إيحاء برعاية أو استخدام تجاري (الشروط تقصر النسخ على الاستخدام الشخصي ونسخة واحدة/مقتطفات وتمنع التجاري دون ترخيص).
- **لا واجهات داخلية**: `knowledge-api-prd.expro.gov.sa` غير قابل للحل ولا يُستدعى أبدًا؛ لا تجاوز WAF/CAPTCHA ولا مسارات تتطلب تسجيل دخول.
- **مراجعة دورية**: تُراجع الشروط والأحكام <https://expro.gov.sa/terms-conditions> وسياسة الخصوصية وسياسة البيانات المفتوحة دوريًا، ويُحدَّث البروفايل عند أي تغيير أو صدور سياسة وصول آلي.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id expro --live
```