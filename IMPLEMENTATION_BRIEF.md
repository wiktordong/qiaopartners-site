# Status — repositioning (13 Nov 2026), branch `repositioning-2026-11`

Done: new positioning and visual identity, multi-page site (home, about, services, industries, contact, china-entry) in EN/PL/ZH/RU, qualified enquiry form, self-hosted fonts, SEO (titles, hreflang, sitemap with alternates, JSON-LD: ProfessionalService, Service, FAQPage, BreadcrumbList), Insights restyled; Insights part 1 un-hidden (Wiktor's decision of 13 Nov), byline "CEO – Qiao Partners".

## Claims Wiktor must confirm before going live
1. Accenture listed among team members' previous employers (founder: GS, JPM, Tencent).
2. "7 years" China–Europe experience attributed to the founder (confirmed by Wiktor 13 Nov).
3. Founder "studied economics and finance in Beijing" (About → Leadership).
4. Location: site now says only "Warsaw, Poland". Beijing was removed from structured data; the old site claimed Warsaw and Beijing and "3 countries". Re-add only if there is a real presence.
5. Independence statement: not affiliated with any distributor, manufacturer, investor or government body.
6. "Reply within one working day" promise on the contact page.
7. Licence for the two photos in `img/brand/` (bridge, glass office).

## Missing assets
- Licensed photography for industrial automation / robotics, data centres, automotive production.
- Professional review of the Chinese and Russian copy by a native business reader.
- Calendly is often unreachable from mainland China; WeChat QR and form are the fallback.


## Open items from the 9 Dec 2026 update (three-stage model)
- Insights draft "Why localization is becoming the entry ticket to Europe" (_src/insights/articles_policy.py): Wiktor to write the body; set draft=False to list and index it.
- Sector photos are stand-ins: data centre (glass office), water (port tank farm), machinery (production hall). Real sector photos wanted.
- Contact form: the old required "Current European presence" field was replaced by the optional "Where are you today?" (form field `where_today`).
- English uses "localize/localization" (brief's wording) next to "-ise" elsewhere; decide on one style.
