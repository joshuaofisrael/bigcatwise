"""AI generated, photorealistic images of the page subject (added 23 Oct 2026). No people, no news events.
Files: img/ai-<slug>-960.webp and -480.webp (3:2). Generated with the Grok Bot image tool, originals in /workspace/animal-sites/big-cats/ai/.
Placed after the Nth </section> of the page body (after=2 by default). Each carries a small visible "AI-generated image." caption (added 30 Oct 2026), and the credits and about pages disclose AI imagery.
Joshua's rule, 2 Nov 2026 (overrides older image rules): every new article gets this hero image plus, ideally, a
second AI image further down the body (AI2 dict). The hero image also serves as the article's card thumbnail on
the blog index and the home page's "Latest from the blog" list (post_thumb())."""
import html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

AI = {
 "index.html": dict(slug="home-lioness-savanna", alt="A lioness walking through golden grass on the African savanna at sunrise, with acacia trees behind her", after=1),
 "lion.html": dict(slug="lion-cubs-play", alt="Two young lion cubs play fighting on short grass"),
 "tiger.html": dict(slug="tiger-water", alt="A Bengal tiger wading through shallow water in a green forest stream"),
 "leopard.html": dict(slug="leopard-branch", alt="A leopard resting on a thick, lichen covered tree branch at dusk"),
 "jaguar.html": dict(slug="jaguar-rainforest", alt="A jaguar resting on a mossy branch in dense rainforest"),
 "cheetah.html": dict(slug="cheetah-mound", alt="A cheetah standing on a termite mound and scanning the open plains"),
 "snow-leopard.html": dict(slug="snow-leopard-rocky", alt="A snow leopard with a thick pale coat walking across a rocky mountain slope"),
 "compare.html": dict(slug="leopard-portrait", alt="Close up of a leopard's face showing the small dense rosettes on its golden coat"),
 "behavior.html": dict(slug="lions-shade", alt="A pride of lionesses and cubs resting together in the shade of an acacia tree"),
 "habitats.html": dict(slug="habitat-savanna", alt="African savanna at golden hour with scattered acacia trees and grazing antelope"),
 "conservation.html": dict(slug="conservation-tigers", alt="A tigress and her cub walking side by side along a misty forest track"),
 "blog/do-jaguars-hunt-in-water.html": dict(slug="jaguar-swim", alt="A jaguar swimming across a muddy river with its head and shoulders above the water"),
 "blog/what-do-snow-leopards-eat.html": dict(slug="snow-leopard-ledge", alt="A snow leopard crouched on a snowy rock ledge looking down a mountain valley"),
 "blog/are-tigers-nocturnal.html": dict(slug="tiger-dusk", alt="A tiger walking along a forest track in the blue light of dusk"),
 "blog/how-big-is-a-tigers-territory.html": dict(slug="tiger-territory", alt="A tiger scent marking a tree trunk in a green forest"),
 "blog/never-enter-a-tiger-enclosure.html": dict(slug="tiger-generic", alt="A generic tiger standing in tall green grass and looking at the camera", cap="Generic AI generated image of a tiger. It does not show the incident described in this article."),
 "blog/why-do-so-few-cheetah-cubs-survive.html": dict(slug="cheetah-cubs", alt="A cheetah mother resting in dry grass with three small cubs that still have grey mantle fur"),
 "blog/why-do-male-lions-have-manes.html": dict(slug="lion-mane-portrait", alt="A male lion with a full dark mane resting in the shade of a tree"),
 "blog/can-leopards-live-near-people.html": dict(slug="leopard-scrub", alt="A leopard walking through dry scrub and tall grass at dusk with a rocky hill behind"),
 "blog/how-do-cheetahs-live-alongside-lions-and-hyenas.html": dict(slug="cheetah-mound", alt="A cheetah standing on a termite mound and scanning the open plains"),
 "blog/what-do-leopards-eat.html": dict(slug="leopard-branch", alt="A leopard resting on a thick, lichen covered tree branch at dusk", cap="AI-generated image."),
 "blog/what-do-jaguars-eat.html": dict(slug="jaguar-rainforest", alt="A jaguar resting on a mossy branch in dense rainforest", cap="AI-generated image."),
 "blog/what-do-tigers-eat.html": dict(slug="tiger-water", alt="A Bengal tiger wading through shallow water in a green forest stream"),
 "blog/why-do-male-lions-kill-cubs.html": dict(slug="lion-cubs-play", alt="Two young lion cubs play fighting on short grass"),
 "blog/what-do-lions-eat.html": dict(slug="lions-shade", alt="A pride of lionesses and cubs resting together in the shade of an acacia tree"),
 "blog/how-often-do-lion-hunts-succeed.html": dict(slug="home-lioness-savanna", alt="A lioness walking through golden grass on the African savanna at sunrise, with acacia trees behind her"),
 "blog/why-do-leopards-drag-their-kills-into-trees.html": dict(slug="leopard-larder-tree", alt="A leopard lying on a tree branch above a carcass wedged in the fork of the tree"),
 "blog/kazakhstan-releases-second-tiger.html": dict(slug="tiger-release-crate", alt="A tiger stepping out of an open wooden crate into dry reeds beside a river", after=1, cap="AI-generated image. It does not show the real release."),
 "blog/how-long-do-big-cats-live.html": dict(slug="lion-elderly-rest", alt="An elderly wild lioness with a grizzled, scarred face resting in golden grassland, with acacia trees in the distance"),
 "blog/can-tigers-swim.html": dict(slug="tiger-swim", alt="A Bengal tiger swimming across a calm forest river with its head and shoulders above the water"),
 "blog/how-far-can-a-lion-roar-be-heard.html": dict(slug="lion-roar-distance", alt="A male African lion with a full mane roaring on the savanna at dusk"),
 "blog/how-do-tigers-mark-their-territory.html": dict(slug="tiger-territory", alt="A tiger scent marking a tree trunk in a green forest"),
 "blog/how-much-does-a-tiger-weigh.html": dict(slug="tiger-dusk", alt="A tiger walking along a forest track in the blue light of dusk"),
 "blog/why-do-snow-leopards-have-long-tails.html": dict(slug="snow-leopard-tail-ridge", alt="A snow leopard crossing a narrow snowy rock ridge with its long tail extended behind it"),
 "blog/can-lions-and-tigers-interbreed.html": dict(slug="lion-mane-portrait", alt="A male lion with a full dark mane resting in the shade of a tree", cap="Generic AI-generated image of a lion. It does not show a liger or tigon, which only exist in captivity."),
 "blog/which-big-cat-bites-the-hardest.html": dict(slug="jaguar-rainforest", alt="A jaguar resting on a mossy branch in dense rainforest", cap="AI-generated image."),
 "blog/why-do-cheetahs-have-tear-marks.html": dict(slug="cheetah-mound", alt="A cheetah standing on a termite mound, face in profile with black tear marks from eye to mouth", cap="AI-generated image."),
 "blog/do-cheetahs-live-in-groups.html": dict(slug="cheetah-cubs", alt="A cheetah mother resting in dry grass with three cubs"),
 "blog/how-do-tigers-communicate.html": dict(slug="tiger-territory", alt="A tiger scent marking a tree trunk in a green forest"),
 "blog/how-long-is-a-lion-pregnant.html": dict(slug="lion-cubs-play", alt="Two lion cubs playing together in green grass"),
 "blog/how-much-does-a-lion-weigh.html": dict(slug="lions-shade", alt="A pride of lions resting in the shade of a tree on the savanna"),
 "blog/what-is-a-black-panther.html": dict(slug="leopard-branch", alt="A leopard resting on a tree branch"),
}
# Second AI image for an article, added partway through the body (Joshua's rule, 2 Nov 2026: hero plus a second
# image where it makes sense). Same file and caption convention as AI; placed at its own `after` position.
AI2 = {
 "blog/kazakhstan-releases-second-tiger.html": dict(slug="tiger-camera-trap", alt="A camera trap strapped to a tree above large tiger paw prints in riverside mud", after=5, cap="AI-generated image. Camera traps and collars help teams follow released tigers."),
 "blog/how-long-do-big-cats-live.html": dict(slug="tiger-captive-habitat", alt="A healthy adult tiger resting on a grassy bank in a spacious, naturalistic zoo habitat with a shallow pool and no visible fencing", after=6),
 "blog/can-tigers-swim.html": dict(slug="tiger-water", alt="A Bengal tiger wading through shallow water in a green forest stream", after=3),
 "blog/how-far-can-a-lion-roar-be-heard.html": dict(slug="lion-mane-portrait", alt="A male lion with a full dark mane resting in the shade of a tree", after=3),
 "blog/why-do-snow-leopards-have-long-tails.html": dict(slug="snow-leopard-tail-wrap", alt="A snow leopard resting against a mountain boulder with its thick tail wrapped around its muzzle", after=2),
}
# image cards on the home page tiles: href -> thumbnail slug
TILE_THUMBS = {
 "lion.html": "lion", "tiger.html": "tiger", "leopard.html": "leopard", "jaguar.html": "jaguar", "cheetah.html": "cheetah",
 "snow-leopard.html": "snow-leopard", "compare.html": "ai-leopard-portrait", "behavior.html": "ai-lions-shade",
 "habitats.html": "ai-habitat-savanna", "blog/kazakhstan-releases-second-tiger.html": "ai-tiger-release-crate", "conservation.html": "ai-conservation-tigers",
 # Older blog posts that use site photos (not AI masters) still need next-read thumbnails
 "blog/how-fast-is-a-cheetah.html": "cheetah-run",
 "blog/leopard-vs-jaguar-vs-cheetah.html": "cheetah",
 "blog/do-cheetahs-abandon-hunts-because-they-overheat.html": "cheetah-grass",
 "blog/which-big-cats-can-roar.html": "lion-yawn",
 "blog/why-do-tigers-have-stripes.html": "tiger",
 "blog/how-many-big-cats-are-left.html": "home-tiger-cub",
 "blog/why-do-lions-live-in-prides.html": "lion-pride",
 "which-big-cat-is-it.html": "ai-leopard-portrait",
}
TILE_ALT = {
 "lion.html": "A male African lion with a golden mane", "tiger.html": "A Bengal tigress sitting on a sandy track",
 "leopard.html": "A leopard resting in a tree", "jaguar.html": "A jaguar walking through grass",
 "cheetah.html": "A cheetah standing in long grass", "snow-leopard.html": "A snow leopard walking past green plants",
 "compare.html": "Close up of a leopard's face", "behavior.html": "Lions resting in the shade of a tree",
 "habitats.html": "African savanna with acacia trees", "blog/kazakhstan-releases-second-tiger.html": "A tiger stepping out of a crate into riverside reeds", "conservation.html": "A tigress and her cub in a misty forest",
 "blog/how-fast-is-a-cheetah.html": "A cheetah at full sprint across short grass",
 "blog/leopard-vs-jaguar-vs-cheetah.html": "A cheetah standing in long grass",
 "blog/do-cheetahs-abandon-hunts-because-they-overheat.html": "A cheetah lying in golden grass",
 "blog/which-big-cats-can-roar.html": "A lion yawning widely",
 "blog/why-do-tigers-have-stripes.html": "A Bengal tigress sitting on a sandy track",
 "blog/how-many-big-cats-are-left.html": "A tiger cub in forest undergrowth",
 "blog/why-do-lions-live-in-prides.html": "A lion pride resting together",
 "which-big-cat-is-it.html": "Close up of a leopard's face",
}

def have(slug):
    return all(os.path.exists(os.path.join(ROOT, "img", "ai-%s-%d.webp" % (slug, w))) for w in (480, 960))

def _fig_html(p, rel):
    if not p or not have(p["slug"]):
        return ""
    s = rel + "img/ai-" + p["slug"]
    # every AI figure carries a small visible label (Joshua's rule, 28 Oct 2026); custom captions keep their own text
    c = p.get("cap") or "AI-generated image."
    if "ai-generated" not in c.lower() and "ai generated" not in c.lower():
        c = "AI-generated image. " + c
    # every photo caption links to the image policy page (added 18 Nov 2026)
    cap = '<figcaption>%s <a href="%simage-policy/">Source</a></figcaption>' % (html.escape(c), rel)
    return ('<figure class="photo ai"><img src="%s-960.webp" srcset="%s-480.webp 480w, %s-960.webp 960w" sizes="(max-width: 1000px) 94vw, 940px" '
            'width="960" height="640" alt="%s" loading="lazy" decoding="async">%s</figure>') % (s, s, s, html.escape(p["alt"]), cap)

def ai_html(path, rel):
    return _fig_html(AI.get(path), rel)

def _insert_after(body, n, fig):
    if not fig:
        return body
    parts = body.split("</section>")
    if len(parts) <= n:
        return body + fig
    return "</section>".join(parts[:n]) + "</section>" + fig + "</section>".join(parts[n:])

def insert_ai(body, path, rel):
    p = AI.get(path)
    # Skip when the article body already includes this figure (recovered posts keep the hero at the top).
    if p and ("ai-" + p["slug"] + "-") not in body:
        body = _insert_after(body, p.get("after", 2), _fig_html(p, rel))
    # second, optional AI image further down the article (Joshua's rule, 2 Nov 2026)
    p2 = AI2.get(path)
    if p2 and ("ai-" + p2["slug"] + "-") not in body:
        body = _insert_after(body, p2.get("after", 6), _fig_html(p2, rel))
    return body

def post_thumb(path, rel=""):
    """Small card thumbnail for a blog post's AI image, used on the blog index and the home 'Latest from the blog' list."""
    p = AI.get(path)
    if not p or not have(p["slug"]):
        return ""
    base = rel + "img/ai-" + p["slug"]
    return ('<img src="%s-480.webp" width="480" height="320" alt="%s" loading="lazy" decoding="async">'
            '<span class="ailabel">AI-generated image.</span>') % (base, html.escape(p["alt"]))

def tile_thumb(href, rel=""):
    slug = TILE_THUMBS.get(href)
    if not slug:
        return ""
    base = "img/%s" % slug
    if not all(os.path.exists(os.path.join(ROOT, "%s-%d.webp" % (base, w))) for w in (480,)):
        return ""
    lab = '<span class="ailabel">AI-generated image.</span>' if slug.startswith("ai-") else ""
    return '<img src="%s%s-480.webp" width="480" height="320" alt="%s" loading="lazy" decoding="async">%s' % (rel, base, html.escape(TILE_ALT[href]), lab)

def _thumb_for_href(href, rel=""):
    """Thumbnail HTML for a related-link href (blog AI figure or species/hub tile), or empty string."""
    path = href.split("#", 1)[0]
    if path in AI and have(AI[path]["slug"]):
        p = AI[path]
        base = rel + "img/ai-" + p["slug"]
        return ('<img src="%s-480.webp" width="480" height="320" alt="%s" loading="lazy" decoding="async">'
                % (base, html.escape(p["alt"])))
    if path in TILE_THUMBS:
        slug = TILE_THUMBS[path]
        base_fs = "img/%s" % slug
        if all(os.path.exists(os.path.join(ROOT, "%s-%d.webp" % (base_fs, w))) for w in (480,)):
            return ('<img src="%s%s-480.webp" width="480" height="320" alt="%s" loading="lazy" decoding="async">'
                    % (rel, base_fs, html.escape(TILE_ALT[path])))
    return ""

def related_reads_html(items, rel="", heading="Keep reading", limit=4):
    """3 to 4 related next-read cards with thumbnails (engagement rule, 18 Nov 2026)."""
    if not items:
        return ""
    cards = []
    for name, url in items:
        if len(cards) >= limit:
            break
        thumb = _thumb_for_href(url, rel)
        if not thumb:
            continue
        cards.append('<a class="read" href="%s%s">%s<span>%s</span></a>' % (rel, url, thumb, html.escape(name)))
    if len(cards) < 3:
        return ""
    return ('<aside class="card reads" aria-label="%s"><h2>%s</h2><div class="reads-grid">%s</div></aside>'
            % (html.escape(heading), html.escape(heading), "".join(cards)))

def insert_mid_reads(body, related, rel="", after=3):
    """Place related next-reads with thumbnails partway through the article body."""
    block = related_reads_html(related, rel, heading="Related reading", limit=4)
    return _insert_after(body, after, block) if block else body
