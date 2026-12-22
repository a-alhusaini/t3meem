# صحة المصادر وقدرة الحصد المباشر — t3meem

مُولَّد آليًا بواسطة `probe_authorities.py` في 2026-12-22 — لكل جهة في السجل (96) فُحصت صفحتها الرسمية.

**دلالة الأعمدة:** `auto` = مغطاة بحاصد مباشر/سجل تغطية؛ `direct-html` = صفحة رسمية تحوي كلمات تعاميم وروابط ملفات (قابلة للحصد)؛ `page-no-circ` = الصفحة تعمل بلا إشارات تعاميم في HTML الساكن؛ `fetch-failed` = حجب/فشل DNS/HTTP (يحتاج فحصًا يدويًا أو متصفحًا).

| الجهة | الطريقة | القدرة | HTTP | كلمات تعاميم | PDF | مرشحات | خلاصات مكتشفة | ملاحظة |
|---|---|---|---:|---:|---:|---:|---:|---|
| فهرس آربيتر (مجمّع) (`arbiter`) | aggregator | ✅ auto | 200 | 52 | 0 | 6 | 0 |  |
| مجمّع بوادر (78 جهة — مقارنة) (`bawadir`) | aggregator | ✅ auto | 200 | 0 | 0 | 0 | 0 |  |
| هيئة السوق المالية (`cma`) | auto | ✅ auto | 200 | 76 | 128 | 0 | 0 |  |
| الهيئة العامة للموانئ (`mawani`) | auto | ✅ auto | 200 | 0 | 0 | 0 | 0 |  |
| وزارة السياحة (`mt`) | auto | ✅ auto | 200 | 12 | 8 | 0 | 0 |  |
| البنك المركزي السعودي (`sama`) | auto | ✅ auto | 200 | 106 | 4 | 6 | 0 |  |
| الهيئة العامة للغذاء والدواء (`sfda`) | auto | ✅ auto | 200 | 6 | 6 | 1 | 0 |  |
| الهيئة السعودية للمراجعين والمحاسبين (SOCPA) (`socpa`) | auto | ✅ auto | 200 | 12 | 0 | 1 | 0 |  |
| جريدة أم القرى (الجريدة الرسمية) (`uqn`) | auto | ✅ auto | 200 | 0 | 0 | 0 | 0 |  |
| مجلس الضمان الصحي (`chi`) | manual | 🟢 direct-html | 200 | 6 | 0 | 2 | 0 | TLS insecure fallback |
| الهيئة العامة للطيران المدني (`gaca`) | manual | 🟢 direct-html | 200 | 6 | 0 | 5 | 0 | TLS insecure fallback |
| الهيئة العامة للتجارة الخارجية (GAFT) (`gaft`) | manual | 🟢 direct-html | 200 | 1 | 9 | 0 | 0 |  |
| هيئة التأمين (`ia`) | manual | 🟢 direct-html | 200 | 2 | 18 | 0 | 0 |  |
| وزارة الاستثمار (`misa`) | manual | 🟢 direct-html | 200 | 6 | 8 | 0 | 0 |  |
| وزارة المالية (`mof`) | manual | 🟢 direct-html | 200 | 4 | 0 | 1 | 0 |  |
| المجلس الأعلى للقضاء (SJC) (`sjc`) | manual | 🟢 direct-html | 200 | 4 | 1 | 0 | 0 |  |
| الهيئة العامة للنقل (`tga`) | manual | 🟢 direct-html | 200 | 7 | 0 | 2 | 0 |  |
| الهيئة العامة للأوقاف (`awqaf`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| منصة بلدي (BALADY) (`balady`) | manual | ⚪ page-no-circ | 200 | 0 | 2 | 0 | 1 |  |
| لجنة الإفلاس (BKC) (`bkc`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 | TLS insecure fallback |
| هيئة الخبراء بمجلس الوزراء (BOE) (`boe`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 | TLS insecure fallback |
| ديوان المظالم (`bog`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الغرف التجارية (تعاميم منقولة) (`chambers`) | manual | ⚪ page-no-circ | 200 | 5 | 0 | 0 | 0 |  |
| هيئة الاتصالات والفضاء والتقنية (`cst`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| هيئة الحكومة الرقمية (`dga`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| هيئة تطوير بوابة الدرعية (DGDA) (`dgda`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| هيئة المدن والمناطق الاقتصادية الخاصة (ECZA) (`ecza`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| مركز إيداع الأوراق المالية وتداول السعودية (`edaa`) | manual | ⛔ fetch-failed | 200 | 0 | 0 | 0 | 0 | blocked_waf |
| هيئة كفاءة الإنفاق والمشروعات الحكومية (EXPRO) (`expro`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة العامة للمنافسة (`gac`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 | TLS insecure fallback |
| الهيئة العامة للترفيه (`gae`) | manual | ⛔ fetch-failed | 200 | 0 | 0 | 0 | 0 | blocked_waf |
| الهيئة العامة للصناعات العسكرية (GAMI) (`gami`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة العامة لتنظيم الإعلام (`gamr`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة العامة للإحصاء (`gastat`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الديوان العام للمحاسبة (GCA) (`gca`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| المديرية العامة للدفاع المدني (GDCD) (`gdcd`) | manual | ⚪ page-no-circ | 200 | 0 | 8 | 0 | 0 |  |
| الهيئة العامة للمساحة والمعلومات الجيومكانية (GEOSA) (`geosa`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| المؤسسة العامة للتأمينات الاجتماعية (`gosi`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| هيئة التقييس لدول مجلس التعاون لدول الخليج العربية (GSO) (`gso`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة العليا للأمن الصناعي (HASI) (`hasi`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| هيئة حقوق الإنسان (`hrc`) | manual | ⚪ page-no-circ | 200 | 0 | 3 | 0 | 0 |  |
| وزارة الموارد البشرية والتنمية الاجتماعية (`hrsd`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 1 |  |
| مركز الإسناد والتصفية (إنفاذ) (INFATH) (`infath`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| مدينة الملك عبدالعزيز للعلوم والتقنية (KACST) (`kacst`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| هيئة المحتوى المحلي والمشتريات الحكومية (`lcgpa`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| وزارة التجارة (`mc`) | manual | ⚪ page-no-circ | 200 | 0 | 1 | 0 | 2 | TLS insecure fallback |
| وزارة الاتصالات وتقنية المعلومات (MCIT) (`mcit`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| هيئة تطوير منطقة المدينة المنورة (MDA) (`mda`) | manual | ⚪ page-no-circ | 200 | 0 | 1 | 0 | 0 |  |
| وزارة البيئة والمياه والزراعة (`mewa`) | manual | ⚪ page-no-circ | 200 | 0 | 2 | 0 | 0 |  |
| وزارة الصناعة والثروة المعدنية (`mim`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| وزارة الثقافة (`moc`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 | TLS insecure fallback |
| الهيئة السعودية للمدن الصناعية ومناطق التقنية (مدن) (`modon`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 | TLS insecure fallback |
| وزارة التعليم (`moe`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| وزارة الخارجية (`mofa`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| وزارة الصحة (`moh`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| وزارة الداخلية (`moi`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| وزارة العدل (MOJ) (`moj`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| وزارة البلديات والإسكان (`momah`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة العامة للمنشآت الصغيرة والمتوسطة (منشآت) (`monshaat`) | manual | ⚪ page-no-circ | 200 | 0 | 2 | 0 | 0 |  |
| وزارة الرياضة (`mos`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| وزارة النقل والخدمات اللوجستية (`mot`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| وزارة الحج والعمرة (`muhu`) | manual | ⛔ fetch-failed | 200 | 0 | 0 | 0 | 0 | blocked_waf |
| المركز الوطني لإدارة النفايات (موان) (`mwan`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| هيئة الرقابة ومكافحة الفساد (نزاهة) (`nazaha`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 | TLS insecure fallback |
| الهيئة الوطنية للأمن السيبراني (`nca`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| المجلس الوطني للسلامة والصحة المهنية (NCOSH) (`ncosh`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 | TLS insecure fallback |
| المركز الوطني للتأمين الصحي (NHIC) (`nhic`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| هيئة الرقابة النووية والإشعاعية (NRRC) (`nrrc`) | manual | ⚪ page-no-circ | 200 | 0 | 4 | 0 | 0 |  |
| النيابة العامة (`pp`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة الملكية للجبيل وينبع (RCJY) (`rcjy`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة الملكية لمدينة مكة المكرمة والمشاعر المقدسة (RCMC) (`rcmc`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة الملكية لمدينة الرياض (RCRC) (`rcrc`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة الملكية لمحافظة العلا (RCU) (`rcu`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| هيئة تنمية البحث والتطوير والابتكار (RDIA) (`rdia`) | manual | ⚪ page-no-circ | 200 | 0 | 1 | 0 | 0 |  |
| الهيئة العامة للعقار (`rega`) | manual | ⚪ page-no-circ | 200 | 2 | 0 | 0 | 0 |  |
| المركز السعودي للاعتماد (SAAC) (`saac`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة العامة للأمن الغذائي (`sago`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 | TLS insecure fallback |
| الهيئة السعودية للملكية الفكرية (`saip`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة السعودية للمواصفات والمقاييس والجودة (`saso`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة السعودية للمحامين (`sba`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة السعودية للمهندسين (SCE) (`sce`) | manual | ⚪ page-no-circ | 200 | 0 | 3 | 0 | 0 |  |
| الهيئة العامة للمعارض والمؤتمرات (`scega`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة السعودية للتخصصات الصحية (`scfhs`) | manual | ⚪ page-no-circ | 200 | 0 | 1 | 0 | 0 |  |
| الهيئة السعودية للبيانات والذكاء الاصطناعي (سدايا) (`sdaia`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| الهيئة السعودية لتنظيم الكهرباء (SERA) (`sera`) | manual | ⚪ page-no-circ | 200 | 0 | 10 | 0 | 0 |  |
| هيئة المساحة الجيولوجية السعودية (SGS) (`sgs`) | manual | ⛔ fetch-failed | 200 | 0 | 0 | 0 | 0 | blocked_waf |
| الهيئة العامة لعقارات الدولة (`spga`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| هيئة الهلال الأحمر السعودي (`srca`) | manual | ⛔ fetch-failed | — | 0 | 0 | 0 | 0 | dns_error |
| الهيئة السعودية للبحر الأحمر (SRSA) (`srsa`) | manual | ⚪ page-no-circ | 200 | 0 | 2 | 0 | 0 | TLS insecure fallback |
| الهيئة السعودية للفضاء (`ssa`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 | TLS insecure fallback |
| الهيئة السعودية للمياه (SWA) (`swa`) | manual | ⚪ page-no-circ | 200 | 0 | 1 | 0 | 0 |  |
| الهيئة السعودية للمقيمين المعتمدين (`taqeem`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| المؤسسة العامة للتدريب التقني والمهني (TVTC) (`tvtc`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| هيئة الصحة العامة (وقاية) (`weqaya`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |
| هيئة تنظيم المياه والكهرباء (`wera`) | manual | ⚪ page-no-circ | 200 | 0 | 10 | 0 | 0 |  |
| هيئة الزكاة والضريبة والجمارك (`zatca`) | manual | ⚪ page-no-circ | 200 | 0 | 0 | 0 | 0 |  |

## جهات قابلة للحصد المباشر (direct-html) — مرشحة لأتمتة قادمة

### هيئة التأمين (`ia`) — https://www.ia.gov.sa/Regulations

### مجلس الضمان الصحي (`chi`) — https://www.chi.gov.sa/Rules/Pages/DecisionsCirculars.aspx
- القرارات والتعاميم → https://www.chi.gov.sa/Rules/Pages/DecisionsCirculars.aspx
- القرارات و التعاميم → https://www.chi.gov.sa/Rules/Pages/DecisionsCirculars.aspx

### الهيئة العامة للنقل (`tga`) — https://tga.gov.sa/ar/activities-services/maritime-circulars
- تعاميم النقل البحري → https://tga.gov.sa/ar/activities-services/maritime-circulars
- تعاميم النقل البحري → https://tga.gov.sa/ar/activities-services/maritime-circulars

### وزارة المالية (`mof`) — https://www.mof.gov.sa/ar/announcements-and-circulars
- الإعلانات والتعاميم → https://www.mof.gov.sa/ar/announcements-and-circulars

### الهيئة العامة للطيران المدني (`gaca`) — https://gaca.gov.sa/
- تعاميم السلامة والاستدامة البيئية → https://gaca.gov.sa/rules-and-regulations-category?searchKey=&Category=Circulars&SubCategory=safety+and+environment+Circulars
- تعاميم النقل الجوي → https://gaca.gov.sa/rules-and-regulations-category?searchKey=&Category=Circulars&SubCategory=Air+Transport+Facilitations+Circulars
- تعاميم تجربة وحقوق المستفيد → https://gaca.gov.sa/rules-and-regulations-category?searchKey=&Category=Circulars&SubCategory=Customer+Rights+Circulars
- التعاميم الاقتصادية → https://gaca.gov.sa/rules-and-regulations-category?searchKey=&Category=Circulars&SubCategory=Economics+Circulars

### وزارة الاستثمار (`misa`) — https://misa.gov.sa/circulars/

### الهيئة العامة للتجارة الخارجية (GAFT) (`gaft`) — https://gaft.gov.sa/

### المجلس الأعلى للقضاء (SJC) (`sjc`) — https://www.scj.gov.sa/

