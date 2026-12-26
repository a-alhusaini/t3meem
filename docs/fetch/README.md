# طرق الحصد لكل جهة — fetch profiles

لكل جهة في `_data/authorities.json` ملف تعريف في `_data/fetch_profiles/<id>.json`
وشرح بشري في `docs/fetch/<id>.md` يوثّق أفضل طريقة معروفة للحصد من موقعها الرسمي
(قسم التعاميم، ترويسات مطلوبة، خلاصة RSS/Atom، واجهة JSON، خريطة موقع، أو بديل موثّق).

- القالب: `_data/fetch_profiles/_template.json`
- التحقق البنيوي: `python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id <id>`
- الإثبات الحي: `python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id <id> --live`
- كل الجهات: `python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --all --live`
- `inspect_websites.py` يستعمل `fetch_urls` والترويسات من الملف تلقائيًا عند الفحص.
