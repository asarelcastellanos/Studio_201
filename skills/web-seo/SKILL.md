---
name: web-seo
description: Sets what a public web page needs so search engines index it correctly and shared links show a proper preview, covering titles, descriptions, canonical URLs, Open Graph tags, share images, icons, robots.txt, sitemaps, and structured data, plus how to check them. Use when building or changing a public web page or site, adding a page, or preparing a site to launch, and when asked about SEO, metadata, link previews, favicons, sitemaps, or structured data, even when the user only says "build a landing page". Not for screens behind a login, and not for page speed, which is the web-performance skill.
---

# Web SEO and metadata

Search engines and link previews read the HTML the server sends. Get the facts in that HTML right, keep them true, and skip the folklore.

## Every public page

- **`<title>`:** unique to the page, says what the page is, then the site name once. There is no length limit to hit. Do not pad or cut to a character count.
- **`<meta name="description">`:** one or two sentences, unique to the page, written for a person deciding whether to click.
- **One `<h1>`** that matches what the title promises.
- **Content in the HTML.** Render it on the server or at build time. Link previews and most AI crawlers do not run JavaScript.
- **Links are `<a href>`** with a real URL. A click handler on a `<div>` is not a link to a crawler.
- **Images that matter are `<img>` with `alt`.** A CSS background is not indexed.

## The site address

Canonical and share tags need the production address. If I have not given it, ask. Never write `localhost`, a preview URL, or a domain you made up. Leave the tag out and tell me.

- **Canonical:** `<link rel="canonical">` with the absolute `https://` address of the page itself.
- **`og:url`** holds the same address as the canonical.

## Link previews

- **Tags:** `og:title`, `og:description`, `og:image`, `og:url`, `og:type`, `og:site_name`, and `twitter:card` set to `summary_large_image`.
- **Share image:** 1200 by 630 px, PNG or JPEG, under 5 MB, never SVG. Give it as an absolute `https://` address, with `og:image:width`, `og:image:height`, and `og:image:alt`.
- **The image file must exist** in the project. A tag that points at a missing file is worse than no tag.
- **Icons:** `favicon.ico` at 32 by 32, an SVG icon, and `apple-touch-icon.png` at 180 by 180. Add a web app manifest only for an installable app.

## Crawling

- **`robots.txt`** allows crawling and names the sitemap. It does not keep a page out of search. For that, use `<meta name="robots" content="noindex">` on a page crawlers can reach.
- **Remove any leftover `noindex`** before launch.
- **`sitemap.xml`** lists absolute addresses. Leave out `<priority>` and `<changefreq>`, which Google ignores.
- **AI crawlers** are allowed by default. Block one only when I ask.

## Structured data

- **Format:** JSON-LD in a `<script type="application/ld+json">`.
- **Mark up only what a visitor can see on the page.** Never invent a rating, a review, a price, an address, or opening hours.
- **Pick the type that fits:** `WebSite` with `Person` or `ProfilePage` for a personal site, `LocalBusiness` for a business with a location, `Article` for a post, `Product` with a real offer for something on sale.
- **Do not add `FAQPage` or `HowTo`.** Google no longer shows them.

## Leave these out

- The `keywords` meta tag, and `index, follow`, which is already the default.
- An `llms.txt` file. Search engines ignore it. Add one only when I ask.
- Keyword stuffing, text rewritten "for AI", and content chopped into chunks for crawlers.

## Check it

Lighthouse's SEO score passes a page with a `localhost` canonical, a missing share image, and broken JSON-LD. Run these too, against the built page served locally. Read the raw HTML with `curl`: fetch tools strip `<script>` tags and hide the JSON-LD.

```sh
U=http://localhost:3000
# canonical and share tags that are not absolute https
curl -s $U | grep -Eio '(canonical|og:url|og:image)"[^>]*(href|content)="[^"]*"' | grep -Ev '="https://'
# JSON-LD that does not parse
curl -s $U | python3 -c 'import sys,re,json;[json.loads(b) for b in re.findall(r"<script[^>]*ld\+json[^>]*>(.*?)</script>",sys.stdin.read(),re.S)]'
```

Both print nothing when the page is right. Then confirm by hand:

- Every file the head points to exists in the build: the share image, each icon, the manifest.
- The title and description differ on every page.
- Every fact in the JSON-LD appears on the page.

## Report

Say what you added and what you ran. Name what needs me: the production address, facts you could not confirm, and anything left out because it was unknown. Rich result tests, Search Console, and each platform's preview tool need the live site, so list those as not checked.
