# Demo notes for Dan

Built 2026-09-13 overnight for the Kyle Bashford demo. Everything here is what to say and what to swap before this goes live on kmbelectric.com.

## What is real (verified from public listings)

- Phone 719-963-5191, email kylebashford@kmbelectric.com, Colorado Springs 80923, veteran owned, military discounts. ZIP confirmed by Kyle 2026-09-25; other details came from his current GoDaddy site and Google listing.
- Hours Mon to Fri 7 to 5, Saturday and Sunday closed (confirmed by Kyle 2026-09-25).
- Colorado Electrical Contractor license #102799 and Castle Rock CR26-0392 (BuildZoom license verification, June and August 2026).
- 118 permitted projects over three years, top 3 percent of Colorado contractors, BuildZoom score 112 of 55,949 (BuildZoom permit data).
- 5.0 rating on Google (11 reviews), Angi and HomeAdvisor (2 reviews each).
- All five testimonials are real reviews, quoted from Google and Angi with names as shown publicly. Two Google reviews were truncated on the listing, so they end at the last full sentence.

- The logo is his actual shield-and-bolt PNG from the old site.
- Services list is the union of his old site, his Angi profile, and the work types in his permit history (400 amp services, generators, hot tubs, EV chargers, kitchen and basement remodels, ADUs).
- "Melissa" is named in a Google review as his scheduler. If that is wrong, remove her from the CTA and form copy.

## What is sample or assumed (tell Kyle)

- The recent-work collage (now six tiles) and the featured Service & Panel Upgrades card use real KMB job photos sent by Melissa 2026-10-14 (soffit lighting, boom lift crew, standby generator, panel and conduit, service fleet; crew members are KMB staff and approved for the public site) plus a Level 2 EV charger install sent by Melissa 2026-10-19. Captions are generic job types with no cities, since Melissa did not supply locations. Only the hero background is still a stock Unsplash placeholder.
- "Warranty on our workmanship" comes from his Angi profile ("Warranties: Yes"); confirm terms.
- Social icons: resolved. The placeholder Facebook and Instagram icons were removed 2026-12-02; the Facebook icon was restored the same day with the real KMB page link Melissa provided (https://www.facebook.com/share/18wrHiXyx1/?mibextid=wwXIfr). No Instagram icon, since no Instagram link was provided.
- Privacy policy is a plain default.

## Lead form

The estimate form posts to FormSubmit using Dan's hash, so demo submissions land in daniel.g.moses@gmail.com with subject "KMB Electric estimate request: <service>". No Doll rule fires on that subject. FormSubmit activates per sending host, so the hash from Brenda's site still needed a one-time "Activate Form" click for dmos3s.github.io (done during the build, see the session summary). Any new host, including kmbelectric.com at go-live, needs the same one-time activation.

To route leads to Kyle at go-live: change `ENDPOINT` in `index.html` to `https://formsubmit.co/ajax/kylebashford@kmbelectric.com`, submit once, and have Kyle click the activation email. Or point it at whatever CRM he picks later.

## Hosting

- Source: GitHub `Dmos3s/kmb-electric` (public, static, no secrets).
- LIVE since 2026-09-28 at https://kmbelectric.com (GitHub Pages custom domain, HTTPS enforced). www and the old dmos3s.github.io/kmb-electric URL redirect to it. FormSubmit is activated for the kmbelectric.com host.
- Cutover record and DNS values are in CUTOVER.md. GoDaddy still holds the domain (Kyle is the registrant); Microsoft 365 email is billed by Microsoft directly and was not touched.

## Domain (Kyle keeps kmbelectric.com)

The domain is registered at GoDaddy and currently serves GoDaddy Website Builder. At cutover:

1. Kyle stays the registrant. Nothing transfers.
2. In GoDaddy DNS, change the A record for `@` and the CNAME for `www` to the new host (Vercel: A 76.76.21.21 and CNAME cname.vercel-dns.com; Lovable: A 185.158.133.1 plus its TXT verification).
3. Keep his GoDaddy email/MX records untouched so kylebashford@kmbelectric.com keeps working. Check whether email is GoDaddy Workspace or Microsoft 365 before touching DNS.
4. Cancel the Website Builder subscription only after the new site is live on the domain.
5. Add the site to Google Search Console and Bing, submit `sitemap.xml`, and set the website URL on his Google Business Profile.

## Ideas for the pitch

- CRM: his Google reviews mention scheduling and follow-up, so a simple lead inbox plus text-back (the same Doll lead-text pattern used for Swann's Nest and Brenda) is an easy add.
- Review funnel: a "leave us a review" link straight to his Google listing on the invoice or a thank-you text.
- Service pages for SEO (EV chargers, hot tubs, panel upgrades) each with its own URL once the design is approved.

## Lead routing (updated 2026-09-14)

Every form submission now does two things:

1. Email via FormSubmit: primary daniel.g.moses@gmail.com (Dan's activated hash), with `_cc: kylebashford@kmbelectric.com`, so Kyle gets the same email. Verified: the cc leg delivers without any activation on Kyle's side.
2. Text to Kyle and Melissa from Doll's line (+17194030923) via the Hermes bridge at https://sms.fusehq.cloud/kmb-lead (`kmb-lead.service`, `/opt/hermes/scripts/kmb_lead_bridge.py`, port 8095, token in `/etc/kmb-lead.env`, log `/var/lib/kmb-lead/leads.log`). Same design as the Swann's Nest bridge. `{"test": true}` routes the text to Dan instead of Kyle. The public token in the page JS only allows sending this one message to Kyle, so it is safe to be public, same as Swann's Nest.

Do not submit the live form as a test unless you want Kyle to get a real email and text.

Delivery gotcha (2026-09-28): the bridge logs SENT when Telnyx accepts the message, not when it is delivered. Texts that carried the Number Lookup blurb (carrier, "listed as" name, city) were silently dropped by Telnyx's spam filter (error 40002). The bridge now sends only a landline warning, greets Kyle and Melissa by name, says "your website" instead of the bare domain, and staggers the two sends. To prove delivery, pull the Telnyx detail records (see the Hermes memory note telnyx-lookup-blurb-spam-trap).

Search: Google Search Console property https://kmbelectric.com/ is verified under Dan's Google account (HTML file), sitemap submitted 2026-09-28, homepage indexing requested. Bing Webmaster: site verified via BingSiteAuth.xml under Dan's account and sitemap submitted 2026-09-28.

## Text-us bubble (added 2026-09-14)

A "Text us" bubble on every page (desktop: bottom-right pill; design B on phones: the bottom bar's Text button) asks for name, cell and the question. Submit POSTs to the Hermes bridge with `kind: "text"`, and Kyle gets a text from Doll's line with the visitor's cell so he replies straight from his phone. A copy also goes by email (subject "KMB Electric text request: <name>", cc Kyle). This is the web-to-text model: the back and forth happens as normal texting on the customer's phone, not in the browser.

Test mode: open either site with `?test=1` on the URL (for example https://kmbelectric.com/?test=1). Then the bubble and the estimate form text DAN instead of Kyle and Melissa, tagged [TEST], and the email is not cc'd to Kyle. Use that to demo it without pinging Kyle. Until 2026-09-28 only the bubble honored the flag; the estimate form always texted Kyle and Melissa, which is how they got the "Fable go-live check" text at 11:30 on cutover day. Fixed in commit 3f025ab and verified with an intercepted Playwright run on the live domain (test=1 sends test:true and no _cc; plain URL sends test:false with the cc). GitHub Pages sits behind a CDN with a 10 minute cache, so verify a fresh deploy with a cache-busting query string.

Pitched upgrade, not built: a dedicated KMB Telnyx number relayed through Hermes so replies come from a business number instead of Kyle's personal cell. Needs Dan to buy the number and add it to the A2P registration.

## Client revisions confirmed 2026-09-25

- Use the dark version.
- Present commercial work only as small scale commercial tenant finishes.
- Do not advertise commercial EV charging or routine service calls in Castle Rock.
- Avoid time-sensitive promises and exact permit counts in marketing copy. The trust bar's permitted-jobs count (100+) was removed on 2026-12-22 at Kyle's request; no job count goes on the site unless Kyle gives the number himself.
- Hours Mon to Fri only. ZIP 80923. Kyle wants the KMB business texting number, alerts to Melissa too, and asked what happens on calls to it.

## Layout gate for the runner (2026-10-14)

Any change that touches CSS, photos, or the Recent Work collage must pass `/home/danmoses/.local/bin/kmb_shot.py index.html --out /tmp/kmbshot` on the runner box (Playwright in `~/.venvs/pw`). It renders phone, tablet, laptop and desktop, writes a PNG per width, and fails with OVERLAP lines if collage tiles overlap. The runner is told to open the PNGs and look before committing. Added after the first real-photo swap shipped with the generator tile covering the house tile's caption. The collage stagger is now `align-self:end` on the second tile, no negative margins.

## October 31, 2026 build: pages, gallery, FAQ, analytics, report

- Site layout: shared `assets/site.css` and `assets/site.js` (absolute `/assets/` paths with a `?v=` cache buster). index.html no longer holds inline CSS or JS.
- New pages, generated by `tools/gen_pages.py` (edit the HTML directly for small changes; re-running the generator overwrites them): `/ev-chargers`, `/panel-upgrades`, `/hot-tubs`, `/generators`, `/projects`. Each service page has Service, BreadcrumbList and FAQPage JSON-LD and the estimate form with the service preselected. Facts only, no prices.
- Homepage FAQ section (`#faq`) with FAQPage JSON-LD. Nav and footer link to the new pages; the four matching service cards have Learn more links.
- Preview locally with `python3 tools/serve.py` (clean URLs like GitHub Pages) at http://127.0.0.1:8771.
- Analytics: self-hosted GoatCounter on Zeus at https://kmbstats.fusehq.cloud (service `goatcounter.service`, SQLite in /var/lib/goatcounter, tunnel route in config-provision.yml). Beacon on every page. Login details for the dashboard are in /opt/hermes/secrets/goatcounter-admin on Zeus (root only). Two-level subdomains do not get a Cloudflare certificate, which is why it is kmbstats and not kmb.stats.
- Monthly report: `kmb-client-report.timer` on Zeus (1st of the month 09:00 MT) runs `/home/danmoses/.local/bin/kmb_monthly_report.py`, which pulls GoatCounter numbers and leads from the bridge log, has Claude write the email in Dan's voice, and hands it to Doll. Doll emails Dan for a SEND approval (skill `kmb-client-report`) before anything goes to Kyle and Melissa.
- Runner gate: `kmb_shot.py .` now serves the repo and checks every page at four widths for overlaps, horizontal scroll and console errors.
- Renewal: `kmb-renewal-2027.timer` drafts the next annual invoice into the FuseHQ approval queue on September 1, 2027.

## Lead email path changed (November 20, 2026)

FormSubmit started taking 40 to 60 seconds to answer and stopped delivering mail around November 16 (three KMB leads on 11/4, 11/16 and 11/20 produced a text but no email, and the estimate button sat on "Sending" until FormSubmit answered). The fix:

- The lead bridge on Zeus (`/opt/hermes/scripts/kmb_lead_bridge.py`) now sends the lead email itself, from Doll <ai@fusehq.cloud> through the local n8n `email-send-as` webhook, to Kyle, Melissa and Dan, alongside the texts. It answers `{"ok", "texted", "emailed"}` in about a second. The full note is in the email (texts still carry the first 240 characters) and every lead is appended to `/var/lib/kmb-lead/leads.jsonl`. Log lines: `SENT ...` for texts (unchanged format, the monthly report parses it) and `EMAIL ok|FAILED ...`.
- `assets/site.js` posts each lead to the bridge once (with the page path) and shows success as soon as the bridge answers. FormSubmit is only a fallback: it is fired, without waiting, when the bridge is unreachable, takes over 10 seconds, or reports `emailed: false`.
- `?test=1` still routes everything to Dan only (text and email, subject prefixed [TEST]).
- Replies to a lead email go to Doll's mailbox, the footer of the email says so.
