# الهيئة العامة للمعارض والمؤتمرات — `scega` (https://www.scega.gov.sa/)

## Approach (الطريقة الأفضل)

الموقع الرسمي `https://www.scega.gov.sa/` تطبيق **Angular SPA** حديث (قوقعة HTML ~30.7KB فقط)، وواجهته الخلفية الرسمية على المسار `/api` على المضيف نفسه. لا يوجد قسم مخصص للتعاميم/البرقيات ولا خلاصة RSS/Atom ولا `sitemap.xml` ولا `robots.txt`؛ كل هذه المسارات تعيد قوقعة SPA عبر fallback، و`/api/rss` يعيد 404.

أفضل طريقة رسمية مباشرة (استراتيجية `json-api`):

1. **أخبار/إعلانات الهيئة** — `GET https://www.scega.gov.sa/api/News`
   - يعيد HTTP 200 `application/json` (~11.7KB): `{status:200, message:"Success", data:[...]}`.
   - حقول العنصر: `id`, `nameAr`, `description`, `descriptionAr`, `newsDate`, `isActive`, `ishomeShow`, `icon`, `creationDate`, `lastUpdateDate`.
   - كل عنصر يقابل صفحة `/h-news-details/{id}` وتفاصيله الكاملة في `GET /api/News/{id}`.
   - واجهة نشطة إضافية: `GET /api/News/GetActiveOrHomeShownServicesAsync?IsActive=true&IsHomeShow=true`.
   - للترقيم الكامل: `POST /api/News/GetWithPaging?pageNumber=1&pageSize=100&orderBy=NewsDate&sortDir=DESC` بجسم `{"isActive":true}` و`Content-Type: application/json`؛ يعيد `data.items.item1[]` و`data.items.item2[0].{totalPages,currentPage,pageSize,totalItems}`.

2. **سجل الملفات الرسمية** — `GET https://www.scega.gov.sa/api/file-configuration`
   - يعيد HTTP 200 JSON (14 عنصرًا): `id`, `key`, `value` (Base64 لاسم ملف GUID)، `category` (`file` أو `report`).
   - النماذج: `ACCOUNT_UPDATE_FORM_AR/EN`, `SPEAKERS_FORM_AR/EN`, `CIVIL_DEFENSE_FORM_AR/EN`, `CYBERSECURITY_FORM_AR/EN`.
   - التقارير/الأدلة: `EXHIBITION_AND_CONFERENCE_AR/EN`, `GUIDE_BUILD_OPERATE_AR/EN`, `ANNUAL_REPORT_2025_AR/EN`.
   - التنزيل: `GET https://www.scega.gov.sa/api/fileupload/Download?AttachmentsId=<value>` (يُمرَّر Base64 كما هو أو بترميز `%3D%3D`، ولا يُفكّ إلى GUID).

3. **القواعد والإجراءات (نصوص تنظيمية ثابتة)** — `https://www.scega.gov.sa/instructions-for-services`
   - الصفحة نفسها قوقعة SPA؛ محتواها الكامل في أصول الترجمة `GET https://www.scega.gov.sa/assets/i18n/ar.json` (~225KB JSON) وتحت المفاتيح `RULES_PAGE`, `DETAILS3`, `DETAILS5`, `DETAILS7`, `INSTRUCTIONSFORSERVICES`, `FORM_STATIC`.
   - الصفحات المرتبطة (تُصيَّر بالمتصفح/JavaScript):
     - `/instruction-details` — قواعد وإجراءات إقامة المحاضرات والاجتماعات وورش العمل (PDF: `downloadfile1`).
     - `/instruction-details2` — قواعد وإجراءات إقامة المعارض التعريفية (PDF: `downloadfile2`).
     - `/instruction-details4` — قواعد وإجراءات إقامة المعارض التجارية (PDF: `downloadfile2`).
     - `/instruction-details5` — قواعد وإجراءات إقامة المؤتمرات في المملكة.
     - `/instruction-details6` — المعارض التجارية (PDF: `downloadfile6`).
     - `/instruction-details7` — سياسات وإجراءات إقامة معارض السلع الاستهلاكية.
     - `/instruction-details3` — شروط ترخيص إنشاء مراكز المعارض والمؤتمرات.

## Evidence / Discovered

- **الأخبار (`/api/News`)**: 3 عناصر فقط، أحدثها `2025-11-05`:
  - `id=47` — 2025-11-05 — «الهيئة العامة للمعارض والمؤتمرات تواصل جهودها لتعزيز جودة فعاليات الأعمال…» — https://www.scega.gov.sa/h-news-details/47
  - `id=40` — 2025-10-27 — «الهيئة العامة للمعارض والمؤتمرات ترحّب بإعلان فورتشن نيتها افتتاح مقرها الإقليمي في الرياض» — https://www.scega.gov.sa/h-news-details/40
  - `id=46` — 2025-10-15 — «الهيئة العامة للمعارض والمؤتمرات تبرز انطلاق موسم المعارض والمؤتمرات…» — https://www.scega.gov.sa/h-news-details/46
  - لا يوجد في هذه العناصر تعميم/برقية صريح؛ بعضها يذكر «الضوابط والمعايير المعتمدة».
- **فكّ ترميز أسماء ملفات `downloadfile*`** (من `chunk-KB3DPNGN.js`):
  - `downloadfile6` = `9df11259-aa6b-4ac6-ac4a-963d3f2a11c8.pdf` — Base64 `OWRmMTEyNTktYWE2Yi00YWM2LWFjNGEtOTYzZDNmMmExMWM4LnBkZg==` — 184,660 بايت (PDF صفحتان).
  - `downloadfile1` = `611be14e-225c-47c0-8cc6-d522755f40c7.pdf` و`downloadfile2` = `50cd48fe-856d-4abe-a0f7-b28b19b61071.pdf` — كلاهما 703,669 بايت (5 صفحات، نفس الملف sha256 يبدأ `8627e01a4d9b`).
  - `Report` = `ef59f43d-fdcb-44b5-bc0d-ffc3281a456f.pdf` — 49,876,126 بايت (تقرير كبير).
- **واجهات GET أخرى تعمل** (للسياق): `/api/open-data-libarary` (مؤشر بيانات مفتوحة واحد)، `/api/mainservice/GetAllMainServiceWithItsSubService` (~28KB)، `/api/about-us`، `/api/events`، `/api/faqs/GetActiveServicesAsync?isActive=true`.
- **لا RSS/Atom/sitemap/robots**: `/rss.xml`, `/feed`, `/atom.xml`, `/sitemap.xml`, `/robots.txt` كلها HTTP 200 `text/html` بحجم 30,743 بايت (قوقعة SPA)؛ `/api/rss` HTTP 404.
- **TLS والمضيف**: `https://www.scega.gov.sa/` شهادة صحيحة (`tls_insecure=false`). النطاق القديم `https://scega.gov.sa/` يفشل TLS (`OpenSSL SSL_read: unexpected eof while reading`). لا تلزم ترويسات خاصة؛ يكفي `User-Agent` متصفح عادي، و`Content-Type: application/json` فقط لطلب POST.
- **SPA routes**: `h-news-list`, `h-news-details/:id`, `instructions-for-services`, `instruction-details` … `instruction-details7`، `forms`, `open-data-library`.

## Limits

- لا يوجد قسم تعاميم/برقيات مخصص ولا خلاصة RSS/Atom ولا sitemap؛ الصفحات العامة HTML قوقعة SPA لا تسرد المحتوى في HTML الأولي (يلزم JavaScript أو قراءة `assets/i18n/ar.json`/حِزم JS).
- `/api/News` يعيد 3 أخبار فقط (آخرها 2025-11-05) ولا يحوي حقل URL جاهز؛ ابنِ رابط التفاصيل من `id` (`/h-news-details/{id}`) وفلتر `nameAr`/`descriptionAr` بالكلمات: تعميم/تعاميم/برقية/آلية/آليات/ضوابط/توجيه/تعليمات.
- الترقيم الكامل عبر `POST /api/News/GetWithPaging` (أداة `verify_site_profile.py` تجلب GET فقط، لذا يتحقق الحي عبر `GET /api/News`).
- النصوص التنظيمية (قواعد وإجراءات المعارض والمؤتمرات والمحاضرات وورش العمل) ثابتة وغير مؤرخة ولا تُنشر كتعاميم دورية؛ لا تفترض وتيرة شهرية.
- بعض الملفات كبيرة (التقرير ~49.9MB) فلا تُجلب في الفحص الدوري؛ اكتفِ بالبيانات الوصفية والملفات الصغيرة عند الحاجة.
- `eservices.scega.gov.sa` نطاق منفصل يتطلب تسجيل دخول؛ النطاق القديم `scega.gov.sa` غير صالح بسبب TLS.

## Exact proof command

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id scega --live
```
