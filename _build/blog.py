from build import add, TODAY
from aiphotos import post_thumb
from sources import LAURENSON1994, MILLS2014, DURANT2000, DURANT2004, ATHREYA2013, ODDEN2014, ATHREYA2016, ATHREYA2011, BRACZKOWSKI2018, JACOBSON2016, CARTER2012, LINKIE2011, KARANTH2000, CSG, SDZ, PAN, WWF, NZP, IUCN, WILSON, DURANT, KLEMUK, WEISS, FENNELL, SLT, PACKER1990, PACKER1991, HEINSOHN1995, GOODRICH2010, SIMCHAROEN2014, BARLOW2011, BALME2017, HAYWARD2006, LYNGDOH2014, SHEHZAD2012, ERIKSSON2022, HAYWARD2016JAG, WEST2002, KAYS2002, YAMAGUCHI2004, TAYLOR1973, HETEM2013, SOLARI2025, YANG2025, CANCELLARE2024, WANG2024, STANDER1992B, STANDER1992F, FUNSTON2001, HOPCRAFT2005, SCHEEL1993, HAYWARD2005, JOUBERT2006, POWER2009, DURANT1998, HUNTER2007, HILBORN2018, SWANSON2014, VANAK2013, PACKER1983AN, PACKER1983AB, BALME2013, LEROEX2023, WHITMAN2004
from sources import HAYWARD2012T, KARANTH1995, STOEN1996, MILLER2013, KARANTH2004
from sources import CAVALCANTI2010, WECKEL2006JZ, WECKEL2006BT, NOVACK2005
from sources import MARTINS2010, HART1996
from sources import (PACKER2010LION, GOODRICH2008TIGER, SWANEPOEL2014LEOPARD, FRAGOSO2023JAGUAR,
                      MONTERRUBIO2024JAGUAR, KELLY1998CHEETAH, TIDIERE2016, NZP_TIGER_GENERAL, AWF_LEOPARD,
                      SLT_LIFECYCLE, UMN_LION_GUIDE, GWR_LIGER, THETECH_LIGER, NATGEO_HYBRID, BCSA_HYBRID,
                      WROE2005_BITE, ROZYCKA2024_BITE, SCIADV_SNOWLEOPARD_SKULL,
                      CCF_FACTS, CCF_EYESIGHT, CCF_FACTSHEET, PHILSON2024,
                      SHARP1997, WILSON2013KGALAGADI, SHIELD2023, SCIAM2013)

HETEM = ("Hetem et al. (2013) Cheetah do not abandon hunts because they overheat, Biology Letters", "https://doi.org/10.1098/rsbl.2013.0472")
BC = [("Blog", "blog/index.html")]
POSTS = []
def post(slug, *a, **k):
    k.setdefault("crumbs", BC)
    p = add("blog/" + slug + ".html", *a, **k)
    POSTS.append(p)
    return p

# ---------------------------------------------------------------- 1 ROAR
post("which-big-cats-can-roar", "Which Big Cats Can Roar? And Why Snow Leopards Can't | BigCatWise",
     "Lions, tigers, leopards and jaguars can roar; snow leopards and cheetahs cannot. Here is what the anatomy research says about why, and what the others say instead.",
     "Which big cats can roar, and why can't snow leopards?", headline="Which big cats can roar?",
     lead="Four big cats can roar: the lion, tiger, leopard and jaguar. The snow leopard cannot, even though it belongs to the same genus, <i>Panthera</i>, and neither can the cheetah, which purrs and chirps instead. Research on the throat anatomy of big cats points to the shape and tissue of the vocal folds, not just the throat bones, as the key to a true roar.",
     body='''<section class="card"><h2>The short answer</h2>
<div class="tablewrap"><table><thead><tr><th>Species</th><th>Roars?</th><th>Typical long distance call</th></tr></thead><tbody>
<tr><td><a href="../lion.html">Lion</a></td><td>Yes</td><td>Full roar, often in bouts that end in a series of grunts</td></tr>
<tr><td><a href="../tiger.html">Tiger</a></td><td>Yes</td><td>Roar; also a soft puffing greeting called a chuff</td></tr>
<tr><td><a href="../leopard.html">Leopard</a></td><td>Yes</td><td>A rasping, repeated call often compared to sawing wood</td></tr>
<tr><td><a href="../jaguar.html">Jaguar</a></td><td>Yes</td><td>A series of deep, hoarse grunts</td></tr>
<tr><td><a href="../snow-leopard.html">Snow leopard</a></td><td>No</td><td>Yowls, mews and a chuff</td></tr>
<tr><td><a href="../cheetah.html">Cheetah</a></td><td>No</td><td>Purrs, plus high pitched chirps and other calls</td></tr>
</tbody></table></div></section>
<section class="card"><h2>The old explanation: a stretchy throat bone</h2>
<p>For well over a century, the standard explanation was the hyoid apparatus, the chain of small bones that supports the tongue and larynx. In the roaring cats, part of this chain is not fully bony but is replaced by a ligament that can stretch. The idea was that this flexible hyoid lets the larynx sit lower and move more freely, lengthening the vocal tract and producing a deeper, louder sound. Cats with a fully bony hyoid, like house cats and cheetahs, were thought to purr instead.</p>
<p>The problem is the snow leopard. It shares the partly ligamentous hyoid of the other <i>Panthera</i> cats, yet it does not roar. So the hyoid alone cannot be the whole story.</p></section>
<section class="card"><h2>What newer anatomy studies found</h2>
<p>A detailed 2002 study by Weissengruber and colleagues compared the hyoid apparatus and throat of lions, jaguars, tigers, cheetahs and domestic cats. They concluded that the elastic hyoid by itself does not explain roaring; features of the larynx and especially the vocal folds matter, along with a long vocal tract.</p>
<p>In 2011, Klemuk and colleagues looked closely at the vocal folds of lions and tigers. They found the folds have a flat, square shaped surface and are built from tissue that can withstand a lot of stretching and shearing. That shape helps the folds vibrate at the low frequencies typical of a roar while needing relatively little lung pressure, which is part of why a roar can be both deep and very loud.</p>
<p>The IUCN Cat Specialist Group's profile of the snow leopard puts the missing piece simply: the snow leopard's vocal folds lack the fibro elastic tissue needed for the deep roars of other big cats. It has the "roaring" type of hyoid, but not the roaring type of vocal fold.</p></section>
<section class="card"><h2>Why do big cats roar at all?</h2>
<p>A roar is a long distance message. A lion's roar can carry over several kilometres, so it is an efficient way to tell rivals that a territory is occupied, and to help scattered pride members find each other, without the risk of a fight. Lions often roar most around dusk, through the night and at dawn, when sound travels well and they are most active. Tigers, leopards and jaguars, which live alone, also use calls to advertise their presence to neighbours and potential mates, alongside scent marks.</p></section>
<section class="card"><h2>What sounds do non roaring big cats make?</h2>
<p><b>Snow leopards</b> yowl, especially in the breeding season, mew and hiss, and make a soft, friendly puffing sound called a chuff, which tigers also use as a close range greeting.</p>
<p><b>Cheetahs</b> purr, much like a large domestic cat, and use a bird like chirp, often between a mother and her cubs. These sounds are very different from a roar and do not carry as far.</p></section>
<section class="card"><h2>Can roaring cats purr?</h2>
<p>This is genuinely debated. Domestic cats and cheetahs purr continuously as they breathe in and out. Lions, tigers, leopards and jaguars make some purr like sounds, but whether these are true purrs in the same sense is disputed, and they generally do not purr continuously the way a house cat does. Be wary of sources that state a simple rule either way.</p></section>
<section class="card"><h2>What about pumas and other cats?</h2>
<p>The puma (also called cougar or mountain lion) is a large cat but not a <i>Panthera</i>, and it does not roar; it is known for screams, whistles and purrs. Clouded leopards are not roaring cats either. That is one reason many scientists reserve the term big cat for the five <i>Panthera</i> species, with the cheetah added in everyday use. See <a href="../compare.html#definition">what counts as a big cat</a>.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Roaring cats: lion, tiger, leopard, jaguar.</li>
<li>Non roaring big cats: snow leopard and cheetah.</li>
<li>A flexible hyoid is not enough. Roaring depends on vocal fold shape and tissue as well.</li>
<li>Roars are long distance territorial and contact calls.</li></ul></section>''',
     related=[("Big cat behavior", "behavior.html"), ("Snow leopard facts", "snow-leopard.html"), ("Lion facts", "lion.html"), ("Cheetah facts", "cheetah.html"), ("Blog home", "blog/index.html")],
     sources=[WEISS, KLEMUK, CSG["snow"], CSG["lion"], NZP["cheetah"]])

# ---------------------------------------------------------------- 2 SPOTTED CATS
post("leopard-vs-jaguar-vs-cheetah", "Leopard vs Jaguar vs Cheetah: How to Tell Them Apart | BigCatWise",
     "How to tell a leopard, jaguar and cheetah apart in seconds: location, spot pattern, build, face and behavior, with a side by side comparison table.",
     "Leopard vs jaguar vs cheetah: how to tell them apart", headline="Leopard vs jaguar vs cheetah",
     lead="Start with location: a wild spotted big cat in the Americas is a jaguar, while in Africa or Asia it is a leopard or cheetah. Then check the spots. Cheetahs have solid round spots and black tear marks on the face; leopards have rosettes that are usually empty in the middle; jaguars have bigger rosettes that usually contain one or more dots, on a stockier body with a heavier head.",
     body='''<section class="card"><h2>Side by side comparison</h2>
<div class="tablewrap"><table><thead><tr><th></th><th>Leopard</th><th>Jaguar</th><th>Cheetah</th></tr></thead><tbody>
<tr><th scope="row">Where</th><td>Africa and Asia</td><td>Americas only</td><td>Africa, plus a tiny population in Iran</td></tr>
<tr><th scope="row">Markings</th><td>Small, tight rosettes, usually without a central spot</td><td>Larger rosettes, usually with spots inside</td><td>Solid round black spots, no rosettes</td></tr>
<tr><th scope="row">Face</th><td>Plain face with small spots</td><td>Broad, heavy head and strong jaw</td><td>Small head, black tear marks from eye to mouth</td></tr>
<tr><th scope="row">Build</th><td>Muscular but lithe, long tail</td><td>Stocky and powerful, relatively short tail</td><td>Slim, deep chest, long thin legs</td></tr>
<tr><th scope="row">Weight (IUCN CatSG ranges)</th><td>17 to 90 kg</td><td>36 to 148 kg</td><td>23 to 65 kg</td></tr>
<tr><th scope="row">Hunting</th><td>Stalk and pounce, often caches kills in trees</td><td>Ambush near water, skull piercing bite</td><td>Stalk then high speed chase, mainly by day</td></tr>
<tr><th scope="row">Claws</th><td>Fully retractable</td><td>Fully retractable</td><td>Semi retractable</td></tr>
<tr><th scope="row">Roars?</th><td>Yes</td><td>Yes</td><td>No, purrs and chirps</td></tr>
<tr><th scope="row">IUCN Red List</th><td>Vulnerable</td><td>Near Threatened</td><td>Vulnerable</td></tr>
</tbody></table></div></section>
<section class="card"><h2>Step 1: Where was the cat?</h2>
<p>Geography settles most cases. Wild jaguars live from Mexico to northern Argentina, and there are no wild leopards or cheetahs in the Americas. In Africa, leopards and cheetahs often share the same landscapes, so you need to look closer. In Asia, a spotted big cat is almost always a leopard (or a snow leopard in the high mountains), since the only wild Asian cheetahs left are a very small population in Iran. In zoos, of course, location tells you nothing, so read on.</p></section>
<section class="card"><h2>Step 2: Look at the spots</h2>
<p><b>Solid spots mean cheetah.</b> A cheetah's coat is covered in single, solid black dots. Neither leopards nor jaguars have that pattern on their bodies.</p>
<p><b>Rosettes mean leopard or jaguar.</b> A rosette is a ring or broken ring of dark marks around a slightly darker patch. Leopard rosettes are smaller, tighter and usually empty in the centre. Jaguar rosettes are larger, more angular and usually have one or more small dots inside. Both species have solid spots on the head, legs and belly, so look at the flanks.</p></section>
<section class="card"><h2>Step 3: Check the face and build</h2>
<p>The cheetah's black tear marks, running from the inner corner of each eye down to the mouth, are the single quickest giveaway, along with its small, rounded head and greyhound like body. Leopards look balanced and athletic, with a long tail that helps them climb. Jaguars look like heavyweights: a broad head, thick neck and chest, sturdy legs and a noticeably shorter tail.</p></section>
<section class="card"><h2>Step 4: Watch what it does</h2>
<p>Behavior is a strong clue in the wild. A spotted cat lounging on a branch with a carcass wedged beside it is very likely a leopard. A cat sprinting across open grassland in the middle of the day is very likely a cheetah. A cat swimming a river or hunting caiman on a riverbank in South America is a jaguar.</p></section>
<section class="card"><h2>What about black panthers?</h2>
<p>Black panthers are leopards or jaguars with melanism, a genetic variation that produces very dark fur. You can still separate them by location, and in good light the rosettes show through faintly, so the empty versus dotted rosette rule still works. See <a href="../leopard.html#black">black panthers explained</a>.</p></section>
<section class="card"><h2>Other spotted cats that cause confusion</h2>
<p><b>Snow leopards</b> have pale smoky grey fur with open rosettes and an extremely long, thick tail, and live in the mountains of Central and South Asia. <b>Clouded leopards</b> are smaller forest cats of South and Southeast Asia with large, cloud shaped blotches. <b>Servals</b> in Africa are much smaller, with very large ears and long legs, and <b>ocelots</b> in the Americas are small cats with chain like markings.</p></section>
<section class="card"><h2>Quick checklist</h2><ul>
<li>Americas? Jaguar.</li><li>Solid spots and tear marks? Cheetah.</li><li>Empty rosettes, lithe body, Africa or Asia? Leopard.</li><li>Dotted rosettes, big head, stocky body? Jaguar.</li><li>Grey coat and huge tail in the mountains? Snow leopard.</li></ul><p>For all six species and a region by region list, see <a href="../which-big-cat-is-it.html">which big cat is it?</a></p></section>''',
     related=[("Leopard facts", "leopard.html"), ("Jaguar facts", "jaguar.html"), ("Cheetah facts", "cheetah.html"), ("Big cat comparison table", "compare.html"), ("Blog home", "blog/index.html")],
     sources=[CSG["leopard"], CSG["jaguar"], CSG["cheetah"], SDZ["leopard"], SDZ["jaguar"], SDZ["cheetah"]])

# ---------------------------------------------------------------- 3 CHEETAH SPEED
post("how-fast-is-a-cheetah", "How Fast Is a Cheetah? 93 km/h Wild, 29 m/s Straight | BigCatWise",
     "Wild hunting cheetahs reached 25.9 m/s (93 km/h) in Botswana. A straight line record is 29 m/s. Most hunts are much slower.",
     "How fast is a cheetah? 93 km/h in the wild, 29 m/s on a straight run", headline="How fast is a cheetah?",
     published="2026-10-08", modified="2026-11-20", reviewed="2026-11-20",
     lead="The fastest speed measured in wild hunting cheetahs is 25.9 metres per second, about 93 km/h or 58 mph, from GPS collars on five cheetahs in Botswana. A straight line timing of one captive cheetah reached 29 m/s, nearly 105 km/h, and that is the class of figure the IUCN Cat Specialist Group still prints. Most wild hunts never get close to either number. Sources below were opened on 20 November 2026.",
     body='''<section class="card"><h2>The numbers at a glance</h2>
<p>Two different records get mixed together in popular accounts. One is a wild hunt. The other is a straight run by a captive cheetah. They are not the same measurement.</p>
<div class="tablewrap"><table><thead><tr><th>What was measured</th><th>Figure</th><th>Source</th></tr></thead><tbody>
<tr><td>Fastest wild hunting run, five collared cheetahs, 367 runs, northern Botswana</td><td>25.9 m/s, about 93 km/h (58 mph)</td><td>Wilson et al. 2013, <i>Nature</i>, as reported by Scientific American</td></tr>
<tr><td>The other four cheetahs in that study, each animal's best</td><td>25.4, 22.0, 21.1 and 20.1 m/s</td><td>Same report of the Nature study</td></tr>
<tr><td>Average top speed of a run in that study</td><td>14.9 m/s, about 54 km/h</td><td>Same report</td></tr>
<tr><td>Straight line timing, one captive cheetah</td><td>29 m/s, nearly 105 km/h</td><td>Sharp 1997, <i>Journal of Zoology</i>, cited by Scientific American and by Shield et al. 2023</td></tr>
<tr><td>IUCN Cat Specialist Group species page</td><td>Strides up to 7 m, and speeds up to 29 m/s</td><td>catsg.org, opened 20 Nov 2026</td></tr>
<tr><td>Separate wild collar study, six cheetahs, Kgalagadi</td><td>Peak 18.94 m/s (about 68 km/h); longest run 59 s; longest stretch above 13.9 m/s covered 379 m</td><td>J. W. Wilson et al. 2013, <i>Biology Letters</i></td></tr>
</tbody></table></div>
<p class="note">Checked 20 November 2026. The Cat Specialist Group page no longer prints "up to about 103 km/h" or a 300 m chase limit. The 29 m/s line matches the straight line record, not the Botswana hunting peak.</p></section>
<section class="card"><h2>How the wild 93 km/h was measured</h2>
<p>Older top speed figures came mostly from a handful of timed runs, often by captive cheetahs chasing a lure on a straight track. Sharp's 1997 note in the <i>Journal of Zoology</i> is the one Scientific American cites for 29 m/s, nearly 105 km/h. A 2023 review in the <i>Journal of Experimental Biology</i> by Shield, Muramatsu, Da Silva and Patel calls that timed run the first reliably measured confirmation, and describes the animal as a rewilded cheetah. Nobody had shown that wild cheetahs, hunting real prey, reached the same speed.</p>
<p>In 2013 a team led by Alan Wilson at the Royal Veterinary College, working with the Botswana Predator Conservation Trust, published collar measurements of wild hunts in the Okavango. Scientific American's report of that <i>Nature</i> paper, which we reopened on 20 November 2026, gives the detail the abstract summarises: five cheetahs, 17 months, 367 runs. The five individual bests were 25.9, 25.4, 22.0, 21.1 and 20.1 m/s. Only one run hit 25.9 m/s, about 93 km/h or 58 mph. The average top speed of a run was 14.9 m/s, about 54 km/h. The famous number is one animal's best, not a typical hunt.</p></section>
<section class="card"><h2>A second wild study never got near 93 km/h</h2>
<p>The same year, a different group (John W. Wilson, Michael Mills and colleagues, not Alan Wilson's Royal Veterinary College team) collared six free ranging cheetahs in Kgalagadi Transfrontier Park. Their <i>Biology Letters</i> paper, which we read in full on PMC on 20 November 2026, recorded a fastest speed of 18.94 m/s, about 68 km/h, and a fastest GPS acceleration of 7.5 m/s&sup2;. The mean of the greatest speeds in the six GPS tracked hunts was 12.90 m/s. Prey in the observed chases included steenbok, springbok and an ostrich chick, not the impala of the Okavango study.</p>
<p>That paper also gives the chase lengths that collar data can actually support. Every chase was brief. The longest run lasted 59 seconds. The longest stretch of continuous running above 13.9 m/s lasted 23 seconds and covered 379 m. Those are measured runs in one park, not a species wide rule that chases "seldom" pass 300 m. We no longer attribute a 300 m limit to the Cat Specialist Group, because the species page opened on 20 November 2026 does not state one.</p></section>
<section class="card"><h2>If not top speed, what wins the hunt?</h2>
<p>The Botswana collars recorded some of the highest values measured in a land mammal for acceleration, deceleration and turning. Scientific American's report of the study gives acceleration power of up to 120 watts per kilogram of body mass, about double that of the fastest racing greyhounds. The Kgalagadi paper cites that same 120 W/kg figure from the <i>Nature</i> study and argues that turns cost extra energy the forward speed figure leaves out. In the Kgalagadi hunts, speed was not what separated success from failure. Angular velocity in the last 5 seconds was higher when the hunt succeeded.</p>
<p>The Botswana cheetahs mostly hunted impala in fairly thick vegetation, so braking and sharp turns mattered more than a straight sprint. Wilson told the <i>Nature</i> news piece that sprinting is only part of the story. The authors suggested cheetahs chasing fast gazelles on open East African plains may use higher speeds. That suggestion is still a suggestion: the open plains measurement has not replaced the Okavango numbers.</p>
<div class="compare-box" id="check-another"><h3>Check another hunting style</h3>
<p>Cheetahs win short daytime chases. Lions hunt in a group and usually at much lower speed. The tear marks and the heat question are the other two cheetah pages readers open next.</p>
<ul>
<li><a href="do-cheetahs-abandon-hunts-because-they-overheat.html">Do cheetahs abandon hunts because they overheat?</a></li>
<li><a href="why-do-cheetahs-have-tear-marks.html">Why do cheetahs have black tear marks?</a></li>
<li><a href="../cheetah.html#hunting">How cheetahs hunt</a></li>
<li><a href="how-often-do-lion-hunts-succeed.html">How often do lion hunts succeed?</a></li>
</ul></div></section>
<section class="card"><h2>What makes a cheetah so fast?</h2>
<p>The Cat Specialist Group's species page, opened 20 November 2026, still lists the same body plan, now tied to the 29 m/s straight line class of speed rather than to a 103 km/h chase:</p>
<ul><li><b>Flexible spine, long legs and large thigh muscles</b> on a light frame of 23 to 65 kg. The group says this build allows strides up to 7 m.</li>
<li><b>Semi retractable claws</b> that stay partly out and grip when the cat accelerates and turns.</li>
<li><b>A long tail</b>, about half the head and body length, used for balance in turns.</li>
<li><b>Large lungs, heart and nasal passages</b>, and smaller canine roots, which leave room for a larger nasal opening. The group notes that the extra air intake matters while the cheetah holds a throttling bite after the sprint.</li></ul>
<p>Spot pattern and the black tear marks are identification, not a speed measurement. See <a href="why-do-cheetahs-have-tear-marks.html">why cheetahs have black tear marks</a>.</p></section>
<section class="card"><h2>How long can a cheetah keep it up?</h2>
<p>Not long, but the limit is not the old "300 metre" line. The two collar studies above measured short runs: a 59 second maximum in the Kgalagadi, and a 379 m stretch at the higher speeds there, against 367 Botswana runs whose average top speed was only 14.9 m/s. A common explanation used to be that cheetahs quit because they overheat. Hetem and colleagues measured body temperature in free living cheetahs and found it did not rise enough during hunts to explain stopping, and that it rose more after a successful hunt than during the chase. They concluded that cheetahs do not abandon hunts because they overheat. The more likely limit is the muscle cost of each sprint, including the turns. Our deeper dive is <a href="do-cheetahs-abandon-hunts-because-they-overheat.html">do cheetahs abandon hunts because they overheat?</a></p>
<p>After a chase a cheetah usually needs to rest and recover its breath before eating, and this is when <a href="../lion.html">lions</a> and spotted hyenas may steal its kill. How cheetahs live with those larger carnivores is covered in <a href="how-do-cheetahs-live-alongside-lions-and-hyenas.html">how cheetahs live alongside lions and hyenas</a>.</p></section>
<section class="card"><h2>Is the cheetah really the fastest land animal?</h2>
<p>Yes, on the measurements that have been published. No other land animal has a reliable sprint faster than these. The <i>Nature</i> paper's own summary notes that racing greyhounds reach about 18 m/s, below even the Kgalagadi peak of 18.94 m/s and well below the Botswana best of 25.9 m/s. The 29 m/s straight line record is faster again, and it is a captive timing, not a hunt. Shield and colleagues' 2023 review still treats the Wilson collar study as the landmark record of wild hunting, and it does not cite a later wild run that beat 25.9 m/s.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Best measured wild hunting speed: 25.9 m/s, about 93 km/h, one run among 367 in Botswana. The average run topped out at 14.9 m/s.</li>
<li>The 29 m/s figure is a straight line timing of a captive cheetah (Sharp 1997). The Cat Specialist Group page checked on 20 November 2026 says "up to 29 m/s", not 103 km/h, and it does not give a chase length.</li>
<li>A second wild study, in the Kgalagadi, peaked at 18.94 m/s. Its longest fast stretch covered 379 m.</li>
<li>Overheating is not why cheetahs stop, according to direct temperature measurements (Hetem et al. 2013).</li></ul>
<p>More on the species in our <a href="../cheetah.html">cheetah facts</a> page, and the <a href="../behavior.html#hunting">behavior hub</a>.</p></section>''',
     related=[("Cheetah facts", "cheetah.html"), ("Do cheetahs abandon hunts because they overheat?", "blog/do-cheetahs-abandon-hunts-because-they-overheat.html"), ("Why do cheetahs have tear marks?", "blog/why-do-cheetahs-have-tear-marks.html"), ("Leopard vs jaguar vs cheetah", "blog/leopard-vs-jaguar-vs-cheetah.html"), ("Big cat behavior", "behavior.html"), ("How often do lion hunts succeed?", "blog/how-often-do-lion-hunts-succeed.html")],
     sources=[WILSON, SCIAM2013, SHARP1997, SHIELD2023, WILSON2013KGALAGADI, HETEM, CSG["cheetah"], NZP["cheetah"]])

# ---------------------------------------------------------------- 4 TIGER STRIPES
post("why-do-tigers-have-stripes", "Why Do Tigers Have Stripes? The Science of Camouflage | BigCatWise",
     "Why tigers have stripes: camouflage for an ambush hunter, why an orange coat looks green to deer, and how unique stripe patterns let scientists count tigers.",
     "Why do tigers have stripes?", headline="Why do tigers have stripes?",
     lead="Tigers have stripes mainly for camouflage. The dark vertical stripes break up the outline of a large animal among tall grass, reeds and forest shadows, letting an ambush hunter creep close to its prey. And the orange coat works better than it looks to us: deer and most other mammals see colour differently from humans, and to them orange is hard to tell apart from green.",
     body='''<section class="card"><h2>Stripes as disruptive camouflage</h2>
<p>A tiger hunts by stalking to within a short distance of its prey and then rushing it, so the most important thing is not to be noticed first. Camouflage that breaks up an animal's outline is called disruptive colouration. In vegetation full of vertical stems and long shadows, bold vertical stripes make it harder to pick out the shape of a tiger's body against the background, especially in the low light of dawn and dusk when tigers are often active.</p>
<p>Tigers are the only cats with stripes. Other big cats achieve a similar effect with spots and rosettes, which suit the dappled light of woodland and forest.</p></section>
<section class="card"><h2>Why is a tiger orange, not green?</h2>
<p>To a human eye, a bright orange animal seems like poor camouflage in a green forest. The answer lies in who is looking. Humans are trichromats, with three types of colour sensitive cone cell. Most mammals, including deer, are dichromats, and they cannot reliably tell orange and green apart.</p>
<p>A 2019 study by Fennell and colleagues at the University of Bristol, published in the Journal of the Royal Society Interface, modelled how detectable different colours are to human like and dichromat observers in natural scenes. Their simulations showed that, viewed by a dichromat, a tiger's colour is very effective camouflage. They point out that deer are dichromats, so to them most predators like tigers appear green, and there is little evolutionary pressure for tigers to actually become green. They also note that making a green coat would require a major change to mammal biochemistry, since mammal fur colours come from just two pigment types, eumelanin (black and brown) and phaeomelanin (yellow to red).</p></section>
<section class="card"><h2>Is every tiger's stripe pattern unique?</h2>
<p>Yes. According to the IUCN Cat Specialist Group, stripe patterns vary between individuals in the number, width and shape of stripes, and whether they split or break into spots. The pattern on a tiger's left side is also different from its right side. This is enormously useful for conservation: scientists set camera traps in pairs on opposite sides of a trail so they photograph both flanks, then identify individual tigers from their stripes. Repeated detections of known animals let them estimate population size using capture recapture statistics, which underpins many national tiger surveys.</p></section>
<section class="card"><h2>Are tigers striped under the fur?</h2>
<p>The stripe pattern is set in the skin where the hairs grow, so shaved tiger skin shows the pattern as darker and lighter areas. The stripes are not painted on the fur alone.</p></section>
<section class="card"><h2>What about white tigers?</h2>
<p>White tigers still have stripes, which are ash grey to brown rather than black, on a white coat, usually with blue eyes. They are a rare colour variant, not a separate species or subspecies. The IUCN Cat Specialist Group notes that the last documented white tiger in the wild was shot in Bihar, India, in 1958. A white coat would make camouflage harder in most tiger habitats, which may help explain why the variant is so rare in the wild.</p></section>
<section class="card"><h2>Do stripes do anything else?</h2>
<p>Camouflage is the main accepted function. Other markings may carry signals at close range; for example, tigers have a conspicuous white spot on the back of each ear, which researchers have suggested may help communication, such as cubs following their mother, but this is a hypothesis rather than an established fact. How exactly the stripe pattern forms during development in tigers is still being studied.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Stripes break up the tiger's outline in grass and forest, helping it ambush prey.</li>
<li>Orange looks similar to green to deer and other dichromatic mammals.</li>
<li>Each tiger's stripes are unique, and left and right sides differ.</li>
<li>Scientists count wild tigers by photographing stripe patterns with camera traps.</li></ul>
<p>More in our <a href="../tiger.html">tiger facts</a> guide.</p></section>''',
     related=[("Tiger facts", "tiger.html"), ("Big cat behavior", "behavior.html"), ("How many big cats are left?", "blog/how-many-big-cats-are-left.html"), ("Blog home", "blog/index.html")],
     sources=[FENNELL, CSG["tiger"], WWF["tiger"], SDZ["tiger"]])

# ---------------------------------------------------------------- 5 POPULATIONS
post("how-many-big-cats-are-left", "How Many Big Cats Are Left in the Wild? 2026 Estimates | BigCatWise",
     "Latest estimates of how many lions, tigers, leopards, jaguars, cheetahs and snow leopards remain in the wild, what the numbers mean, and which is rarest.",
     "How many big cats are left in the wild?", headline="How many big cats are left in the wild?",
     lead="On the latest IUCN Cat Specialist Group figures there are about 3,700 to 5,600 wild tigers excluding cubs, roughly 7,400 to 8,000 snow leopards, about 6,500 mature cheetahs, about 22,000 to 25,000 lions in Africa plus about 670 in India, and 57,000 to 64,000 jaguars in the Amazon alone. There is no reliable global count for leopards. These are estimates with wide error margins.",
     body='''<section class="card"><h2>Latest estimates by species</h2>
<div class="tablewrap"><table><thead><tr><th>Species</th><th>Estimate</th><th>What is counted</th><th>IUCN status</th></tr></thead><tbody>
<tr><td><a href="../tiger.html">Tiger</a></td><td>3,726 to 5,578</td><td>Individuals excluding cubs (about 3,140 mature)</td><td>Endangered</td></tr>
<tr><td><a href="../cheetah.html">Cheetah</a></td><td>About 6,517 mature (about 7,100 adults and adolescents)</td><td>From Durant et al. 2017</td><td>Vulnerable</td></tr>
<tr><td><a href="../snow-leopard.html">Snow leopard</a></td><td>7,446 to 7,996</td><td>All individuals (2,710 to 3,386 mature)</td><td>Vulnerable</td></tr>
<tr><td><a href="../lion.html">Lion</a></td><td>About 22,000 to 25,000 in Africa; about 670 in India</td><td>Adults and subadults (Africa 2025; India 2020)</td><td>Vulnerable</td></tr>
<tr><td><a href="../jaguar.html">Jaguar</a></td><td>57,000 to 64,000 in Amazonia</td><td>About 89% of the total population</td><td>Near Threatened</td></tr>
<tr><td><a href="../leopard.html">Leopard</a></td><td>No reliable global estimate</td><td>Densities from about 1 to over 30 per 100 km&sup2; depending on area</td><td>Vulnerable</td></tr>
</tbody></table></div>
<p class="note">All figures from IUCN SSC Cat Specialist Group species summaries, which draw on IUCN Red List assessments and the studies they cite.</p></section>
<section class="card"><h2>Why the numbers are uncertain</h2>
<p>Big cats are secretive, widely spread and often live at low densities in difficult terrain, so nobody counts them one by one. Researchers estimate numbers from camera trap surveys that identify individuals by their markings, from tracks and signs, from genetic sampling of droppings, and from occupancy models that estimate how much habitat is used. Results from surveyed areas are then extrapolated to similar habitat elsewhere. Methods differ by species and region, and large areas, such as parts of the Sahara or central Africa, have little survey data.</p>
<p>That is why estimates come as ranges and why figures can shift sharply when better data arrive. The snow leopard is a good example: global estimates before 2003 were around 4,000 to 6,500, while the most recent is 7,446 to 7,996. That rise reflects more and better surveys at least as much as any real change in numbers.</p></section>
<section class="card"><h2>Total, adult or mature: read the label</h2>
<p>IUCN Red List assessments focus on mature individuals, meaning adults capable of breeding, because they determine a population's future. That figure is often much lower than the total. For snow leopards, the mature estimate of 2,710 to 3,386 is well under half of the total estimate. When comparing species, check whether a figure counts all animals, adults only or mature breeders.</p></section>
<section class="card"><h2>Which big cat is the rarest?</h2>
<p>By headline number, tigers and snow leopards are the scarcest of the six species, each with only a few thousand mature adults. By IUCN category the tiger is the only one listed as Endangered at species level.</p>
<p>Some populations are far rarer than the species totals suggest:</p>
<ul><li><b>Asiatic cheetah:</b> fewer than 50 mature individuals, only in Iran. Critically Endangered.</li>
<li><b>Jaguars of Brazil's Atlantic Forest:</b> about 200 adults, plus or minus 80.</li>
<li><b>Asiatic lion:</b> about 670 adults and subadults in 2020, all in one landscape in Gujarat, India.</li>
<li><b>Amur leopard:</b> a single small population in the Russian Far East and neighbouring northeast China.</li>
<li><b>West African lions:</b> mostly in populations of fewer than 50, with the largest, about 187 lions, in the W Arly Pendjari complex.</li></ul></section>
<section class="card"><h2>Are big cat numbers going up or down?</h2>
<p>Mostly down, with some bright spots. African lions fell from about 33,000 in 2006 to about 25,000 in 2018 on IUCN Cat Specialist Group figures, though populations in southern Africa are stable or increasing. Of the cheetah subpopulations whose trends could be assessed, 14 of 18 were declining. Leopard range shrank by 11 percent between 2016 and 2023. Tigers have lost most of their range over the past century, yet the 2025 Green Status assessment found that conservation has prevented even greater losses, and India's Asiatic lions have grown steadily from a tiny remnant over the past century. See <a href="../conservation.html">big cat conservation</a> for what is driving these trends and what helps.</p></section>''',
     related=[("Big cat conservation", "conservation.html"), ("Big cat comparison table", "compare.html"), ("Tiger facts", "tiger.html"), ("Snow leopard facts", "snow-leopard.html"), ("Blog home", "blog/index.html")],
     sources=[CSG["tiger"], CSG["lion"], CSG["leopard"], CSG["jaguar"], CSG["cheetah"], CSG["snow"], DURANT, IUCN])

# ---------------------------------------------------------------- 6 LION PRIDES (8 Oct 2026)
post("why-do-lions-live-in-prides", "Why Do Lions Live in Prides? What the Research Shows | BigCatWise",
     "Why lions live in groups when other big cats live alone: the field research on hunting, cub defence and territory, and what DNA revealed about pride kinship.",
     "Why do lions live in prides? It is not mainly about hunting", headline="Why do lions live in prides?",
     published="2026-10-08", modified="2026-10-08",
     lead="Lions live in prides mainly to protect their cubs and to hold on to good territory, not because group hunting gets each lion more food. Long term research in Tanzania's Serengeti found that females in groups did not reliably eat better than lone females, but groups of mothers were effective at defending cubs from infanticidal males, and larger groups won territorial contests against smaller ones.",
     body='''<section class="card"><h2>The short answer</h2>
<ul><li><b>Cub defence:</b> mothers pool their cubs in a nursery group, called a cr&egrave;che, and defend them together against males that would kill them.</li>
<li><b>Territory:</b> prides compete with neighbouring prides, and bigger groups tend to win.</li>
<li><b>Family:</b> the females in a pride are close relatives, so helping each other also helps shared genes.</li>
<li><b>Food is not the main reason:</b> group hunting does not consistently raise each lion's share of the meal.</li></ul></section>
<section class="card"><h2>Lions are the odd cat out</h2>
<p>Most wild cats spend their adult lives alone. Tigers, leopards, jaguars and snow leopards mostly live and hunt solo, meeting mainly to mate, and a mother raises her cubs by herself. The IUCN Cat Specialist Group describes the lion as the most social of all cat species, living in complex social systems called prides and showing group territorial behaviour. It adds that females engage in several cooperative behaviours unique among cats: pride members often give birth around the same time, and the young are reared communally.</p>
<p>A typical African pride is built around four to six adult lionesses, though prides can range from 1 to 21 females, according to the Cat Specialist Group. The lionesses are the core and the most stable part of the pride. One or more adult males, usually a coalition of two, hold tenure over the pride, typically for one breeding cycle of about two to three years. In India's Gir forest, most prides contain only two females. The closest thing to this among the other big cats is the cheetah, where some males form coalitions, often brothers, but female cheetahs live alone (see our <a href="../cheetah.html">cheetah facts</a>).</p></section>
<section class="card"><h2>The obvious idea: hunting together</h2>
<p>For a long time the natural assumption was that lions live in groups because cooperative hunting lets them catch more and bigger prey. Craig Packer, David Scheel and Anne Pusey tested this with years of observations of foraging female lions in the Serengeti, published in <i>The American Naturalist</i> in 1990 under a telling title: "Why lions form groups: food is not enough."</p>
<p>They found that when prey was scarce, two group sizes gave the best foraging success per lion: a single female hunting alone, or a group of five or six. When prey was plentiful, group size made no significant difference. If food alone explained grouping, females in small prides should have hunted alone in the lean season. Instead, radio collar data showed that females in small prides usually foraged in as large a group as they could, even when that lowered their feeding efficiency. Something other than food was holding them together.</p></section>
<section class="card"><h2>Reason 1: defending cubs from infanticide</h2>
<p>When new males take over a pride, they often kill young cubs fathered by the previous males. The Cat Specialist Group notes that infanticide is common after a takeover if cubs are under about 12 months old, and that most females lose their cubs within about a month; the lionesses then come back into breeding condition sooner, so the new males can father cubs earlier.</p>
<p>The 1990 Serengeti study found that mothers keep their cubs in a cr&egrave;che and form highly stable maternity groups that are effective in defending the cubs against infanticidal males. Most large prides contained a cr&egrave;che of four or five mothers, which lines up neatly with the group sizes those prides used.</p></section>
<section class="card"><h2>Reason 2: holding the best territory</h2>
<p>Prides defend territories, and neighbouring prides clash. The same study reported that females compete aggressively against neighbouring prides and that larger groups successfully repel smaller ones in territorial disputes. So lionesses in small prides stick together even at a cost in food.</p>
<p>Territorial defence is not perfectly fair, though. In experiments reported in <i>Science</i> in 1995, Robert Heinsohn and Craig Packer played recordings of roars from unfamiliar lions to simulate an intruding group. Some females consistently led the approach toward the "intruder," while others lagged behind and avoided the risks of fighting. The leaders seemed to recognise the laggards but did not punish them, which the authors argued is hard to explain with simple theories of cooperation.</p></section>
<section class="card"><h2>Reason 3: it is a family business</h2>
<p>Female lions usually stay in the pride where they were born, while young males leave. In 1991, Packer and colleagues used DNA fingerprinting to map relatedness in lion prides and reported their results in <i>Nature</i>. Female pride companions were always closely related. Male companions in a coalition were either closely related or unrelated, and mating partners were usually unrelated.</p>
<p>The DNA work also showed that breeding success among coalition males becomes more uneven as coalitions get larger, and that males rarely form large coalitions with non relatives. In other words, a male only accepts the role of a non breeding "helper" in a big coalition when his partners are close kin, so helping them still passes on some of his genes.</p></section>
<section class="card"><h2>So does hunting together matter at all?</h2>
<p>Yes, but it is not the whole story. Lionesses often hunt together and a group can tackle large prey that a single lion would struggle with. The point of the 1990 research is that hunting success per lion does not, by itself, explain why prides exist or why lionesses gather in the group sizes they do. Protecting cubs and holding territory explain the pattern much better.</p>
<p>Pride sizes also shrink where human hunting pressure is high and prey is scarce, according to the Cat Specialist Group. For more on pride roles, see our <a href="../lion.html#pride">lion pride guide</a> and <a href="../behavior.html">big cat behavior</a>.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>The lion is the most social cat species; a pride centres on related females.</li>
<li>Serengeti research showed food alone does not explain why lions group.</li>
<li>Groups of mothers defend cubs against infanticidal males, and bigger prides win territorial contests.</li>
<li>Female pridemates are close kin; males in large coalitions are usually relatives.</li></ul></section>''',
     faq=[("Why do lions live in groups when other big cats live alone?", "Research in the Serengeti found that lionesses group mainly to defend their cubs against infanticidal males and to hold territory against neighbouring prides. Food gains from group hunting are not enough on their own to explain it."),
          ("How many lions are in a pride?", "According to the IUCN Cat Specialist Group, African prides average four to six adult lionesses, ranging from 1 to 21, usually with a coalition of about two adult males plus cubs and subadults. In India's Gir forest most prides have only two females."),
          ("Are the lionesses in a pride related?", "Yes. A 1991 DNA fingerprinting study published in Nature found that female pride companions are always closely related, while male coalition partners may be related or unrelated.")],
     related=[("Lion facts", "lion.html"), ("Big cat behavior", "behavior.html"), ("Which big cats can roar?", "blog/which-big-cats-can-roar.html"), ("How many big cats are left?", "blog/how-many-big-cats-are-left.html"), ("Lion pride lesson plan", "teachers/lion-pride-lesson-plan.html"), ("Blog home", "blog/index.html")],
     sources=[PACKER1990, HEINSOHN1995, PACKER1991, CSG["lion"], CSG["cheetah"]])

# ---------------------------------------------------------------- 7 TIGER TERRITORY (11 Oct 2026)
post("how-big-is-a-tigers-territory", "How Big Is a Tiger's Territory? Home Range Research | BigCatWise",
     "A tiger's territory can be 12 km\u00b2 or more than 1,000 km\u00b2. Radio collar studies from Russia, Thailand and Bangladesh show why prey decides the size.",
     "How big is a tiger's territory? From 12 to over 1,000 km\u00b2", headline="How big is a tiger's territory?",
     published="2026-10-11", modified="2026-10-11",
     lead="A tiger's territory can be as small as about 12 to 14 km&sup2; or bigger than 1,000 km&sup2;, depending mainly on how much prey is around. Radio collar studies found female tigers using about 12 to 14 km&sup2; in the Bangladesh Sundarbans, about 70 to 84 km&sup2; in western Thailand and about 390 km&sup2; in the Russian Far East, where males averaged about 1,385 km&sup2;. Males' ranges are several times larger than females', and both sexes keep largely separate territories.",
     body='''<section class="card"><h2>The short answer</h2>
<div class="tablewrap"><table><thead><tr><th>Study area</th><th>Female home range</th><th>Male home range</th><th>Study</th></tr></thead><tbody>
<tr><td>Sundarbans mangroves, Bangladesh</td><td>About 12 to 14 km&sup2; (2 females)</td><td>Not measured</td><td>Barlow et al. 2011</td></tr>
<tr><td>Huai Kha Khaeng, Thailand</td><td>About 70 to 84 km&sup2; (7 females)</td><td>About 267 to 294 km&sup2; (4 males)</td><td>Simcharoen et al. 2014</td></tr>
<tr><td>Sikhote-Alin, Russian Far East</td><td>About 390 km&sup2; (14 females)</td><td>About 1,385 km&sup2; (5 males)</td><td>Goodrich et al. 2010</td></tr>
</tbody></table></div>
<p class="note">Figures are study means. Researchers used different methods (minimum convex polygons or kernel estimates), so the ranges in each row reflect the method used, and small samples mean individual tigers can differ a lot.</p></section>
<section class="card"><h2>Territory or home range?</h2>
<p>A home range is the whole area an animal uses for its everyday life: hunting, resting and raising young. A territory is an area an animal defends or keeps for itself. For tigers the two are close to the same thing, because adult tigers are solitary and neighbours of the same sex barely overlap. In the Russian study, the average overlap between neighbouring females was only about 0.11, and between neighbouring males about 0.14, on a scale where 1 would mean sharing the same ground completely. In Thailand, the researchers found that territories of both males and females had little overlap, which indicated that both sexes were territorial. For the basics of tiger life, see our <a href="../tiger.html#life">tiger facts</a>.</p></section>
<section class="card"><h2>The biggest territories: Amur tigers in Russia</h2>
<p>The largest home ranges come from the cold forests of the Russian Far East. J. Marc Goodrich, Dale Miquelle and colleagues followed radio collared Amur tigers on the Sikhote-Alin Biosphere Zapovednik from 1992 to 2006 and published the results in the <i>Journal of Mammalogy</i> in 2010.</p>
<p>Resident females used home ranges averaging about 390 km&sup2; (20 home ranges of 14 females), while males averaged about 1,385 km&sup2; (6 home ranges of 5 males). The difference between the sexes was statistically significant.</p>
<p>The study also tracked what young tigers did when they grew up. All seven radio collared male cubs left their mother's home range, but only two of six female cubs did. Daughters tended to settle next to, or inside part of, their mother's range.</p></section>
<section class="card"><h2>Mid sized territories: tigers in Thailand</h2>
<p>In Huai Kha Khaeng Wildlife Sanctuary in western Thailand, Achara Simcharoen and colleagues fitted GPS collars to 11 tigers, four males and seven females, and reported the results in <i>Oryx</i> in 2014. Male home ranges averaged 267 to 294 km&sup2; and female ranges averaged 70 to 84 km&sup2;, depending on the method. That is roughly a fifth of the Russian female figure.</p></section>
<section class="card"><h2>The smallest: tigers in mangrove forest</h2>
<p>In the Bangladesh Sundarbans, the world's largest mangrove forest, Adam Barlow and colleagues collared two adult females and published preliminary results in <i>Oryx</i> in 2011. Their home ranges averaged only 12.3 to 14.2 km&sup2;. The authors calculated that a range of about 14.2 km&sup2; would mean roughly seven adult females per 100 km&sup2; in that part of the forest. Even in this small range, one tiger moved up to 11.3 km in a single day. The authors cautioned that the estimates are preliminary, based on just two tigers, but said they point to good quality tiger habitat in the Sundarbans.</p></section>
<section class="card"><h2>Why the size varies so much: prey</h2>
<p>The main driver is food. When the Thailand team compared female home range size and prey abundance at six locations in Thailand and at sites in India, Nepal, Bangladesh and Russia, they found a significant negative correlation: the more prey an area had, the smaller the female tigers' home ranges. A female needs a range big enough to feed herself and her cubs, so where prey is thin, she has to cover far more ground. The IUCN Cat Specialist Group estimates that a tiger needs around 50 to 60 large prey animals a year, which helps explain why prey poor forests demand such huge ranges.</p>
<p>Males range more widely than females. A male's range often overlaps those of one to three females.</p></section>
<section class="card"><h2>Why territory size matters for conservation</h2>
<p>Territory size sets how many tigers a reserve can hold. A reserve that could support many females in rich mangrove or lowland forest might hold only a handful in the Russian Far East. That is why the Thailand authors suggested that monitoring prey abundance and home range size can give managers practical targets for tiger conservation.</p>
<p>The Russian study found a second link. When human caused deaths were low, females survived long enough to split their home range with their daughters, which produced smaller home ranges and a higher density of breeding females. When human caused deaths were high, females often died before they could hand over part of their range, and tiger density stayed well below what the habitat could support. The authors concluded that the effects of poaching reach beyond the animals killed, and that reserves must be well protected if they are to act as source populations for nearby unprotected forest. For more on threats and recovery, see <a href="../conservation.html">big cat conservation</a> and <a href="how-many-big-cats-are-left.html">how many big cats are left</a>.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Tiger territories range from about 12 km&sup2; in the Sundarbans to more than 1,000 km&sup2; for males in Russia.</li>
<li>Male ranges are several times larger than female ranges.</li>
<li>Neighbouring tigers of the same sex barely overlap, so tigers are territorial.</li>
<li>More prey means smaller female home ranges, and poaching keeps tiger density below what the habitat could support.</li></ul></section>''',
     faq=[("How big is a tiger's territory?", "It depends on prey. Radio collar studies found female home ranges averaging about 12 to 14 km&sup2; in the Bangladesh Sundarbans, about 70 to 84 km&sup2; in western Thailand and about 390 km&sup2; in the Russian Far East, where males averaged about 1,385 km&sup2;."),
          ("Do male tigers have bigger territories than females?", "Yes. In Thailand male ranges averaged 267 to 294 km&sup2; against 70 to 84 km&sup2; for females, and in Russia males averaged about 1,385 km&sup2; against about 390 km&sup2; for females."),
          ("Why do tiger territories vary so much in size?", "Mainly because of prey. A 2014 study comparing sites in Thailand, India, Nepal, Bangladesh and Russia found that female home ranges were smaller where prey was more abundant."),
          ("Do tigers share territory?", "Very little. Neighbouring tigers of the same sex had only slight overlap in Russia and Thailand. Young females often settle next to or within part of their mother's range, while young males leave.")],
     related=[("Tiger facts", "tiger.html"), ("Big cat behavior", "behavior.html"), ("Big cat habitats", "habitats.html"), ("Why do tigers have stripes?", "blog/why-do-tigers-have-stripes.html"), ("Why do lions live in prides?", "blog/why-do-lions-live-in-prides.html"), ("Blog home", "blog/index.html")],
     sources=[GOODRICH2010, SIMCHAROEN2014, BARLOW2011, CSG["tiger"]])

# ---------------------------------------------------------------- 8 LEOPARDS IN TREES (12 Oct 2026)
post("why-do-leopards-drag-their-kills-into-trees", "Why Do Leopards Drag Their Kills Into Trees? The Research | BigCatWise",
     "Leopards hoist about half their kills into trees, mainly to stop hyenas stealing them. What a study of 2,032 kills in South Africa found.",
     "Why do leopards drag their kills into trees? To beat the hyenas", headline="Why do leopards drag their kills into trees?",
     published="2026-10-12", modified="2026-10-12",
     lead="Leopards drag their kills into trees mainly to stop other predators stealing them, especially spotted hyenas. A study of 2,032 kills made by 104 leopards in South Africa's Sabi Sand Game Reserve found that leopards hoisted 51% of their kills, that at least 21% of kills were stolen, mostly by hyenas, and that kills left on the ground were more likely to be lost. Females that lost more kills raised fewer cubs.",
     body='''<section class="card"><h2>The short answer</h2>
<p>Hoisting a carcass into a tree is a form of food caching: the leopard stores its meal somewhere other animals cannot easily reach and comes back to feed over time. Researchers have proposed four possible reasons for it, which can overlap. The evidence from the largest study so far points clearly to one of them.</p>
<div class="tablewrap"><table><thead><tr><th>Possible reason</th><th>The idea</th><th>What the 2017 study found</th></tr></thead><tbody>
<tr><td>Avoiding theft (kleptoparasitism)</td><td>Keep the kill away from hyenas and lions</td><td>Strongly supported</td></tr>
<tr><td>Feeding time</td><td>Store a large meal to eat over a longer period</td><td>Hoisted kills were fed on for longer, but this looked like a side benefit</td></tr>
<tr><td>Food spoiling</td><td>Keep meat away from heat and scavenging insects</td><td>Possible added benefit, not the main driver</td></tr>
<tr><td>Food glut</td><td>Store surplus when prey is easy to catch</td><td>Leopards hoisted less often during resource pulses, not more</td></tr>
</tbody></table></div></section>
<section class="card"><h2>The study: 2,032 kills by 104 leopards</h2>
<p>Guy Balme, Jennifer Miller, Ross Pitman and Luke Hunter studied leopards in the Sabi Sand Game Reserve, next to Kruger National Park in South Africa, and published the results in the <i>Journal of Animal Ecology</i> in 2017. They used records of 2,032 prey items killed by 104 known leopards between 2013 and 2015. For each kill they looked at whether it was hoisted, how long the leopard fed on it and whether another animal took it, then tested how this varied with the leopard's sex and age, the size of the prey, vegetation, elevation, weather, and the risk posed by dominant competitors such as hyenas and lions.</p>
<p>Leopards hoisted 51% of their kills. At least 21% of all kills were kleptoparasitized, the scientific term for having food stolen by another animal, and most of the thieves were spotted hyenas (<i>Crocuta crocuta</i>).</p></section>
<section class="card"><h2>Which kills get hoisted?</h2>
<p>Leopards did not hoist everything. They were most likely to haul up kills of an intermediate size. A very small prey animal can be eaten quickly on the spot, so there is little to protect, while a very large one may be too heavy to drag up a trunk. Leopards were also more likely to hoist when certain competitors were around, and less likely to hoist during a resource pulse, a period when prey was abundant and easy to catch. That last result counts against the idea that tree caching is mainly about storing surplus food.</p>
<p>Once a kill was in a tree, the leopard fed on it for longer than on kills left on the ground. In other words, the tree acts as a safe larder that lets the cat return to the same carcass.</p></section>
<section class="card"><h2>Which kills get stolen?</h2>
<p>Kills were more likely to be stolen when the prey was larger, when it was not hoisted, and in parts of the reserve where the chance of meeting hyenas was highest. Thefts were also more likely at lower temperatures. Spotted hyenas are poor climbers, so a carcass wedged in the fork of a tree is much harder for them to reach than one lying in the grass. For more on how leopards hunt and where they live, see our <a href="../leopard.html#hunting">leopard facts</a>.</p></section>
<section class="card"><h2>Why it matters: lost kills mean fewer cubs</h2>
<p>The most striking result is about breeding. Female leopards that lost a higher share of their kills to thieves had lower annual reproductive success than females that lost fewer kills. Stolen meat is not just a missed meal; for a mother raising cubs alone it can mean fewer surviving young. The authors concluded that their results strongly support the kleptoparasitism avoidance explanation, and that hoisting is a key adaptation that lets leopards live alongside high densities of larger competitors.</p></section>
<section class="card"><h2>Does this shape what leopards hunt?</h2>
<p>Possibly. A separate review by Matt Hayward and colleagues, published in the <i>Journal of Zoology</i> in 2006, analysed 33 studies of leopard diet from 13 countries. It found that leopards preferentially prey on species weighing roughly 10 to 40 kg, with a most preferred prey mass of about 25 kg. Impala, bushbuck and common duiker were significantly preferred. The authors noted that leopards favour prey that lives in small herds and dense habitat and poses little risk of injury during capture.</p>
<p>The 2017 study adds a twist. Its authors argued that leopards may pick smaller prey than simple optimal foraging theory would predict, trading the extra meat from a big kill against the higher chance of losing it to hyenas. A 25 kg impala that fits in a tree may be worth more to a leopard than a bigger animal it cannot protect.</p></section>
<section class="card"><h2>Do other big cats do this?</h2>
<p>Tree caching is a leopard speciality. Lions and tigers are much heavier, live in different settings and handle competitors differently: lions defend kills as a group, which is one of the themes in <a href="why-do-lions-live-in-prides.html">why do lions live in prides?</a> Cheetahs, by contrast, often lose kills to lions and hyenas and eat quickly instead. You can compare how the spotted cats differ in <a href="leopard-vs-jaguar-vs-cheetah.html">leopard vs jaguar vs cheetah</a>.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>In Sabi Sand, leopards hoisted 51% of 2,032 recorded kills.</li>
<li>At least 21% of kills were stolen, mostly by spotted hyenas, and kills left on the ground were more likely to be taken.</li>
<li>Leopards hoisted mid sized kills most often and fed longer on hoisted kills.</li>
<li>Females that lost more kills had lower annual reproductive success.</li>
<li>Leopards prefer prey of about 10 to 40 kg, a size they can kill safely and often carry.</li></ul></section>''',
     faq=[("Why do leopards drag their kills into trees?", "Mainly to stop other predators stealing them. A study of 2,032 kills in South Africa found that kills left on the ground were more likely to be stolen, mostly by spotted hyenas, and the authors concluded that hoisting is chiefly a way to avoid theft."),
          ("How often do leopards put kills in trees?", "In the Sabi Sand Game Reserve, leopards hoisted 51% of their kills between 2013 and 2015. They were most likely to hoist kills of an intermediate size."),
          ("What steals food from leopards?", "Mostly spotted hyenas. At least 21% of leopard kills in the Sabi Sand study were stolen, and hyenas took most of them."),
          ("What size prey do leopards prefer?", "A review of 33 diet studies found leopards prefer prey of about 10 to 40 kg, with a most preferred mass of about 25 kg. Impala, bushbuck and common duiker were significantly preferred.")],
     related=[("Leopard facts", "leopard.html"), ("Big cat behavior", "behavior.html"), ("Leopard vs jaguar vs cheetah", "blog/leopard-vs-jaguar-vs-cheetah.html"), ("Why do lions live in prides?", "blog/why-do-lions-live-in-prides.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[BALME2017, HAYWARD2006, CSG["leopard"]])

# ---------------------------------------------------------------- 9 SNOW LEOPARD DIET (13 Oct 2026)
post("what-do-snow-leopards-eat", "What Do Snow Leopards Eat? Diet and Favourite Prey | BigCatWise",
     "Snow leopards mainly eat wild mountain goats and sheep, especially ibex and blue sheep of about 55 kg. What a review of 1,696 scats and a DNA study found.",
     "What do snow leopards eat? Mostly wild goats and sheep heavier than themselves", headline="What do snow leopards eat?",
     published="2026-10-13", modified="2026-10-13",
     lead="Snow leopards mainly eat wild mountain goats and sheep. A review of 25 diet studies covering 1,696 scats from across the species' range found that their main prey are Siberian ibex, blue sheep (bharal), Himalayan tahr, argali and marmots, and that they significantly prefer Siberian ibex and blue sheep weighing about 55 kg, which is heavier than the cat itself. Domestic livestock is also eaten: in one DNA study in Mongolia it turned up in about one in five droppings.",
     body='''<section class="card"><h2>The short answer</h2>
<p>A snow leopard weighs roughly 30 to 50 kg, according to the IUCN SSC Cat Specialist Group, yet its preferred prey weighs more than that. It is a specialist hunter of the large hoofed animals that live on steep mountain slopes, and it tops up its diet with smaller animals and, where herders graze their animals, with livestock.</p>
<div class="tablewrap"><table><thead><tr><th>Prey</th><th>What it is</th><th>How important</th></tr></thead><tbody>
<tr><td>Siberian ibex</td><td>A wild mountain goat of Central Asia</td><td>Main prey and significantly preferred</td></tr>
<tr><td>Blue sheep (bharal)</td><td>A wild sheep of the Himalayas and Tibetan Plateau</td><td>Main prey and significantly preferred</td></tr>
<tr><td>Himalayan tahr</td><td>A wild goat of the southern Himalayas</td><td>Main prey where it occurs</td></tr>
<tr><td>Argali</td><td>The largest wild sheep</td><td>Main prey in parts of the range</td></tr>
<tr><td>Marmots</td><td>Large ground squirrels</td><td>Main small prey</td></tr>
<tr><td>Domestic goats, sheep and other livestock</td><td>Herders' animals grazing in snow leopard habitat</td><td>Regular, and a source of conflict</td></tr>
</tbody></table></div>
<p class="note">Main prey and preferences are from Lyngdoh et al. (2014). See the sources list below.</p></section>
<section class="card"><h2>The range wide review: 1,696 scats</h2>
<p>Salvador Lyngdoh and colleagues, including the prey preference specialist Matt Hayward, pulled together 14 published and 11 unpublished snow leopard diet studies and published the analysis in <i>PLoS ONE</i> in 2014. Between them the studies had analysed 1,696 snow leopard scats (droppings) from across the cat's range. For each prey species the team worked out both how often it appeared and how much meat it supplied, using a standard correction factor that converts the remains found in scats into the weight of prey actually eaten.</p>
<p>Three findings stand out. First, the snow leopard has a narrow, specialised diet: a measure of dietary breadth called Levin's index showed it relies on a small number of prey species. Second, the significantly preferred prey weighed 55 &plusmn; 5 kg, and the preferred weight range was 36 to 76 kg. Third, the diet differs from region to region. The team identified four distinct zones across the range, each with its own mix of mountain landscape and prey, which is why the authors stress that conservation plans need to protect the right prey in the right place.</p></section>
<section class="card"><h2>A DNA study in Mongolia</h2>
<p>Identifying prey from hair and bone in droppings is tricky, and so is being sure a dropping came from a snow leopard and not a fox or a wolf. To get around this, Wasim Shehzad and colleagues used DNA. Working in the Tost Mountains in the South Gobi of Mongolia, they extracted DNA from 81 snow leopard droppings, sequenced a short stretch of a mitochondrial gene, and matched it to prey species. Their results were published in <i>PLoS ONE</i> in 2012.</p>
<p>They found five different prey items in total:</p>
<ul>
<li>Siberian ibex in 70.4% of droppings</li>
<li>Domestic goat in 17.3%</li>
<li>Argali in 8.6%</li>
<li>Large hoofed animals in 98.8% of droppings overall: wild ones in 79% and domestic livestock in 19.7%</li>
</ul>
<p>These figures are frequency of occurrence, the share of droppings that contained each prey, not the share of meat eaten. Even so, they show how heavily this population depends on ibex, and that livestock is a real but smaller part of the diet.</p></section>
<section class="card"><h2>Why such big prey?</h2>
<p>Large wild goats and sheep are the most abundant big animals in the cold, rocky places where snow leopards live, so it makes sense for the cat to specialise on them. Snow leopards usually stalk from above and use the steep terrain to close the distance before a short charge, a style suited to animals that live on cliffs. You can read more about the cat's build in our <a href="../snow-leopard.html#adapt">snow leopard facts</a>.</p>
<p>It is interesting to compare this with the leopard, a different species despite the shared name. A separate review by Hayward and colleagues of 33 leopard diet studies found that leopards prefer prey of about 10 to 40 kg, with a most preferred mass of about 25 kg. The snow leopard, although it is often lighter than a big male leopard, targets prey roughly twice that size. We cover leopard feeding in <a href="why-do-leopards-drag-their-kills-into-trees.html">why do leopards drag their kills into trees?</a></p></section>
<section class="card"><h2>Do snow leopards eat livestock?</h2>
<p>Yes, and it matters for their survival. The IUCN SSC Cat Specialist Group notes that livestock commonly makes up about 15 to 30 percent of the snow leopard's diet, and sometimes far more where wild prey is scarce. The Mongolian DNA study fits that picture, with livestock in 19.7% of droppings. Losses to snow leopards can lead herders to kill the cats in retaliation, which is one of the main threats to the species. That is why many conservation projects focus on predator proof corrals and on keeping wild ibex and blue sheep populations healthy, so the cats have less reason to turn to goats and sheep. Our <a href="../conservation.html">big cat conservation</a> page explains the wider picture.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Snow leopards are diet specialists that mainly hunt wild mountain goats and sheep.</li>
<li>Their main prey are Siberian ibex, blue sheep, Himalayan tahr, argali and marmots.</li>
<li>Preferred prey weighs about 55 kg, within a preferred range of 36 to 76 kg, which is heavier than the cat.</li>
<li>In a DNA study in Mongolia, ibex appeared in 70.4% of droppings and livestock in 19.7%.</li>
<li>Protecting wild prey helps reduce livestock losses and retaliatory killing.</li></ul></section>''',
     faq=[("What do snow leopards eat?", "Mainly wild mountain goats and sheep. A review of 25 diet studies found their main prey are Siberian ibex, blue sheep, Himalayan tahr, argali and marmots, with a significant preference for Siberian ibex and blue sheep."),
          ("What is a snow leopard's favourite prey?", "Siberian ibex and blue sheep (bharal). The 2014 range wide review found snow leopards significantly prefer these two species, and prefer prey weighing about 55 kg."),
          ("Can a snow leopard kill prey bigger than itself?", "Yes. Snow leopards weigh roughly 30 to 50 kg, but their preferred prey weighs 36 to 76 kg, so they regularly take animals heavier than themselves."),
          ("Do snow leopards eat livestock?", "Yes. In a DNA study of 81 snow leopard droppings in Mongolia, domestic livestock appeared in 19.7% of them, and the IUCN Cat Specialist Group says livestock commonly makes up 15 to 30 percent of the diet.")],
     related=[("Snow leopard facts", "snow-leopard.html"), ("Big cat behavior", "behavior.html"), ("Why do leopards drag their kills into trees?", "blog/why-do-leopards-drag-their-kills-into-trees.html"), ("Which big cats can roar?", "blog/which-big-cats-can-roar.html"), ("What do tigers eat?", "blog/what-do-tigers-eat.html"), ("What do lions eat?", "blog/what-do-lions-eat.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[LYNGDOH2014, SHEHZAD2012, HAYWARD2006, CSG["snow"]])

# ---------------------------------------------------------------- 10 JAGUAR WATER HUNTING (14 Oct 2026)
post("do-jaguars-hunt-in-water", "Do Jaguars Hunt in Water? Aquatic Prey Research | BigCatWise",
     "Yes. Jaguars swim and hunt fish, caiman and other aquatic prey. A Pantanal study found fish in 46% of scats and aquatic reptiles in 55%, with mammals only 11%.",
     "Do jaguars hunt in water? Yes, and in some wetlands it reshapes their whole ecology", headline="Do jaguars hunt in water?",
     published="2026-10-14", modified="2026-10-30",
     lead="Yes. Jaguars are strong swimmers and regularly take prey in and beside water, including fish, caiman, turtles and capybaras. In one seasonally flooded reserve in Brazil's Pantanal, a 2022 study found fish in 46% of jaguar scats and aquatic reptiles in 55%, while mammals appeared in only 11%. That aquatic food supply supported the highest jaguar density yet estimated and unusual social behaviour such as cooperative fishing.",
     body='''<section class="card"><h2>The short answer</h2>
<p>Among the six big cats on this site, the jaguar is the one most at home in water. It swims well, crosses rivers and lakes, and often hunts along riverbanks and in flooded wetlands. That is not a side habit. In some places aquatic animals dominate its diet, and that changes how densely jaguars can live and even how social they are. For the species basics, see our <a href="../jaguar.html#water">jaguar facts</a>.</p>
<div class="tablewrap"><table><thead><tr><th>Finding</th><th>Detail</th></tr></thead><tbody>
<tr><td>Fish in jaguar scats (Pantanal study)</td><td>46% of 138 scats</td></tr>
<tr><td>Aquatic reptiles in those scats</td><td>55%</td></tr>
<tr><td>Mammals in those scats</td><td>11%</td></tr>
<tr><td>Jaguar density in that reserve</td><td>12.4 jaguars per 100 km&sup2;</td></tr>
<tr><td>Preferred prey across the jaguar's range</td><td>Capybara and giant anteater</td></tr>
</tbody></table></div>
<p class="note">Scat percentages are frequency of occurrence: the share of droppings that contained each prey type. One dropping can contain more than one type, so the figures can add up to more than 100%. Pantanal figures are from Eriksson et al. (2022); preferred prey from Hayward et al. (2016).</p></section>
<section class="card"><h2>A Pantanal population that lives on aquatic food</h2>
<p>Charlotte Eriksson and colleagues studied jaguars in a seasonally flooded protected area in the Brazilian Pantanal and published the results in <i>Ecology</i> in 2022. They analysed 138 jaguar scats, ran camera traps for 8,065 trap nights, and fitted GPS collars to 13 jaguars.</p>
<p>The diet was unlike the usual picture of a jaguar living mainly on peccaries, deer and other mammals. Fish turned up in 46% of scats and aquatic reptiles in 55%. Mammals appeared in only 11%. The authors describe this as the first jaguar population known to feed extensively on fish and to consume mammals so little. Those aquatic subsidies, energy moving from water into the jaguar's food web, supported an estimated density of 12.4 jaguars per 100 km&sup2;, which they report as the highest jaguar density estimate to date.</p>
<p>They also saw behaviour that is rare for this mostly solitary cat: cooperative fishing, adults of the same sex travelling together, and play between same sex adults. The paper's wider point is that aquatic subsidies, often discussed for omnivores, can reshape the ecology of an obligate carnivore too.</p></section>
<section class="card"><h2>What jaguars prefer across their whole range</h2>
<p>Not every jaguar lives in a flooded wetland. Matt Hayward and colleagues reviewed 25 studies covering 3,214 jaguar kills across the species' range and published the analysis in <i>Frontiers in Ecology and Evolution</i> in 2016.</p>
<p>They found that jaguars significantly preferred capybara and giant anteater, and avoided agoutis, carnivorans, primates, the black eared opossum and tapirs. Prey selection tracked abundance and herd size more than body size alone. Accessible prey weighed about 6 to 60 kg; preferred prey weighed about 45 to 85 kg; and the mean mass of significantly preferred prey was 32 &plusmn; 13 kg, giving a predator to prey body mass ratio of about 1 to 0.53, which is smaller than for many other solitary big cats.</p>
<p>Capybaras are semi aquatic rodents that live near rivers and lakes, so even this range wide preference list has a strong water link. The review also notes that jaguar diets are unusually diverse and include turtles, fish, crocodilians and other aquatic prey, which fits the jaguar's habit of using wet habitats.</p></section>
<section class="card"><h2>How a jaguar kills aquatic and armoured prey</h2>
<p>The IUCN SSC Cat Specialist Group describes the jaguar as the only big cat that regularly kills prey by piercing the skull with its canines. That skull bite, plus a powerful head and robust teeth, suits tough or dangerous prey such as turtles and caiman as well as mammals. Jaguars also break the necks of large prey and kill small prey with a blow to the head. You can read more under <a href="../jaguar.html#bite">jaguar bite and hunting</a>.</p>
<p>This is different from the leopard's tree caching strategy in Africa and Asia. Leopards often hoist kills into trees to stop hyenas stealing them; see <a href="why-do-leopards-drag-their-kills-into-trees.html">why do leopards drag their kills into trees?</a> Jaguars, living where the competitor mix and habitats differ, lean more on water edge ambush and a killing bite built for hard prey.</p></section>
<section class="card"><h2>Where this happens</h2>
<p>Jaguars range from Mexico to northern Argentina and are most often found in wet lowland habitats: rainforest, swamps and seasonally flooded wetlands such as the Pantanal, usually below 1,000 m. The Amazon holds most of the world's jaguars. Wetlands with abundant fish, caiman and capybaras are exactly the places where aquatic hunting pays off. Our <a href="../habitats.html">habitats guide</a> puts the jaguar's wetlands in context with the other big cats.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Jaguars swim well and regularly hunt fish, caiman, turtles, capybaras and other water linked prey.</li>
<li>In one Pantanal study, fish appeared in 46% of scats and aquatic reptiles in 55%, with mammals in only 11%.</li>
<li>That aquatic food supply supported 12.4 jaguars per 100 km&sup2; and unusual social behaviour including cooperative fishing.</li>
<li>Across the range, preferred prey include capybara and giant anteater; preferred prey mass is about 45 to 85 kg.</li>
<li>The jaguar's skull piercing bite suits tough aquatic and armoured prey.</li></ul></section>''',
     faq=[("Do jaguars hunt in water?", "Yes. Jaguars are strong swimmers and regularly take fish, caiman, turtles and other aquatic or semi aquatic prey. In a Pantanal study, fish appeared in 46% of jaguar scats and aquatic reptiles in 55%."),
          ("Do jaguars eat fish?", "Yes. In a seasonally flooded Pantanal reserve, fish turned up in 46% of 138 jaguar scats, the first population described as feeding extensively on fish."),
          ("What is a jaguar's favourite prey?", "Across the range, a review of 3,214 kills found jaguars significantly prefer capybara and giant anteater. Preferred prey weigh about 45 to 85 kg."),
          ("Are jaguars social when they fish?", "Usually jaguars are solitary, but the Pantanal study documented cooperative fishing and other same sex adult interactions where aquatic food was abundant.")],
     related=[("What do jaguars eat?", "blog/what-do-jaguars-eat.html"), ("Jaguar facts", "jaguar.html"), ("Big cat behavior", "behavior.html"), ("Leopard vs jaguar vs cheetah", "blog/leopard-vs-jaguar-vs-cheetah.html"), ("Why do leopards drag their kills into trees?", "blog/why-do-leopards-drag-their-kills-into-trees.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[ERIKSSON2022, HAYWARD2016JAG, CSG["jaguar"], SDZ["jaguar"]])


# ---------------------------------------------------------------- 12 LION MANE (15 Oct 2026)
post("why-do-male-lions-have-manes", "Why Do Male Lions Have Manes? What the Research Shows | BigCatWise",
     "A lion's mane is a signal: darker manes mark healthier, higher testosterone males that females prefer. Research on mane colour, heat costs and maneless lions.",
     "Why do male lions have manes? The mane is a signal, and it has a cost", headline="Why do male lions have manes?",
     published="2026-10-15", modified="2026-10-15",
     lead="Male lions have manes mainly as a signal. Long term research in Tanzania's Serengeti found that a darker mane reflects better nutrition and higher testosterone, that lionesses prefer darker maned males, and that rival males pay attention to mane length, which tracks fighting success. The signal is honest because it is costly: big dark manes make males hotter, and in hot places manes are lighter, shorter or almost absent.",
     body='''<section class="card"><h2>The short answer</h2>
<ul><li><b>Attracting females:</b> lionesses preferred males with darker manes in Serengeti research.</li>
<li><b>Warning rivals:</b> mane length signals fighting success, and other males take notice.</li>
<li><b>Advertising condition:</b> mane darkness reflects nutrition and testosterone, so it is hard to fake.</li>
<li><b>Paying a price:</b> dark, heavy manes raise body surface temperature, which is why manes shrink in hot habitats.</li></ul>
<p>The lion is the only big cat in which adult males and females look so different, and the mane is the reason. For the basics, see our <a href="../lion.html#appearance">lion appearance guide</a>.</p></section>
<section class="card"><h2>What the Serengeti study found</h2>
<p>Peyton West and Craig Packer used data from the long running Serengeti Lion Project in Tanzania and published their results in <i>Science</i> in 2002. They looked at what mane length and mane colour tell other lions, and what a mane costs its owner.</p>
<p>The two features turned out to carry different messages. Mane darkness reflected a male's nutrition and testosterone, and it influenced both female choice and competition between males. Mane length signalled fighting success, but it appeared to matter mainly to other males sizing up a rival, not to females.</p>
<p>Darker maned males did better over a lifetime. The study reported that they had longer reproductive lifespans and higher survival of their offspring. That is a strong reason for a female to choose one, and a strong reason for a rival to think twice before picking a fight.</p></section>
<section class="card"><h2>The cost: a mane is a hot coat</h2>
<p>A thick, dark mane around the head and neck traps heat. West and Packer found that maned males were hotter than females, and that dark maned males had higher surface temperatures, more abnormal sperm and lower food intake during the hottest months of the year.</p>
<p>That cost is what keeps the signal honest. Only a male in good condition can carry a big dark mane without suffering too much from it, so the mane works as a reliable advertisement. The study also found that males had lighter or shorter manes in hotter seasons, hotter years and hotter habitats. Because manes respond to temperature in this way, the authors suggested manes may change as the climate warms.</p></section>
<section class="card"><h2>Maneless lions: the Tsavo puzzle</h2>
<p>Not every adult male lion has a big mane. Roland Kays and Bruce Patterson described a population in Tsavo National Park, Kenya, that is largely maneless, in the <i>Canadian Journal of Zoology</i> in 2002. Adult males there typically had only sparse blond hair forming a crest along the back, a beard, chest tufts or sideburns. The researchers saw no fully maned lions.</p>
<p>These males were normal members of pride life: they were seen mating, hunting, playing with cubs, scent marking and roaring to advertise territory. The researchers had expected Tsavo's dry, prey poor landscape to produce small groups and weaker sexual selection for manes. Female groups were in fact large, averaging 7.4, so that "small groups, small manes" idea did not hold. One difference stood out: each of the five prides they studied had only one adult male, rather than the coalitions of two to four seen elsewhere. Tsavo is also hot and arid, which fits the Serengeti finding that heat pushes manes to be smaller.</p></section>
<section class="card"><h2>When did lions get manes?</h2>
<p>Manes are not as old as lions themselves. In a 2004 review in the <i>Journal of Zoology</i>, Nobuyuki Yamaguchi, Alan Cooper, Lars Werdelin and David Macdonald traced the lion's history from Pliocene east Africa to its spread across Eurasia and the Americas. The first lions were presumed to have been maneless, and maneless forms seem to have persisted in Europe until around 10,000 years ago.</p>
<p>The review suggests the maned form may have appeared about 320,000 to 190,000 years ago and then spread, replacing earlier maneless forms across Africa and western Eurasia. The authors also argue that lions probably became group living before they spread out of Africa. That fits the idea that the mane is tied to social life, where males compete for prides and females choose among them. Read more in <a href="why-do-lions-live-in-prides.html">why do lions live in prides?</a></p></section>
<section class="card"><h2>Do female lions ever have manes?</h2>
<p>Normally no. A mane develops in males as they mature, and the Serengeti work links mane darkness to testosterone. In the wild, adult lionesses have the plain tawny coat without a mane, and young males start with little or none. Manes are one of several visual signals big cats use; see <a href="../behavior.html#communication">how big cats communicate</a> for roars, scent marks and other signals.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>The mane is a signal: darker manes reflect nutrition and testosterone; longer manes reflect fighting success.</li>
<li>Lionesses preferred darker maned males, which had longer breeding lives and better cub survival.</li>
<li>Manes are costly: they make males hotter, and manes are lighter or shorter in hot seasons and habitats.</li>
<li>Some lions, such as many males in Tsavo, Kenya, are almost maneless but still hold prides.</li>
<li>The maned form probably appeared only a few hundred thousand years ago.</li></ul></section>''',
     faq=[("Why do male lions have manes?", "Mainly as a signal. Serengeti research found that mane darkness reflects a male's nutrition and testosterone and attracts females, while mane length signals fighting success to rival males."),
          ("Does a darker mane mean a stronger lion?", "In the Serengeti, darker maned males had longer reproductive lifespans and higher offspring survival, and lionesses preferred them. Darker manes also carried a heat cost."),
          ("Why do some male lions have no mane?", "Many males in Tsavo National Park, Kenya, are largely maneless, with only sparse hair on the back, chin or chest. Hot conditions are linked to smaller manes, and these males still mate, hunt and hold territory."),
          ("Do manes keep lions hot?", "Yes. Maned males were hotter than females, and dark maned males had higher surface temperatures and lower food intake in the hottest months.")],
     related=[("Lion facts", "lion.html"), ("Why do lions live in prides?", "blog/why-do-lions-live-in-prides.html"), ("Big cat behavior", "behavior.html"), ("Which big cats can roar?", "blog/which-big-cats-can-roar.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[WEST2002, KAYS2002, YAMAGUCHI2004, CSG["lion"]])


# ---------------------------------------------------------------- 11 TIGER ENCLOSURE WARNING (13 Oct 2026)
BBC1 = ("BBC News (10 October 2026) Man dies after tiger attack at Yorkshire Wildlife Park", "https://www.bbc.co.uk/news/articles/c6n9r3n7858zo")
BBC2 = ("BBC News (October 2026) Yorkshire Wildlife Park remains closed after fatal tiger attack", "https://www.bbc.co.uk/news/articles/cmgr8221v4x1o")
BBC3 = ("BBC News (October 2026) Yorkshire Wildlife Park fatal tiger attack: what we know so far", "https://www.bbc.com/news/articles/c9146j15gnggo")
IND1 = ("The Independent (October 2026) Man killed was visiting park alone, say police, as investigation launched", "https://www.independent.co.uk/news/uk/home-news/tiger-attack-yorkshire-wildfire-park-zoo-latest-updates-b3065608.html")
CNN1 = ("CNN, Sophie Tanno (10 October 2026) 'Serious incident' at tiger enclosure forces closure of UK wildlife park", "https://www.cnn.com/2026/10/10/uk/serious-incident-tiger-enclosure-uk-park")
NZPT = ("Smithsonian's National Zoo and Conservation Biology Institute: Tiger", "https://www.nationalzoo.si.edu/animals/tiger")
SDZDIET = ("San Diego Zoo Wildlife Alliance Library: Tiger fact sheet, diet and feeding", "https://ielc.libguides.com/sdzg/factsheets/tiger/diet")
WTHP = ("Wild Tiger Health Project: Prey of tigers", "https://wildtigerhealthproject.org/resources-category/prey-of-tigers/")
WWFUK = ("WWF UK: Top 10 facts about tigers", "https://www.wwf.org.uk/learn/fascinating-facts/tigers")
post("never-enter-a-tiger-enclosure", "Never Enter a Tiger Enclosure: Lessons From Yorkshire Wildlife Park | BigCatWise",
     "On 10 October 2026 a man died after entering the tiger enclosure at Yorkshire Wildlife Park. What is known, why zoo barriers matter, and how tigers hunt.",
     "Never cross a zoo barrier: the Yorkshire Wildlife Park tiger death and tiger safety", headline="Never enter a tiger enclosure: lessons from Yorkshire Wildlife Park",
     published="2026-10-13", modified="2026-10-13",
     lead="On Saturday 10 October 2026, a man died after entering the Amur tiger enclosure at Yorkshire Wildlife Park near Doncaster, England, according to South Yorkshire Police as reported by the BBC. Our thoughts are with his family and friends, and with the visitors and staff who saw what happened. This post sets out only what reputable news outlets have reported, and explains, with sources, why the barriers at a tiger enclosure exist and why nobody should ever cross one.",
     body='''<section class="card"><h2>What happened</h2>
<p>South Yorkshire Police said it was called at 13:35 BST to reports of a man entering the tiger enclosure at the park. The tiger attacked him and he died at the scene. Police said the tiger was uninjured, stayed in the enclosure, and there was no wider risk to the public (BBC News, 10 October 2026).</p>
<p>The BBC reported that the man climbed down into the enclosure from the raised visitor walkway. An eyewitness told the BBC she saw him climb onto the barriers and that a woman nearby spoke to him before he went in. The Independent reported witnesses saying he overpowered a woman who tried to stop him, and police said they did not believe he was accompanied by anyone. The man has not been named.</p>
<p>The park said its emergency response procedures were "immediately activated", and the park was evacuated and closed (CNN; BBC News). The park confirmed that the tiger, a five year old Amur tiger called Altai, is safe and will not be euthanised. City of Doncaster Council, the park's licensing authority, has launched a health and safety investigation (BBC News; The Independent). We will not speculate about why the man entered the enclosure; that is for the investigation.</p></section>
<section class="card"><h2>The warning: barriers are there for a reason</h2>
<p>According to the BBC, the park's Land of the Tigers area is a purpose built two acre reserve with a raised walkway and fencing above the section where the tigers roam. That design lets people watch tigers closely while keeping a full physical separation between people and animals. Climbing a barrier, leaning over one, or dropping anything into an enclosure removes that separation. Please:</p>
<ul>
<li>Never climb, sit on or lean over a barrier, fence or railing at an animal enclosure.</li>
<li>Never let children sit on railings or be held over them.</li>
<li>Never enter an enclosure for any reason, including to retrieve a dropped phone, hat or toy. Tell a member of staff instead.</li>
<li>If you see someone trying to get past a barrier, do not follow them. Alert staff or call emergency services straight away.</li>
<li>Follow staff instructions during any evacuation.</li></ul>
<p>If you are struggling and have thoughts of harming yourself, please talk to someone now. In the UK you can call Samaritans free on 116 123; in the US you can call or text 988.</p></section>
<section class="card"><h2>Why tigers are so dangerous at close range</h2>
<p>A tiger in a zoo is still a tiger. It keeps the instincts and body of a wild apex predator.</p>
<p><b>Tigers are ambush hunters.</b> The Smithsonian's National Zoo describes tigers as ambush predators that rely on stealth and strength: they lie in wait, pounce, bring prey to the ground and finish the kill by breaking or biting the neck. The San Diego Zoo Wildlife Alliance's tiger fact sheet lists the three typical elements of a tiger's hunt as concealment, a stalk and a sudden rush.</p>
<p><b>The rush is short and fast.</b> The Wild Tiger Health Project notes that tigers usually stalk to within less than 25 metres of prey before the final rush, relying on overtaking it quickly rather than a long chase. A person inside an enclosure is almost always much closer than that.</p>
<p><b>The bite is built to kill large animals.</b> According to the San Diego fact sheet, tigers kill smaller prey with a bite to the back of the neck and larger prey with a throat bite that cuts off the air supply. The Smithsonian notes that tigers mainly hunt large hoofed animals such as wild boar and deer, and also take buffalo, sloth bears, leopards and even crocodiles.</p>
<p><b>Lying still or crawling does not make you safe.</b> Low, slow or unusual movement in front of a predator is not a reliable signal of "no threat", and once a person is inside the enclosure, nobody outside can safely reach them quickly. Keepers rely on trained procedures, locked doors and separation, never on going in with the animal. You can read more about tiger behaviour on our <a href="../tiger.html">tiger facts</a> page and our <a href="../behavior.html">big cat behaviour</a> guide.</p></section>
<section class="card"><h2>What about wild tigers?</h2>
<p>Wild tigers usually avoid people, and most visitors to tiger reserves will be on guided tours with rules set by the park authority. Follow those rules exactly, stay in vehicles or on marked routes, and never approach, feed or follow a tiger. WWF notes that tigers walk silently on soft toe pads and that their stripes act as camouflage, so a tiger can be close without being seen. Our <a href="how-big-is-a-tigers-territory.html">how big is a tiger's territory?</a> post explains how widely tigers range, and our <a href="../disclaimer.html">disclaimer</a> applies: this is general education, not professional safety advice.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>On 10 October 2026, a man died after entering the tiger enclosure at Yorkshire Wildlife Park; a council health and safety investigation is under way.</li>
<li>The tiger, Altai, was unhurt and will not be euthanised, the park said.</li>
<li>Tigers are stalk and ambush predators that kill large prey with a neck or throat bite.</li>
<li>Never climb, lean over or cross a zoo barrier, for any reason. Call staff instead.</li></ul></section>''',
     faq=[("What happened at Yorkshire Wildlife Park on 10 October 2026?", "A man entered the Amur tiger enclosure from the visitor walkway at about 13:30 BST, was attacked by the tiger and died at the scene, according to South Yorkshire Police as reported by the BBC."),
          ("Will the tiger be put down?", "No. The park said the tiger, Altai, is safe and well and will not be euthanised as a result of the incident (BBC News)."),
          ("What should I do if I drop something into an animal enclosure?", "Leave it and tell a member of staff. Never climb a barrier or enter an enclosure to retrieve anything."),
          ("How do tigers kill their prey?", "Tigers stalk and ambush prey, then kill with a bite to the back of the neck for smaller prey or a suffocating throat bite for larger prey (San Diego Zoo Wildlife Alliance tiger fact sheet).")],
     related=[("Tiger facts", "tiger.html"), ("Big cat behavior", "behavior.html"), ("How big is a tiger's territory?", "blog/how-big-is-a-tigers-territory.html"), ("Why do tigers have stripes?", "blog/why-do-tigers-have-stripes.html"), ("Disclaimer", "disclaimer.html"), ("Blog home", "blog/index.html")],
     sources=[BBC1, BBC2, BBC3, IND1, CNN1, NZPT, SDZDIET, WTHP, WWFUK])


# ---------------------------------------------------------------- 13 CHEETAH OVERHEAT MYTH (16 Oct 2026)
post("do-cheetahs-abandon-hunts-because-they-overheat", "Do Cheetahs Abandon Hunts Because They Overheat? | BigCatWise",
     "No: free-living cheetahs stop chases without overheating. Body temperature averaged 38.4 C at chase end; heat rises more after a kill than during the sprint.",
     "Do cheetahs abandon hunts because they overheat? Direct measurements say no", headline="Do cheetahs abandon hunts because they overheat?",
     published="2026-10-16", modified="2026-10-16",
     lead="No. When researchers measured body temperature in free living cheetahs hunting spontaneously in Namibia, body temperature averaged about 38.4&deg;C at the moment a chase ended, typical of the cats' daily rhythm, and did not reach the 40.5&deg;C ceiling from an old treadmill study. Cheetahs do abandon most hunts, but overheating is not the reason. After a successful kill, temperature rose about twice as much as after a failed chase, which the authors interpret as stress hyperthermia, not exercise heat.",
     body='''<section class="card"><h2>The short answer</h2>
<ul>
<li><b>The myth:</b> cheetahs store so much heat when they sprint that they must quit or risk overheating.</li>
<li><b>Where it came from:</b> a 1973 treadmill study on two hand reared cheetahs that stopped at about 40.5&deg;C rectal temperature.</li>
<li><b>What free living cheetahs showed:</b> body temperature did not rise enough during real hunts to explain quitting; it averaged about 38.4&deg;C when chases ended.</li>
<li><b>After a kill:</b> temperature rose about 1.3&deg;C, roughly twice the rise after an unsuccessful hunt, even when activity was similar.</li>
</ul>
<p>For measured top speeds and how short most sprints are, see <a href="how-fast-is-a-cheetah.html">how fast is a cheetah?</a> and our <a href="../cheetah.html">cheetah facts</a> page.</p></section>
<section class="card"><h2>Where the overheating story started</h2>
<p>In 1973, C. Richard Taylor and V. J. Rowntree published a study in the <i>American Journal of Physiology</i> on heat balance in running cheetahs. They exercised two hand reared cheetahs on a treadmill, measured how heat was produced and lost, and concluded that running cheetahs store metabolic heat. Further exercise soon became thermally impossible, they argued, at a ceiling rectal temperature of about 40.5&deg;C.</p>
<p>That paper was groundbreaking for its time, and textbooks and popular accounts often used it to explain why cheetahs abandon chases and rest so long after a sprint. The problem is that a treadmill does not look like a real hunt. In that study the cats ran at up to about 30 km/h and stopped within about 2 km. Wild cheetahs can sprint much faster over much shorter distances: typically under about 300 m, and rarely more than about 500 m.</p></section>
<section class="card"><h2>What free living cheetahs actually do</h2>
<p>In 2013, Robyn Hetem and colleagues at the University of the Witwatersrand tested the idea directly. They implanted temperature loggers (recording every minute) and activity loggers in free living cheetahs at the AfriCat Foundation rehabilitation camp in central Namibia, then let the cats hunt naturally for months. Four cheetahs yielded usable hunt data (two of six study animals were later killed by a resident leopard).</p>
<p>Key results from Biology Letters:</p>
<ul>
<li>Mean body temperature across the day was about 38.3&deg;C, with a daily range of about 2.3&deg;C.</li>
<li>At the moment intense chase activity ended, body temperature averaged about 38.4&deg;C for successful hunts and about 38.3&deg;C for unsuccessful ones, no different from the cats usual 24 hour mean.</li>
<li>Body temperature seldom reached the 40.5&deg;C treadmill ceiling, and far less often than the cheetahs abandoned hunts.</li>
<li>Even on a chase that came close to the commonly reported maximum distance of about 300 m, temperature did not rise measurably during the sprint itself.</li>
</ul>
<p>After unsuccessful hunts, body temperature rose only about 0.5&deg;C. That is a small fraction of the heat rise you would expect if cheetahs stored most of the metabolic heat from a full speed sprint the way the treadmill model assumed.</p></section>
<section class="card"><h2>Why temperature rises more after a kill</h2>
<p>Hunting still had thermal consequences, but not during the chase. After successful hunts, body temperature rose for about 40 minutes on average and by about 1.3&deg;C, to a peak near 39.2&deg;C. After unsuccessful hunts the rise was only about 0.5&deg;C, to about 38.7&deg;C. Activity during the hunts was similar, so the extra heat was not simply harder running.</p>
<p>The authors ruled out several simple explanations. The rise was not from eating (cheetahs often rest before they start to feed). It was not explained by air temperature or prey mass. And if the 1.3&deg;C rise came only from chase metabolism, the implied oxygen use would be unrealistically high. Their proposal: the post kill rise is <b>stress hyperthermia</b>, linked to high sympathetic nervous system activity. Cheetahs are often described as nervous or highly alert at kills, watching for lions, leopards and hyenas that steal food and kill cubs. Supporting that idea, a lame cheetah that could not run still showed a similar temperature rise after joining a sibling at a kill it had not chased.</p></section>
<section class="card"><h2>So why do cheetahs stop?</h2>
<p>They still abandon most hunts. Reviews and field studies often put overall hunting success under about 40%. Hetem and colleagues conclude the reason is not overheating; the true limits are still being pinned down. A separate 2013 study by Alan Wilson and colleagues, using GPS and motion sensor collars on wild cheetahs in Botswana, showed that hunts demand extreme acceleration, braking and turning, not only top speed, and that most runs never reach flat out speed. The extreme muscle power of a short sprint is a more plausible limit than a thermal ceiling that free living cats rarely approach.</p>
<p>After a chase, cheetahs often pant hard and rest. That recovery window is when lions and spotted hyenas are most dangerous to them. Daytime hunting and short recovery at the carcass are part of how cheetahs try to stay clear of those competitors; see <a href="../behavior.html">big cat behavior</a> and <a href="../cheetah.html#hunting">how cheetahs hunt</a>.</p></section>
<section class="card"><h2>What this does not prove</h2>
<p>The Namibia study measured cheetahs hunting by ambush in fairly dense vegetation. The authors note that open pursuit on hot grassland, or hotter climates, might still produce higher chase temperatures. The result overturns the simple textbook claim that overheating explains abandoned hunts; it does not say cheetahs never get hot.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>The overheating explanation traces mainly to a 1973 treadmill study with a 40.5&deg;C ceiling.</li>
<li>Free living cheetahs ended chases at about 38.4&deg;C, within their normal daily range.</li>
<li>Temperature rose more after a successful kill than after a failed chase, consistent with stress hyperthermia at the carcass.</li>
<li>Cheetahs still fail most hunts; the limit is more likely sprint effort and hunt dynamics than stored heat.</li></ul></section>''',
     faq=[("Do cheetahs abandon hunts because they overheat?", "No. In free living cheetahs in Namibia, body temperature averaged about 38.4&deg;C when chases ended and did not reach the 40.5&deg;C ceiling from a 1973 treadmill study. They abandon hunts for other reasons."),
          ("Where did the cheetah overheating idea come from?", "Mainly from Taylor and Rowntree (1973), who ran two hand reared cheetahs on a treadmill and concluded they stored metabolic heat and hit a thermal limit near 40.5&deg;C."),
          ("Why does cheetah body temperature rise after a kill?", "Hetem et al. (2013) found a rise of about 1.3&deg;C after successful hunts versus about 0.5&deg;C after unsuccessful ones. They propose stress hyperthermia linked to alertness at the kill, not leftover sprint heat."),
          ("How successful are cheetah hunts?", "Field studies cited by Hetem and colleagues put overall success under about 40%. Most chases are abandoned even when prey seems within reach.")],
     related=[("How fast is a cheetah?", "blog/how-fast-is-a-cheetah.html"), ("Cheetah facts", "cheetah.html"), ("Big cat behavior", "behavior.html"), ("Leopard vs jaguar vs cheetah", "blog/leopard-vs-jaguar-vs-cheetah.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[HETEM2013, TAYLOR1973, WILSON, CSG["cheetah"], NZP["cheetah"]])

# ---------------------------------------------------------------- 14 ARE TIGERS NOCTURNAL (18 Oct 2026)
post("are-tigers-nocturnal", "Are Tigers Nocturnal? When Tigers Are Most Active | BigCatWise",
     "Mostly, but not strictly. Wild tigers are most active at night, dawn and dusk, track their prey's schedule, and turn more nocturnal where people are busy by day.",
     "Are tigers nocturnal? When tigers are most active, according to camera trap studies", headline="Are tigers nocturnal?",
     published="2026-10-18", modified="2026-10-18",
     lead="Mostly, but not strictly. Wild tigers do most of their moving and hunting at night and around dawn and dusk, and they are best described as nocturnal to crepuscular rather than strictly nocturnal. Camera trap and radio tracking studies show that a tiger's schedule bends to two things: when its prey is active, and when people are around. In Nepal, tigers shared the very same trails as people and vehicles but became much less active during the day, when human traffic peaked.",
     body='''<section class="card"><h2>The short answer</h2>
<ul>
<li><b>Usual pattern:</b> most activity at night and in the twilight hours of dawn and dusk; much of the hot daytime is spent resting in cover.</li>
<li><b>Not a fixed rule:</b> tigers can and do move and hunt by day, especially where they are undisturbed.</li>
<li><b>Prey sets the clock:</b> in Sumatra, tiger activity overlapped strongly with muntjac and sambar deer, two of its prey species.</li>
<li><b>People push tigers into the night:</b> around Chitwan National Park, Nepal, tigers cut back daytime activity where human activity peaked by day.</li>
</ul>
<p>For the basics on size, range and diet, see our <a href="../tiger.html">tiger facts</a> page and <a href="../tiger.html#hunting">what tigers eat</a>.</p></section>
<section class="card"><h2>How scientists know when tigers are active</h2>
<p>Tigers are rare, wary and live in dense forest, so researchers rarely watch them directly. Two tools do most of the work. <b>Camera traps</b>, automatic cameras triggered by movement, stamp every photo with a time, so thousands of photos add up to a 24 hour activity profile. <b>Radio collars</b> let researchers track how far and when an individual moves. Comparing the activity curves of tigers, their prey and people shows who is active at the same time, a measure called <b>temporal overlap</b>.</p>
<p>The Smithsonian's National Zoo describes Sumatran tigers as hunting primarily at night, using sight and sound to find prey. The field studies below show why that is a tendency rather than a law.</p></section>
<section class="card"><h2>Tigers follow their prey's schedule</h2>
<p>In 2011, Matthew Linkie and Martin Ridout published a study in the <i>Journal of Zoology</i> on the critically endangered Sumatran tiger. They used 126 camera traps, running for a combined 8,984 camera days across four study areas from disturbed lowland forest to primary submontane forest, to compare the daily activity of tigers with five presumed prey species.</p>
<ul>
<li>They described the tiger as <b>crepuscular</b>, most active around dawn and dusk.</li>
<li>Tiger activity overlapped strongly with red muntjac (overlap coefficient about 0.80 on a scale from 0, no overlap, to 1, complete overlap) and with sambar deer (about 0.81).</li>
<li>Overlap with the largest prey available, the mostly nocturnal Malayan tapir, was much lower (about 0.52). The authors suggest tapir is not a principal prey species there, even though foraging theory might predict a big cat would favour the biggest prey.</li>
</ul>
<p>An earlier radio tracking and scat study in Nagarahole, southern India, by K. Ullas Karanth and Melvin Sunquist (2000) reached a similar conclusion from a different angle. Tracking tigers, leopards and dholes between 1986 and 1992, they found that the activity patterns of the predators appeared to be related mainly to the activity of their principal prey, rather than to avoiding one another. They found no temporal separation of predatory activity between tigers and leopards in that forest. For how tigers space themselves across the land, see <a href="how-big-is-a-tigers-territory.html">how big is a tiger's territory?</a></p></section>
<section class="card"><h2>Tigers shift to the night around people</h2>
<p>The clearest evidence of flexibility comes from Nepal. In a 2012 study in the <i>Proceedings of the National Academy of Sciences</i>, Neil Carter and colleagues ran field cameras inside and outside Chitwan National Park in 2010 and 2011. People on foot and vehicles were everywhere in the study area, yet tiger density was also high.</p>
<ul>
<li>Even at the level of individual camera locations, tigers used the same places as people on foot and vehicles in both years.</li>
<li>Tigers offset their activity, becoming much less active during the day, when human activity peaked.</li>
<li>The authors suggest that abundant prey and low levels of poaching also helped tigers and people coexist.</li>
</ul>
<p>This matters for conservation. A common belief is that large carnivores cannot share space with people at fine scales. The Chitwan results suggest tigers can share space if they can share it in time, using the night for the trails people use by day. That flexibility has limits: it depends on enough prey and little poaching.</p></section>
<section class="card"><h2>What this means for tiger watching and safety</h2>
<p>Because activity peaks around dawn and dusk, wildlife safaris in tiger reserves often schedule drives for early morning and late afternoon. The same pattern is a reason people living near tiger forests are advised to be most careful at those hours. Tigers in zoos keep a different routine shaped by feeding times and keepers, so a sleepy zoo tiger at midday says little about wild behaviour. Our <a href="never-enter-a-tiger-enclosure.html">tiger enclosure safety guide</a> covers zoo safety.</p></section>
<section class="card"><h2>What these studies do not prove</h2>
<p>Each study covered particular places and years. Activity can differ with season, habitat, prey community and human pressure, so no single curve describes every tiger. Camera traps also record when tigers pass cameras on trails, which is a good but imperfect stand in for overall activity. For how tigers compare with other big cats in behaviour, see <a href="../behavior.html">big cat behavior</a>.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Wild tigers are mainly nocturnal and crepuscular, not strictly nocturnal.</li>
<li>In Sumatra, tiger activity closely matched muntjac and sambar deer.</li>
<li>In southern India, predator activity tracked principal prey more than avoidance of other predators.</li>
<li>Near Chitwan, Nepal, tigers used the same trails as people but avoided the daytime human peak.</li></ul></section>''',
     faq=[("Are tigers nocturnal?", "Mostly. Wild tigers are most active at night and around dawn and dusk, but they are not strictly nocturnal and can be active by day, especially where people are scarce."),
          ("What time of day are tigers most active?", "Usually around dawn, dusk and at night. A camera trap study of Sumatran tigers described them as crepuscular, with activity closely matching muntjac and sambar deer."),
          ("Do tigers hunt during the day?", "Sometimes. Activity tends to follow the prey's schedule, so tigers may hunt in daylight where prey is active and disturbance is low."),
          ("Why are tigers more nocturnal near people?", "In Nepal's Chitwan region, tigers used the same trails as people and vehicles but were much less active during the day, when human activity peaked (Carter et al. 2012).")],
     related=[("Tiger facts", "tiger.html"), ("How big is a tiger's territory?", "blog/how-big-is-a-tigers-territory.html"), ("Why do tigers have stripes?", "blog/why-do-tigers-have-stripes.html"), ("Big cat behavior", "behavior.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[LINKIE2011, CARTER2012, KARANTH2000, NZP["tiger"], CSG["tiger"]])

# ---------------------------------------------------------------- 15 CAN LEOPARDS LIVE NEAR PEOPLE (19 Oct 2026)
post("can-leopards-live-near-people", "Can Leopards Live Near People? What Studies in India Show | BigCatWise",
     "Yes, to a striking degree. In India leopards live in dense farmland with no wild prey, eat mostly domestic animals, visit homes at night and rarely attack people.",
     "Can leopards live near people? What field studies of leopards in India's farmland and cities show", headline="Can leopards live near people?",
     published="2026-10-19", modified="2026-10-19",
     lead="Yes. In western India, leopards live at high density in farmland with more than 300 people per km&sup2; and almost no wild hoofed prey. They feed mostly on domestic animals, especially dogs, pass within a few metres of houses at night and stay out of sight by day. In that study area, attacks on people were rare. Coexistence is fragile, though: when leopards were trapped and moved away to reduce conflict, attacks on people went up, not down.",
     body='''<section class="card"><h2>The short answer</h2>
<ul>
<li><b>Leopards persist in farmland:</b> a camera trap study in western Maharashtra found about 4.8 adult leopards per 100 km&sup2; in cropland with no wilderness.</li>
<li><b>They live off domestic animals:</b> 87% of prey biomass in leopard scats from the same region came from domestic animals, and 39% from dogs alone.</li>
<li><b>They move by night:</b> GPS collared leopards in villages came close to houses at night but almost never by day.</li>
<li><b>Moving them made things worse:</b> a large translocation programme in Junnar was followed by a rise in attacks on people from about 4 to about 17 a year.</li>
</ul>
<p>For the basics on size, range and status, see our <a href="../leopard.html">leopard facts</a> page.</p></section>
<section class="card"><h2>Leopards in a landscape with no wilderness</h2>
<p>Protected areas cover only about 5% of India's land, so wide ranging carnivores must also use farmland. In a 2013 study in <i>PLoS ONE</i>, Vidya Athreya and colleagues used camera traps and capture recapture analysis to estimate carnivore density in an agricultural landscape of western Maharashtra with more than 300 people per km&sup2;. The area was cropland, devoid of wilderness and of wild herbivore prey.</p>
<p>Leopards occurred at about 4.8 adults per 100 km&sup2; and striped hyaenas at about 5.0 per 100 km&sup2;. The authors write that roughly 10 large carnivores per 100 km&sup2; sharing space with dense human populations in a completely modified landscape had never been reported before. Human attacks by leopards were rare in the study area, even though leopards had been involved in serious conflict, including human deaths, in adjoining areas.</p></section>
<section class="card"><h2>What leopards eat in farmland</h2>
<p>Without deer or antelope, what keeps these leopards alive? A follow up study in <i>Oryx</i> (Athreya et al. 2016) analysed 85 confirmed leopard scats from the croplands of Ahmednagar district. Domestic animals made up 87% of the prey biomass, and domestic dogs alone made up 39%. The only wild prey found were rodents, small Indian civet, bonnet macaque and other primates, mongooses and birds.</p>
<p>Interviews in 77 randomly chosen households showed how much domestic prey was available: about 169 adult cattle, 54 calves, 174 goats, 24 dogs and 61 cats per km&sup2;. Relative to those numbers, dogs and cats were over represented in the diet compared with the more numerous goats and cattle. The researchers calculated that the standing biomass of dogs and cats alone was enough to sustain the high density of carnivores in the area. For leopard diet in wilder places, see <a href="why-do-leopards-drag-their-kills-into-trees.html">why leopards drag kills into trees</a>.</p></section>
<section class="card"><h2>How leopards move among villages</h2>
<p>In 2014, Morten Odden and colleagues fitted GPS collars to five leopards in Maharashtra (four) and Himachal Pradesh (one). Three were released close to where they were caught. These used small home ranges of about 8 km&sup2; (a young male), 11 km&sup2; and 15 km&sup2; (two females). The authors suggest such small ranges mean food from human sources was plentiful, even with wild prey absent.</p>
<ul>
<li>Movement was markedly nocturnal: hourly steps averaged about 339 m at night against about 60 m by day.</li>
<li>Night locations were significantly closer to settlements than day locations.</li>
<li>Leopards in areas with many people visited houses regularly at night, with 20% of locations within 25 m of a house, but this happened in under 1% of daytime locations.</li>
<li>One leopard in a sparsely populated area avoided settlements both day and night.</li>
</ul>
<p>The other two leopards had been moved 52 km before release. They travelled far and in a set direction (the male covered 89 km in a straight line in 37 days) before settling in much larger ranges of about 42 and 65 km&sup2;. Tigers in Nepal show a similar shift towards the night where people are busy by day; see <a href="are-tigers-nocturnal.html">are tigers nocturnal?</a></p></section>
<section class="card"><h2>Why moving "problem" leopards backfired</h2>
<p>A common response to leopards near villages is to trap them and release them in a forest. Athreya and colleagues tested that idea in <i>Conservation Biology</i> (2011). In the year from February 2001, 29 leopards were captured in the rural Junnar region of Maharashtra (4,275 km&sup2;, about 185 people per km&sup2;), where attacks on livestock were common and attacks on people rare. They were released an average of 39.5 km away in nearby forests, and 11 more leopards were brought into the same forests from other districts.</p>
<p>From 1993 to 2001, Junnar averaged about four leopard attacks on people a year. After the translocations began, the average rose to 17. Attacks increased after nearby releases, became more lethal as more leopards came in from other districts, and were most likely where the most outside leopards had been released. The authors conclude the leopards did not stay put and that translocation induced attacks. Suggested reasons include capture stress, travel through unfamiliar land and loss of fear of people in captivity.</p></section>
<section class="card"><h2>Leopards in a megacity</h2>
<p>Leopards also live on the edges of Mumbai, one of the world's largest cities. In a 2018 paper in <i>Frontiers in Ecology and the Environment</i>, Alexander Braczkowski and colleagues argued that by preying on stray dogs, these leopards may reduce dog bites, the risk of rabies and the cost of dog sterilisation. Under one set of assumptions they estimated that leopard presence could save up to 90 human lives a year. That is a modelled estimate, not a count, and the authors stress that living with carnivores involves real trade offs between safety and conservation.</p></section>
<section class="card"><h2>Adaptable does not mean safe from extinction</h2>
<p>It is tempting to conclude that a cat this adaptable is not at risk. A 2016 range wide review in <i>PeerJ</i> by Andrew Jacobson and colleagues, calls that a misconception. Leopards now occupy only 25 to 37% of their historic range since 1750, and only about 17% of the remaining range is protected. Three subspecies, the Amur, Arabian and North Chinese leopards, have each lost as much as 98% of their historic range. For the full threat picture, see <a href="how-many-big-cats-are-left.html">how many big cats are left?</a> and <a href="../conservation.html">big cat conservation</a>.</p></section>
<section class="card"><h2>What these studies do not show</h2>
<p>Most of this evidence comes from a few landscapes in India, where cultural tolerance of wildlife is often high. It does not mean leopards are harmless: they kill livestock and pets, and attacks on people do happen. The GPS study tracked only five animals. The lesson is narrower and more useful: leopards can share land with people, and how people respond to them strongly shapes how safe that sharing is.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Leopards can live at high density in Indian farmland with no wild hoofed prey.</li>
<li>There they eat mainly domestic animals, especially dogs.</li>
<li>They approach homes at night and avoid people by day.</li>
<li>Trapping and moving leopards was followed by more attacks on people, not fewer.</li>
</ul></section>''',
     faq=[("Can leopards live near people?", "Yes. In western Maharashtra, India, leopards lived at about 4.8 adults per 100 km&sup2; in farmland with more than 300 people per km&sup2;, and attacks on people there were rare (Athreya et al. 2013)."),
          ("What do leopards eat near villages?", "Mostly domestic animals. In Ahmednagar district, 87% of prey biomass in leopard scats was domestic animals and 39% was dogs alone (Athreya et al. 2016)."),
          ("Does moving leopards away stop attacks?", "In Junnar, Maharashtra, it did the opposite. After 29 leopards were captured and released elsewhere, attacks on people rose from about four to 17 a year (Athreya et al. 2011)."),
          ("Are there leopards in Mumbai?", "Yes. Leopards live on the edges of Mumbai, and one study estimated that by eating stray dogs they may reduce dog bites and rabies risk (Braczkowski et al. 2018)."),
          ("If leopards are so adaptable, why are they Vulnerable?", "Because they have still lost most of their range. Leopards occupy only 25 to 37% of their historic range, and some subspecies have lost as much as 98% (Jacobson et al. 2016).")],
     related=[("Leopard facts", "leopard.html"), ("Why do leopards drag their kills into trees?", "blog/why-do-leopards-drag-their-kills-into-trees.html"), ("Leopard vs jaguar vs cheetah", "blog/leopard-vs-jaguar-vs-cheetah.html"), ("Are tigers nocturnal?", "blog/are-tigers-nocturnal.html"), ("Big cat conservation", "conservation.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[ATHREYA2013, ATHREYA2016, ODDEN2014, ATHREYA2011, BRACZKOWSKI2018, JACOBSON2016, CSG["leopard"]])

# ---------------------------------------------------------------- 16 CHEETAH CUB SURVIVAL (20 Oct 2026)
post("why-do-so-few-cheetah-cubs-survive", "Why Do So Few Cheetah Cubs Survive? What the Research Shows | BigCatWise",
     "On the Serengeti Plains only about 1 in 20 cheetah cubs reached independence, mostly because lions and hyenas killed them. Elsewhere, survival can be far higher.",
     "Why do so few cheetah cubs survive? Cub mortality, predators and what field studies show", headline="Why do so few cheetah cubs survive?",
     published="2026-10-20", modified="2026-10-20",
     lead="In the best known study, on the Serengeti Plains of Tanzania, a newborn cheetah cub had only about a 4.8% chance of reaching independence. Predators caused nearly three quarters of cub deaths, and lions made most of those kills, with spotted hyenas also taking many cubs once they left the den. But the Serengeti is not the whole story: in the Kgalagadi Transfrontier Park in southern Africa, cub survival was about seven times higher, and lions were not found to be involved in cub deaths.",
     body='''<section class="card"><h2>The short answer in numbers</h2>
<p>Karen Laurenson followed cheetah mothers and their litters on the Serengeti Plains and published the results in the <i>Journal of Zoology</i> in 1994. Her figures are still the ones most often quoted:</p>
<div class="tablewrap"><table><thead><tr><th>Stage</th><th>What happened on the Serengeti Plains</th></tr></thead><tbody>
<tr><td>Birth to about 8 weeks (in the lair)</td><td>About 72% of litters died before the cubs first left the lair</td></tr>
<tr><td>8 weeks to 14 months</td><td>About 83% of the cubs that did emerge died before adolescence</td></tr>
<tr><td>Overall</td><td>A cub's estimated chance of reaching independence at birth: 4.8%</td></tr>
<tr><td>Main cause</td><td>Predation, 73% of all cub deaths; about 78% of those kills were by lions</td></tr>
</tbody></table></div>
<p>Laurenson described this as extremely high compared with other large mammals. For context on how many cubs a mother has to begin with, see the <a href="../cheetah.html#facts">cheetah quick facts</a>.</p></section>
<section class="card"><h2>Inside the lair: the first eight weeks</h2>
<p>Cheetah mothers raise their cubs alone, keeping very young cubs hidden in a lair while they go off to hunt. In Laurenson's study, lions were the main cause of death at this stage. Not every loss was a kill, though. Some cubs starved after their mothers abandoned them, and others died in grass fires or bad weather.</p>
<p>The risk did not end when the cubs came out. The study found that the instantaneous death rate was highest straight after the cubs emerged from the lair, when they began following their mother across open plains.</p></section>
<section class="card"><h2>After the lair: lions and hyenas</h2>
<p>Once cubs were moving with their mother, predation accounted for virtually all of the deaths that followed. At this stage lions and spotted hyenas took roughly the same share of cubs.</p>
<p>Mothers are not passive. Laurenson found that how vigilant a mother was, and how much antipredator behavior she showed, mirrored how vulnerable her cubs were at each age. Whether a mother responded aggressively to a predator also depended on which predator it was. A cheetah weighs far less than a lion, so a mother's options are limited, which helps explain why vigilance matters so much.</p></section>
<section class="card"><h2>Cheetahs work hard to avoid lions and hyenas</h2>
<p>Sarah Durant tested how cheetahs react to the threat of larger carnivores using audio playbacks, published in <i>Behavioral Ecology</i> in 2000. When she played lion or hyena calls near Serengeti cheetahs, they actively moved away, compared with control trials where no sound was played.</p>
<ul>
<li>After hearing competitors, cheetahs were much less likely to hunt, so they made fewer kills.</li>
<li>They moved just as far after lion calls as after hyena calls, but spent more time looking at the loudspeaker and were less likely to make a kill after lion calls. Durant read this as cheetahs seeing lions as the bigger threat.</li>
<li>Males, females and mothers responded alike, which suggested they were reacting mainly to competition rather than to a direct threat to cubs.</li>
</ul>
<p>Avoiding lions therefore has a cost: time spent moving away or watching for danger is time not spent hunting, and a mother with cubs has to feed herself and them. Lions and hyenas also steal cheetah kills, as the <a href="../cheetah.html#hunting">cheetah hunting section</a> explains.</p></section>
<section class="card"><h2>Twenty years of Serengeti cheetahs</h2>
<p>A longer view came from Durant, Marcella Kelly and Tim Caro in 2004, using a 20 year record of individually known cheetahs on the Serengeti Plains. They found that:</p>
<ul>
<li>Recruitment of young was negatively associated with the number of lions, linking the high predation seen in earlier studies to population dynamics.</li>
<li>Recruitment rose with the number of Thomson's gazelles, the cheetah's main prey there, and fell with rainfall.</li>
<li>Recruitment peaked when mothers were around 6 to 7 years old.</li>
<li>Adolescents that stayed in temporary sibling groups survived better than those on their own, particularly males with sisters.</li>
<li>Males had markedly lower survival than females.</li>
</ul></section>
<section class="card"><h2>Is the Serengeti typical?</h2>
<p>Not necessarily. In 2014 Gus and Margie Mills reported on cheetahs in the Kgalagadi Transfrontier Park, which spans South Africa and Botswana. Cub survival there was about seven times higher than on the Serengeti Plains. Predation was still the most common cause of cub death, but lions were not found to be involved.</p>
<p>They also argued that a close look at the Serengeti data does not unequivocally prove that lions dominate as predators of cheetah cubs there, and that very high cub mortality may not be as widespread as is commonly believed. That matters because the Serengeti figures had fed a belief that areas with many large carnivores are poor places to conserve cheetahs.</p>
<p>The fair summary is that cheetah cubs can face extreme losses, especially on open plains with many lions and hyenas, but survival varies a lot between ecosystems.</p></section>
<section class="card"><h2>Why this matters for conservation</h2>
<p>Cheetahs are listed as Vulnerable, and most remaining populations are small. When few cubs survive, a population depends heavily on adult females living long enough to raise several litters. Knowing where and why cubs die helps decide which areas can sustain cheetahs, and the Kgalagadi results suggest that places with lions should not be written off. See <a href="../cheetah.html#status">how many cheetahs are left</a> and <a href="../conservation.html">big cat conservation</a>.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>On the Serengeti Plains, only about 4.8% of cheetah cubs were estimated to reach independence.</li>
<li>Predation caused about 73% of cub deaths there, mostly by lions; hyenas took many cubs after they left the lair.</li>
<li>Cheetahs move away from lion and hyena calls and hunt less afterwards.</li>
<li>In the Kgalagadi, cub survival was about seven times higher and lions were not found to kill cubs.</li>
</ul></section>''',
     faq=[("What percentage of cheetah cubs survive?", "It depends on the place. On the Serengeti Plains, Laurenson (1994) estimated a newborn cub had a 4.8% chance of reaching independence. In the Kgalagadi Transfrontier Park, Mills and Mills (2014) found survival about seven times higher."),
          ("What kills cheetah cubs?", "Mostly predators. On the Serengeti Plains predation caused 73.2% of cub deaths, and 78.2% of those kills were by lions. Spotted hyenas also took many cubs after they left the lair. Some cubs died of starvation after being abandoned, or in grass fires and bad weather (Laurenson 1994)."),
          ("When are cheetah cubs most at risk?", "Very early. About 72% of litters died before leaving the lair at around eight weeks, and the death rate was highest right after cubs emerged (Laurenson 1994)."),
          ("Do lions kill cheetah cubs everywhere?", "No. In the Kgalagadi Transfrontier Park, lions were not found to be involved in cub deaths, and the authors questioned whether lions clearly dominate cub predation even on the Serengeti (Mills and Mills 2014)."),
          ("How do cheetah mothers protect their cubs?", "By hiding young cubs in a lair, staying vigilant, and sometimes confronting predators. Mothers' vigilance matched how vulnerable their cubs were, and whether they responded aggressively depended on the predator species (Laurenson 1994).")],
     related=[("Cheetah facts", "cheetah.html"), ("How fast is a cheetah?", "blog/how-fast-is-a-cheetah.html"), ("Do cheetahs abandon hunts because they overheat?", "blog/do-cheetahs-abandon-hunts-because-they-overheat.html"), ("Why do lions live in prides?", "blog/why-do-lions-live-in-prides.html"), ("How many big cats are left?", "blog/how-many-big-cats-are-left.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[LAURENSON1994, DURANT2000, DURANT2004, MILLS2014, CSG["cheetah"]])

# ---------------------------------------------------------------- 17 SNOW LEOPARD GENETIC DIVERSITY (21 Oct 2026)
post("why-do-snow-leopards-have-low-genetic-diversity", "Why Do Snow Leopards Have Such Low Genetic Diversity? | BigCatWise",
     "Genome studies find snow leopards have the lowest genetic diversity of any big cat, mostly because their population has always been small. Here is what that means.",
     "Why do snow leopards have such low genetic diversity? What genome studies show", headline="Why do snow leopards have such low genetic diversity?",
     published="2026-10-21", modified="2026-10-21",
     lead="Snow leopards have the lowest genetic diversity of any big cat species, according to a 2025 study that sequenced the whole genomes of 41 snow leopards. The main reason appears to be that their population has stayed small for most of their evolutionary history, not simply recent inbreeding. A second 2025 genome study, of 52 wild snow leopards, reached a similar conclusion and also found a silver lining: many of the most harmful mutations seem to have been purged over time.",
     body='''<section class="card"><h2>What "genetic diversity" means</h2>
<p>Genetic diversity is the amount of variation in DNA between individuals of a species. A species with plenty of variation has more raw material to adapt when conditions change, for example a new disease or a warming climate. Species whose populations stay small for a long time tend to lose variation, because chance plays a larger role in which gene versions are passed on.</p>
<p>Until recently snow leopards were the least studied big cat genetically. Katherine Solari and colleagues, writing in <i>PNAS</i> in 2025, noted that a dearth of genetic data was unique to snow leopards among all big cat species. Two large genome studies published in 2025 have now started to fill that gap.</p></section>
<section class="card"><h2>The lowest diversity of any big cat</h2>
<p>Solari's team used whole genome sequencing data for 41 snow leopards, 37 of them newly sequenced. Their headline finding was that snow leopards have the lowest genetic diversity of any big cat species.</p>
<p>The authors also looked at why. Their results pointed to a persistently small population size throughout the snow leopard's evolutionary history, rather than recent inbreeding, as the likely cause. In other words, the low diversity is mostly an old pattern, not just a symptom of recent poaching or habitat loss.</p>
<p>Lin Yang and colleagues, writing in <i>Genome Biology</i> in 2025, sequenced a high quality chromosome level reference genome plus the genomes of 52 wild snow leopards. They likewise found that snow leopards have extremely low genomic diversity, and also higher inbreeding than other species in the order Carnivora.</p></section>
<section class="card"><h2>The silver lining: purged harmful mutations</h2>
<p>Low diversity is not the whole story. Both genome studies found evidence that snow leopards carry relatively few of the most damaging mutations:</p>
<ul>
<li>Solari and colleagues found that snow leopards have significantly less highly deleterious homozygous load (two copies of a seriously harmful variant) than numerous other <i>Panthera</i> species, which suggests effective purging while their population was small.</li>
<li>Yang and colleagues concluded that strong deleterious mutations were effectively purged by historical population bottlenecks and inbreeding, and suggested this may be a vital genetic mechanism behind the species' survival and viability.</li>
</ul>
<p>Purging happens because, in a small population, harmful recessive variants are more often inherited in two copies, exposed and removed by natural selection. That may help explain how snow leopards have persisted for so long with so little variation.</p></section>
<section class="card"><h2>Two populations, north and south</h2>
<p>The genome studies also mapped how snow leopards are split across their huge mountain range:</p>
<ul>
<li>Solari and colleagues found a primary genetic divide between the northern and southern parts of the range around the Dzungarian Basin, and a secondary divide south of Kyrgyzstan around the Taklamakan Desert.</li>
<li>Yang and colleagues found two large lineages, northern and southern, and linked their divergence to the Last Glacial Maximum. They suggested that microclimate differences and large rivers between the western and central Himalayas help keep the two lineages distinct.</li>
<li>In Yang's data the northern lineage had lower diversity and higher inbreeding and genetic load than the southern lineage, consistent with a recent population decline in the north.</li>
</ul>
<p>Earlier work with other markers agrees on the broad picture. Imogene Cancellare and colleagues genotyped 182 snow leopards from across the range (<i>Biodiversity and Conservation</i>, 2024). Their microsatellite data indicated two global genetic populations, while mitochondrial DNA showed little phylogeographic structure and suggested a single refugial origin for all sampled populations, with tentative evidence of a glacial refugium in the Tian Shan, Pamir, Hindu Kush and Karakoram mountains.</p></section>
<section class="card"><h2>A clue to life at high altitude</h2>
<p>Yang's study also found that a gene called <i>EPAS1</i> shows signs of positive selection in the southern lineage, with almost fixed amino acid changes, and that the frequency of this variant increases with elevation. <i>EPAS1</i> is involved in how the body responds to low oxygen, so this is a promising lead on how some snow leopards cope with very high mountains. For the physical adaptations, see <a href="../snow-leopard.html#adapt">how snow leopards are adapted to the cold</a>.</p></section>
<section class="card"><h2>Evidence from the Tibetan Plateau</h2>
<p>Snow leopards on the Tibetan Plateau tell a similar story. Shiqing Wang and colleagues assembled mitochondrial genomes for 136 snow leopards from the plateau (<i>Conservation Genetics</i>, 2025). They found 84 variable sites and 32 distinct haplotypes, 24 of them reported for the first time, and concluded that genetic diversity in this population is low. They also found signs of two distinct subpopulations within the plateau group.</p></section>
<section class="card"><h2>Why this matters for conservation</h2>
<p>Snow leopards are listed as Vulnerable, and threats such as retaliatory killing and poaching continue (see <a href="../snow-leopard.html#status">how many snow leopards are left</a>). Solari and colleagues warned that, without a large population or much standing genetic variation to buffer them, snow leopard persistence may be more tenuous than currently appreciated. Cancellare's team recommended using genetic data to define and protect meaningful conservation units. Keeping populations connected across the northern and southern ranges is part of that, alongside protecting their wild prey (see <a href="what-do-snow-leopards-eat.html">what snow leopards eat</a>) and the wider work described in <a href="../conservation.html">big cat conservation</a>.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Snow leopards have the lowest genetic diversity of any big cat species (Solari et al. 2025).</li>
<li>The likely cause is a persistently small population over their evolutionary history, rather than only recent inbreeding.</li>
<li>Highly harmful mutations appear to have been purged, which may have helped the species persist.</li>
<li>Snow leopards form two main genetic groups, northern and southern, and the northern lineage shows signs of recent decline.</li>
</ul></section>''',
     faq=[("Do snow leopards have low genetic diversity?", "Yes. A 2025 whole genome study of 41 snow leopards found they have the lowest genetic diversity of any big cat species (Solari et al. 2025), and a second study of 52 wild snow leopards also found extremely low genomic diversity (Yang et al. 2025)."),
          ("Why is snow leopard genetic diversity so low?", "Mainly because their population appears to have been small throughout their evolutionary history, rather than only because of recent inbreeding (Solari et al. 2025)."),
          ("Are snow leopards inbred?", "Yang et al. (2025) found higher inbreeding in snow leopards than in other Carnivora species, and higher in the northern lineage than the southern one. Solari et al. (2025) concluded that the low diversity is driven mainly by long-term small population size rather than recent inbreeding."),
          ("How many genetic populations of snow leopards are there?", "Studies point to two main groups, northern and southern. Whole genome data place the main divide around the Dzungarian Basin, with a secondary divide around the Taklamakan Desert (Solari et al. 2025); microsatellite data also indicate two global populations (Cancellare et al. 2024)."),
          ("Is low genetic diversity dangerous for snow leopards?", "It can make them less able to adapt to new threats. Researchers warn their persistence may be more tenuous than appreciated, although highly harmful mutations appear to have been purged over time (Solari et al. 2025; Yang et al. 2025).")],
     related=[("Snow leopard facts", "snow-leopard.html"), ("What do snow leopards eat?", "blog/what-do-snow-leopards-eat.html"), ("Which big cats can roar?", "blog/which-big-cats-can-roar.html"), ("How many big cats are left?", "blog/how-many-big-cats-are-left.html"), ("Big cat conservation", "conservation.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[SOLARI2025, YANG2025, CANCELLARE2024, WANG2024, CSG["snow"]])

post("how-often-do-lion-hunts-succeed", "How Often Do Lion Hunts Succeed? What Field Studies Show | BigCatWise",
     "Most lion hunts fail. In one Namibian study lions made 156 kills from 920 attempts. Here is what raises their odds: teamwork, cover, prey choice and more.",
     "How often do lion hunts succeed? What field studies show", headline="How often do lion hunts succeed?",
     published="2026-10-23", modified="2026-10-23",
     lead="Most lion hunts fail. In a long field study on the plains of Etosha National Park, Namibia, lions made 156 kills from 920 observed attempts to catch prey, which works out at roughly one success in every six tries. Success is not fixed, though. Studies in Namibia, South Africa and Tanzania show that the odds rise with coordinated teamwork, the right prey, good cover and smart choices about where to wait.",
     body='''<section class="card"><h2>The numbers from Etosha</h2>
<p>Philip Stander studied lions on the open, semi arid plains of Etosha and published two papers in 1992. In the first, in the <i>Canadian Journal of Zoology</i>, he described direct observations of 920 attempts to capture prey and 156 kills. Lions there hunted in a regular nocturnal pattern, mostly as coordinated groups, and they rarely scavenged.</p>
<p>Two findings stand out. First, capture success increased with lion group size, and it was also higher during coordinated group hunts. Second, most kills were of fairly small animals: prey under 50 kg made up 73% of observed kills, but only about half of the estimated biomass the lions ate, because the occasional large kill provides so much meat.</p>
<p>Lionesses there took in on average 8.7 kg of food per day in the dry season and 14 kg per day in the wet season. In the lean dry season, coordinated hunting was essential, and lionesses most often formed groups of two, which gave them a higher daily food intake than groups of other sizes.</p></section>
<section class="card"><h2>Wings and centres: lions play positions</h2>
<p>Stander's second 1992 paper, in <i>Behavioral Ecology and Sociobiology</i>, analysed 486 coordinated group hunts by individually identified lionesses. The hunts generally used a formation that a football fan would recognise:</p>
<ul>
<li><b>Wings</b> circled around the prey and frequently started the attack.</li>
<li><b>Centres</b> moved relatively short distances and waited, and they most often made the capture as prey fled from the other lionesses.</li>
</ul>
<p>Each lioness in a pride repeatedly took the same position. Hunts in which most of the lionesses present were in their preferred positions had a high probability of success. The roles were not rigid, however: individuals adjusted depending on who else was hunting and what they did. For how teamwork fits the wider question of why lions live in groups at all, see <a href="why-do-lions-live-in-prides.html">why do lions live in prides?</a></p></section>
<section class="card"><h2>What changes the odds in Kruger</h2>
<p>In South Africa's Kruger National Park, Paul Funston, Gus Mills and Harry Biggs (<i>Journal of Zoology</i>, 2001) used long term continuous observations of hunting lions to test which factors really mattered. Seven variables had significant independent effects on whether a hunt succeeded, and the single most important was the species of prey being hunted. The variables fell into three groups:</p>
<ul>
<li><b>Lion factors:</b> the type of hunt, the wind direction relative to the prey, and how many adults joined in.</li>
<li><b>Prey factors:</b> the prey species and the size of the herd.</li>
<li><b>Environment factors:</b> how bright the moon was, and how tall the grass was.</li>
</ul>
<p>The study also tackled a popular myth. The sex of the lion had no effect on the overall probability of a successful hunt. Group size shaped which prey each sex went after: females mainly selected medium sized animals such as zebra and wildebeest, while males mainly caught buffalo. The authors concluded that the hunting ability of male lions has perhaps been understated in other studies. Our <a href="../lion.html#hunting">lion facts page</a> covers who does the hunting in a pride.</p></section>
<section class="card"><h2>Location beats abundance</h2>
<p>Where a lion waits may matter as much as how it attacks. Grant Hopcraft, Anthony Sinclair and Craig Packer (<i>Journal of Animal Ecology</i>, 2005) used long term radio tracking data from Serengeti lions and mapped where kills and carcasses were found.</p>
<p>Over large areas, lions shifted their ranges to follow the seasonal movements of prey. At a fine scale, within about 100 metres, they fed in places where prey were easy to catch, not where prey were most numerous. Plains lions favoured erosion embankments, the views from large rocky outcrops, and access to water. Woodland lions tended to use erosion embankments and woody vegetation. Resting lions spent more time in areas with good cover, as expected for a predator that waits and ambushes. Habitats like these are described on our <a href="../habitats.html">big cat habitats</a> page.</p></section>
<section class="card"><h2>Picking the right target</h2>
<p>Lions do not chase whatever they see. In the Serengeti, Dennis Scheel (<i>Behavioral Ecology</i>, 1993) found that lions preferred to hunt small groups of prey, groups that were closer than 200 metres, and groups that contained warthogs, wildebeest or zebra. A nearby target means a shorter stalk and a shorter chase, which suits a heavy cat built for a brief burst rather than a long pursuit. Compare the cheetah's very different approach in <a href="how-fast-is-a-cheetah.html">how fast is a cheetah?</a></p></section>
<section class="card"><h2>So what is a typical success rate?</h2>
<p>There is no single number. The roughly one in six figure from Etosha comes from one population, on open plains, where most kills were small prey. Kruger's results show that success swings with prey species, herd size, grass height, moonlight and wind, so a rate measured in one park, season or pride will not transfer neatly to another. Be cautious with any article that quotes one universal percentage for lions.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Most lion hunts fail; in Etosha lions made 156 kills from 920 attempts (Stander 1992).</li>
<li>Larger, coordinated groups caught prey more often, and lionesses often hunt in repeat roles called wings and centres.</li>
<li>In Kruger the prey species was the biggest single factor, alongside hunt type, wind, number of hunters, herd size, moonlight and grass height (Funston et al. 2001).</li>
<li>Male and female lions had similar overall success in Kruger; males mainly took buffalo.</li>
<li>Lions feed where prey is easy to catch, not just where it is abundant (Hopcraft et al. 2005).</li>
</ul></section>''',
     faq=[("How often do lions successfully catch prey?", "It varies a lot. In Etosha National Park, Namibia, lions made 156 kills from 920 observed attempts, roughly one in six (Stander 1992). Success depends on prey species, group size, cover and other conditions."),
          ("Are lions more successful when they hunt in groups?", "In Etosha, capture success increased with lion group size and was higher during coordinated group hunts (Stander 1992)."),
          ("Do lionesses have set roles when hunting?", "Often, yes. In 486 coordinated hunts, lionesses acted as wings that circled prey or centres that waited, and each tended to take the same position. Hunts with most lionesses in their preferred positions had a high probability of success (Stander 1992)."),
          ("Are male lions worse hunters than females?", "Not according to a Kruger National Park study, which found the sex of the lion had no effect on the overall probability of hunting success. Males mainly caught buffalo, while females mainly took zebra and wildebeest (Funston et al. 2001)."),
          ("Where do lions prefer to hunt?", "Serengeti lions fed in places where prey were easy to catch rather than where prey were most abundant, such as erosion embankments, views from rocky outcrops and near water (Hopcraft et al. 2005).")],
     related=[("Lion facts", "lion.html"), ("Why do lions live in prides?", "blog/why-do-lions-live-in-prides.html"), ("Why do male lions have manes?", "blog/why-do-male-lions-have-manes.html"), ("Big cat behavior", "behavior.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[STANDER1992F, STANDER1992B, FUNSTON2001, HOPCRAFT2005, SCHEEL1993, CSG["lion"]])

post("what-do-lions-eat", "What Do Lions Eat? Prey Preferences From 32 Studies | BigCatWise",
     "Lions prefer prey weighing 190 to 550 kg, such as buffalo, wildebeest, zebra, giraffe and gemsbok. Here is what diet research shows, and why size matters.",
     "What do lions eat? Prey preferences from 32 studies", headline="What do lions eat?",
     published="2026-10-25", modified="2026-10-25",
     lead="Lions eat mainly large hoofed mammals. A review of 32 diet studies across the lion's range found that lions prefer prey weighing roughly 190 to 550 kg, with a peak preference around 350 kg, and that gemsbok, buffalo, wildebeest, giraffe and zebra are the species they significantly prefer. They also take smaller animals such as warthogs, and in a few places they even hunt elephants. What a lion actually eats depends on what lives nearby, how hard it is to catch, and how many lions are hunting together.",
     body='''<section class="card"><h2>The big picture: a taste for large prey</h2>
<p>Matt Hayward and Graham Kerley (<i>Journal of Zoology</i>, 2005) pulled together 32 studies of lion diet covering 48 different places or time periods across the species' range. Instead of simply listing what lions ate, they compared each prey species' share of kills with how common that species was in the area. That shows which animals lions seek out and which they pass over.</p>
<p>The results were clear:</p>
<ul>
<li>Lions preferentially hunt species within a weight range of about <b>190 to 550 kg</b>.</li>
<li>The single most preferred prey weight was about <b>350 kg</b>.</li>
<li>The mean weight of the significantly preferred species was <b>290 kg</b>.</li>
<li>Species outside the preferred weight range were generally avoided.</li>
</ul>
<p>For comparison, the same approach applied to leopards found a preferred range of only 10 to 40 kg, with a peak around 25 kg (Hayward and colleagues, 2006). Lions are aiming at prey several times heavier than the solitary leopard usually tackles. See how the two cats differ on our <a href="../compare.html">big cat comparison</a> page.</p></section>
<section class="card"><h2>The lion's favourite prey species</h2>
<div class="tablewrap"><table><thead><tr><th>Prey</th><th>Status in the 2005 review</th></tr></thead><tbody>
<tr><td>Cape buffalo</td><td>Significantly preferred</td></tr>
<tr><td>Blue wildebeest</td><td>Significantly preferred</td></tr>
<tr><td>Plains zebra</td><td>Significantly preferred</td></tr>
<tr><td>Giraffe</td><td>Significantly preferred</td></tr>
<tr><td>Gemsbok (oryx)</td><td>Significantly preferred</td></tr>
<tr><td>Warthog</td><td>Taken in line with availability, despite being small</td></tr>
<tr><td>Roan, sable, eland</td><td>In the right size range, but not significantly preferred</td></tr>
</tbody></table></div>
<p>Why would lions skip roan, sable and eland, which fall in the ideal weight range? The authors pointed to defences: sable carry long, dangerous horns, roan and sable often live at low density, and eland form large herds with high vigilance. Warthogs, by contrast, are below the preferred weight but are still taken about as often as they are encountered, probably because they share lion habitat, are relatively slow to escape, and are less vigilant.</p></section>
<section class="card"><h2>Why lions go for big animals</h2>
<p>When Hayward and Kerley plotted preference against prey body mass, the curve was bell shaped but skewed towards heavier animals. They argued that the skew comes from collective hunting: lions working together can bring down animals that a single lion would struggle with. Field studies support the link between teamwork and prey size. In South Africa's Kruger National Park, Funston, Mills and Biggs (2001) found that female lions mainly selected medium sized prey such as zebra and wildebeest, while males mainly caught buffalo. Read more about cooperation in <a href="why-do-lions-live-in-prides.html">why do lions live in prides?</a></p></section>
<section class="card"><h2>Small kills still matter</h2>
<p>A preference for large prey does not mean lions ignore small animals. On the open plains of Etosha National Park, Namibia, Philip Stander (<i>Canadian Journal of Zoology</i>, 1992) found that prey under 50 kg made up 73% of observed kills, but only about half of the estimated biomass eaten, because one large kill provides so much meat. Lionesses there took in on average 8.7 kg of food per day in the dry season and 14 kg per day in the wet season, and the lions rarely scavenged.</p>
<p>Choice also depends on the moment. In the Serengeti, Dennis Scheel (<i>Behavioral Ecology</i>, 1993) found that lions preferred to hunt small groups of prey, groups closer than 200 metres, and groups containing warthogs, wildebeest or zebra. Our article on <a href="how-often-do-lion-hunts-succeed.html">how often lion hunts succeed</a> explains how these choices affect the odds.</p></section>
<section class="card"><h2>Do lions hunt elephants?</h2>
<p>In a few places, yes. Researchers have documented lions hunting elephants in Botswana's Chobe National Park (Joubert, <i>African Journal of Ecology</i>, 2006), and Power and Shem Compion (<i>African Zoology</i>, 2009) studied lion predation on elephants in the Savuti area of the same park. These records come from specific areas. Elephants sit far above the preferred weight range found in the continent wide review, so they should not be thought of as typical lion prey.</p></section>
<section class="card"><h2>Local menus differ</h2>
<p>Because the 2005 review measured preference against what was locally available, it shows lions choosing among the animals around them rather than following one fixed menu, and each population works with the prey its area offers. Where they hunt also matters: Serengeti lions fed in spots where prey were easy to catch, not necessarily where prey were most abundant (Hopcraft, Sinclair and Packer, 2005). Learn about the landscapes lions use on our <a href="../habitats.html">habitats</a> page and the species overview on our <a href="../lion.html">lion facts</a> page.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Lions prefer prey weighing about 190 to 550 kg, with a peak around 350 kg (Hayward and Kerley 2005).</li>
<li>Buffalo, wildebeest, zebra, giraffe and gemsbok are significantly preferred; warthogs are taken in line with availability.</li>
<li>Well defended or scarce species, such as sable and roan, are avoided even when they are the right size.</li>
<li>Small prey can make up most kills but supply only about half the food (Stander 1992).</li>
<li>Lions in parts of Botswana's Chobe National Park have been documented hunting elephants.</li>
</ul></section>''',
     faq=[("What is a lion's favourite food?", "Across 32 diet studies, lions significantly preferred gemsbok, buffalo, wildebeest, giraffe and zebra, and favoured prey weighing about 190 to 550 kg, with a peak around 350 kg (Hayward and Kerley 2005)."),
          ("Do lions eat small animals?", "Yes. In Etosha National Park, prey under 50 kg made up 73% of observed lion kills, though only about half of the estimated biomass eaten (Stander 1992). Warthogs are taken roughly in line with how common they are."),
          ("How much does a lion eat per day?", "In Etosha, lionesses took in on average 8.7 kg of food per day in the dry season and 14 kg per day in the wet season (Stander 1992)."),
          ("Do lions hunt elephants?", "Rarely, and only in a few places. Lions have been documented hunting elephants in Botswana's Chobe National Park, including the Savuti area (Joubert 2006; Power and Shem Compion 2009)."),
          ("Why don't lions hunt sable or eland more often?", "These antelope fall in the lion's preferred weight range, but sable have dangerous horns, sable and roan often occur at low density, and eland live in large, vigilant herds, so they are not significantly preferred (Hayward and Kerley 2005).")],
     related=[("Lion facts", "lion.html"), ("How often do lion hunts succeed?", "blog/how-often-do-lion-hunts-succeed.html"), ("Why do lions live in prides?", "blog/why-do-lions-live-in-prides.html"), ("What do snow leopards eat?", "blog/what-do-snow-leopards-eat.html"), ("What do tigers eat?", "blog/what-do-tigers-eat.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[HAYWARD2005, HAYWARD2006, STANDER1992F, FUNSTON2001, SCHEEL1993, JOUBERT2006, POWER2009, HOPCRAFT2005, CSG["lion"]])

# ---------------------------------------------------------------- 20 CHEETAHS, LIONS AND HYENAS (26 Oct 2026)
post("how-do-cheetahs-live-alongside-lions-and-hyenas", "Do Lions Kill Cheetahs? How Cheetahs Live With Lions | BigCatWise",
     "Lions and hyenas steal cheetah kills and kill cubs, yet cheetahs persist beside them. Field studies show how they avoid, eat fast and keep watch.",
     "How do cheetahs live alongside lions and hyenas? What Serengeti research shows", headline="How do cheetahs live alongside lions and hyenas?",
     published="2026-10-26", modified="2026-10-26",
     lead="Cheetahs survive alongside lions and spotted hyenas mainly by avoiding them, not by fighting them. Lions and hyenas often steal cheetah kills and kill cheetah cubs, and sometimes adults, so cheetahs move away from these larger carnivores, use places and moments where they are less likely to meet them, and change how they behave at a kill: cheetahs without cubs eat fast, while mothers keep watch. Long term studies in the Serengeti show that these tactics work well enough that cheetah numbers stayed roughly stable even while the lion population nearly tripled.",
     body='''<section class="card"><h2>Why lions and hyenas are a problem for cheetahs</h2>
<p>Cheetahs are built for speed, not for fighting. In most large carnivore communities the cheetah's main competitors for food, lions and spotted hyenas, are also its main predators. J. S. Hunter, Sarah Durant and Tim Caro (<i>Behavioral Ecology and Sociobiology</i>, 2007) put it plainly: cheetahs are frequent victims of kleptoparasitism, which means having a kill stolen, and their cubs, and sometimes adults, are killed by lions or spotted hyenas.</p>
<p>In an earlier study of Serengeti carnivores, Durant (<i>Journal of Animal Ecology</i>, 1998) described cheetahs as having low competitive ability compared with hyenas and lions and argued that "cheetahs always lose in direct competition". The question is how they persist at all. For the basic biology behind the cheetah's build, see our <a href="../cheetah.html">cheetah facts</a> page.</p></section>
<section class="card"><h2>Tactic 1: keep your distance</h2>
<p>Durant's 1998 study used four years of distribution data from Serengeti National Park, Tanzania. It found that:</p>
<ul>
<li>Cheetahs were more strongly associated with each other than with lions or hyenas, and used areas with low density prey.</li>
<li>They avoided lions and hyenas locally in both space and time.</li>
<li>This avoidance was flexible: it was strongest when cheetahs were hunting or eating, the moments when they risked losing food or a close encounter.</li>
<li>Mothers with young cubs, whose range is restricted, came into contact with lions more often than free ranging cheetahs.</li>
</ul>
<p>Durant called the places with few lions and hyenas "competition refuges" and argued that the cheetah's mobility is the key to its continued coexistence with these predators. A follow up experiment, in which recorded lion and hyena calls were played to wild cheetahs, found that cheetahs moved away and were much less likely to hunt afterwards (Durant, <i>Behavioral Ecology</i>, 2000). We cover that experiment in more detail in <a href="why-do-so-few-cheetah-cubs-survive.html">why do so few cheetah cubs survive?</a></p></section>
<section class="card"><h2>Tactic 2: be careful at the kill</h2>
<p>A kill is the riskiest place for a cheetah. Between 1980 and 2002, Hunter and colleagues observed 639 kills made by cheetahs in the Serengeti. Many were visited by scavengers, from relatively harmless vultures and jackals to dangerous spotted hyenas and lions. The team looked at whether cheetahs hid carcasses, how vigilant they were, and how long they stayed after finishing eating.</p>
<div class="tablewrap"><table><thead><tr><th>Cheetah group</th><th>What their behavior at kills suggested</th></tr></thead><tbody>
<tr><td>Single females</td><td>No clear sign that they were trying to avoid being killed themselves</td></tr>
<tr><td>Males, often in groups</td><td>Behavior in line with avoiding being killed</td></tr>
<tr><td>Mothers with cubs</td><td>Behavior strongly shaped by the risk of their cubs being killed</td></tr>
</tbody></table></div>
<p>The authors concluded that cheetahs use several behavioral counterstrategies to avoid being killed, or having their cubs killed, by other predators.</p></section>
<section class="card"><h2>Tactic 3: eat fast, or keep watch</h2>
<p>Anne Hilborn and colleagues (<i>Behavioral Ecology and Sociobiology</i>, 2018) went further, using 35 years of observations covering more than 400 hunts by 159 individual cheetahs in Serengeti National Park. They found two different strategies:</p>
<ul>
<li><b>Males and single females</b>, whose main threat is having their kill stolen, were less vigilant and ate quickly, which shortened the time they spent handling the carcass.</li>
<li><b>Mothers with cubs</b> did the opposite. They prioritised vigilance over eating speed and spent longer at the kill. That watchfulness helps protect cubs from lions and spotted hyenas while giving the cubs time to feed.</li>
</ul>
<p>In other words, a cheetah adjusts its feeding behavior to the kind of danger it faces. How hunting itself works is covered in <a href="how-fast-is-a-cheetah.html">how fast is a cheetah?</a> and <a href="do-cheetahs-abandon-hunts-because-they-overheat.html">do cheetahs abandon hunts because they overheat?</a></p></section>
<section class="card"><h2>Do lions keep cheetah numbers down?</h2>
<p>It is often assumed that wherever lions are common, cheetahs cannot do well. Swanson and colleagues (<i>Journal of Animal Ecology</i>, 2014) tested that idea with 30 years of Serengeti population data and six years of radio tracking. Their findings:</p>
<ul>
<li>The Serengeti lion population nearly tripled between 1966 and 1998.</li>
<li>Over the same period, African wild dogs declined and then disappeared from the study area, but cheetah numbers stayed largely unchanged.</li>
<li>Cheetahs mostly used areas of <i>high</i> lion density, rather than being pushed out of them.</li>
<li>Data from fenced reserves in southern Africa showed a similar contrast between wild dogs and cheetahs.</li>
</ul>
<p>The authors said their results challenge the widespread perception that lions undermine cheetah conservation, and pointed to fine scale avoidance as the likely way cheetahs reduce the impact of lions. A separate cub study in the Kgalagadi Transfrontier Park also questioned how much lions limit cheetahs (Mills and Mills, <i>Journal of Zoology</i>, 2014).</p></section>
<section class="card"><h2>Avoidance still has a cost</h2>
<p>Living beside lions is not free. Vanak and colleagues (<i>Ecology</i>, 2013) tracked the fine scale movements of almost every lion, leopard, cheetah and African wild dog in a closed (fenced) study system. Lions moved largely where they liked, anchoring themselves in prey rich areas. Leopards and cheetahs overlapped with lion home ranges but reduced their risk through fine scale avoidance and restricted foraging.</p>
<p>The cost of this competition was most obvious for cheetahs, especially in the wet season, when they avoided areas with energetically rewarding large prey (wildebeest) if those areas overlapped heavily with where lions were active. So the cheetah's strategy works, but it means giving up some good hunting. See how all six big cats compare on our <a href="../compare.html">comparison page</a> and read more about big cat <a href="../behavior.html">behavior</a>.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Lions and spotted hyenas steal cheetah kills and kill cheetah cubs, and sometimes adults (Hunter et al. 2007).</li>
<li>Cheetahs avoid them in space and time, most strongly while hunting or eating (Durant 1998).</li>
<li>At kills, cheetahs without cubs eat fast; mothers stay vigilant to protect cubs (Hilborn et al. 2018).</li>
<li>Serengeti cheetah numbers stayed largely stable while lions nearly tripled (Swanson et al. 2014).</li>
<li>Avoidance has a price: cheetahs may give up prey rich areas that lions use heavily (Vanak et al. 2013).</li>
</ul></section>''',
     faq=[("Do lions kill cheetahs?", "Yes. Lions and spotted hyenas kill cheetah cubs and sometimes adult cheetahs, and they often steal cheetah kills. In the Serengeti, cheetahs' behavior at kills reflects these risks (Hunter, Durant and Caro 2007)."),
          ("How do cheetahs avoid lions?", "Mainly by keeping their distance. Serengeti cheetahs avoided lions and hyenas in both space and time, most strongly when hunting or eating, and moved away when lion or hyena calls were played to them (Durant 1998; Durant 2000)."),
          ("Why do cheetahs eat so quickly?", "To reduce the chance of losing their kill. Male cheetahs and single females, whose main threat is kleptoparasitism, were less vigilant and ate quickly, shortening their time at the carcass (Hilborn et al. 2018)."),
          ("Do lions reduce cheetah populations?", "Not necessarily. In the Serengeti the lion population nearly tripled between 1966 and 1998 while cheetah numbers stayed largely unchanged, and cheetahs mostly used areas of high lion density (Swanson et al. 2014)."),
          ("Do cheetahs and lions share the same areas?", "Often, yes. In a closed (fenced) study system, cheetahs and leopards overlapped with lion home ranges but avoided lions at a fine scale, at the cost of sometimes avoiding prey rich areas (Vanak et al. 2013).")],
     related=[("Cheetah facts", "cheetah.html"), ("Why do so few cheetah cubs survive?", "blog/why-do-so-few-cheetah-cubs-survive.html"), ("How fast is a cheetah?", "blog/how-fast-is-a-cheetah.html"), ("Why do leopards drag their kills into trees?", "blog/why-do-leopards-drag-their-kills-into-trees.html"), ("Lion facts", "lion.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[DURANT1998, DURANT2000, HUNTER2007, HILBORN2018, SWANSON2014, VANAK2013, MILLS2014, CSG["cheetah"]])


# ---------------------------------------------------------------- 21 INFANTICIDE (27 Oct 2026)
post("why-do-male-lions-kill-cubs", "Why Do Male Lions Kill Cubs? Lion & Leopard Infanticide | BigCatWise",
     "New male lions and leopards often kill cubs fathered by rivals. Field studies explain why it pays them, and how mothers fight back.",
     "Why do male lions kill cubs? What the research on lion and leopard infanticide shows", headline="Why do male lions kill cubs?",
     published="2026-10-27", modified="2026-10-27",
     lead="Male lions kill cubs because it speeds up their own chance to breed. When a new coalition of males takes over a pride, the cubs already there were fathered by the males they replaced. Killing those cubs ends the mothers' nursing, so the females come back into breeding condition sooner and the newcomers can sire cubs of their own before they too are pushed out. Scientists call this sexually selected infanticide. It is not unique to lions: in a long term study of solitary leopards in South Africa, killings by males accounted for almost half of cub deaths with a known cause.",
     body='''<section class="card"><h2>What happens when new males take over a pride</h2>
<p>A lion pride is built around related females and their cubs, while adult males hold the pride as a coalition for a limited time (see <a href="why-do-lions-live-in-prides.html">why do lions live in prides?</a>). Sooner or later a rival coalition arrives and drives the resident males out.</p>
<p>Craig Packer and Anne Pusey studied what follows in Tanzania's Serengeti and Ngorongoro Crater lions (<i>The American Naturalist</i>, 1983). They reported that a male replacement in a pride results in considerable cub mortality, even though mothers try to defend their cubs or avoid the new males. Because the newcomers are unrelated to those cubs, removing them costs the males nothing genetically and clears the way for their own offspring.</p></section>
<section class="card"><h2>Why killing cubs pays off for males</h2>
<p>The logic of sexually selected infanticide is about time. A female lion with dependent cubs is not ready to breed again for a long period. A male coalition, by contrast, may hold a pride for only a few years. If the new males waited for the existing cubs to grow up, much of their tenure would pass before they fathered any young.</p>
<p>Packer and Pusey argued that females need protection from male harassment of their cubs for more than two years to rear them successfully, and that only large male coalitions tend to stay in a pride that long. Their simulation of female reproduction after takeovers (<i>Animal Behaviour</i>, 1983) produced levels of breeding synchrony similar to those seen in wild prides, which fits the observation that females in a pride often have cubs at about the same time after new males arrive.</p></section>
<section class="card"><h2>How lionesses fight back</h2>
<p>Lionesses are not passive. Packer and Pusey (1983) described several responses to incoming males:</p>
<ul>
<li><b>Defending cubs</b> directly against the new males.</li>
<li><b>Avoiding the new males</b>, for example by moving away with their cubs.</li>
<li><b>Low fertility after a takeover.</b> Females that stay and mate with the new males show low fertility in the first few months.</li>
<li><b>More sexual activity, not less.</b> In the same period, females initiate more matings and seek more partners.</li>
</ul>
<p>The authors suggested these last two traits work together. A burst of mating with little chance of conception encourages competition between male coalitions, and the result is that larger coalitions eventually become resident. Because large coalitions hold prides longer, a female may gain in lifetime reproductive success by accepting a short infertile phase in return for males who can protect her next litter. Lionesses also raise cubs together in a creche, one of the ideas covered in our <a href="../behavior.html">big cat behavior</a> guide.</p></section>
<section class="card"><h2>Do leopards kill cubs too?</h2>
<p>Yes, and at a striking rate. Leopards live alone, so infanticide was long thought to matter less in solitary cats. Guy Balme and Luke Hunter tested that idea with years of observations of individually known leopards in the Sabi Sand Game Reserve, South Africa (<i>Animal Behaviour</i>, 2013). They found that:</p>
<ul>
<li>Rates of infanticide were among the highest recorded for mammalian carnivores, accounting for almost half of juvenile mortality and nearly a third of all offspring.</li>
<li>Infanticidal males were typically unrelated to their victims.</li>
<li>The death of unweaned cubs shortened the time until the mother gave birth again, and the killers increased their chances of mating with her and siring her next litter.</li>
<li>Killers usually ate their victims, but the authors judged this a minor added benefit rather than the main driver.</li>
<li>Female leopards appear to have developed many strategies to counter the risk.</li>
</ul>
<p>The authors concluded that infanticide in leopards is mainly an adaptive behavior that brings reproductive benefits to the males that commit it, and a key factor shaping how leopards use space. For more on the species, see our <a href="../leopard.html">leopard facts</a> page.</p></section>
<section class="card"><h2>Do female big cats kill cubs?</h2>
<p>Rarely. A later note from the same leopard study (le Roex, Bartlet, Hunter and Balme, <i>Ecology</i>, 2023) recorded only three cases of a female leopard killing another female's cub in the reserve, compared with 63 observed incidents of male infanticide since 2002. All three cases were between unrelated animals, the killer was an older female who was pregnant or had a dependent cub, and the dead cubs were not eaten. The authors linked these rare events to defending breeding space rather than to gaining mates.</p></section>
<section class="card"><h2>Why infanticide matters for conservation</h2>
<p>Because takeovers trigger cub deaths, anything that removes resident males too often can ripple through a population. Karyl Whitman and colleagues (<i>Nature</i>, 2004) built a model using 40 years of lion data from northern Tanzania and confirmed that infanticide increases the risk of population extinction when trophy hunting causes frequent male replacements. They found that hunting could be sustained by taking only males above a minimum age threshold, which gives males time to raise their cubs first. Balme and Hunter (2013) made a similar point for leopards: managers should account for infanticide when activities artificially raise the turnover of adult males. Read more on our <a href="../conservation.html">conservation</a> page and in <a href="why-do-so-few-cheetah-cubs-survive.html">why do so few cheetah cubs survive?</a></p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Pride takeovers by new male lions cause considerable cub mortality (Packer and Pusey 1983).</li>
<li>Killing a rival's cubs lets the new males breed sooner during their limited tenure.</li>
<li>Lionesses defend or hide cubs, and a short infertile, highly sexual phase after takeovers appears to favour larger, longer staying coalitions.</li>
<li>In Sabi Sand leopards, infanticide caused almost half of juvenile deaths and nearly a third of all cubs died this way (Balme and Hunter 2013).</li>
<li>Female infanticide is rare: three cases against 63 male incidents in the same leopard population (le Roex et al. 2023).</li>
<li>Hunting only older males reduces the population risk that infanticide creates (Whitman et al. 2004).</li>
</ul></section>''',
     faq=[("Why do male lions kill cubs?", "When new males take over a pride, the existing cubs were fathered by the males they replaced. Killing them ends nursing, so mothers can breed again sooner and the newcomers can sire their own cubs during a limited tenure (Packer and Pusey 1983)."),
          ("Do lionesses try to protect their cubs from new males?", "Yes. Mothers defend their cubs or avoid the incoming males, although takeovers still cause considerable cub mortality (Packer and Pusey 1983)."),
          ("Do leopards kill cubs?", "Yes. In the Sabi Sand Game Reserve, infanticide by males accounted for almost half of leopard cub deaths and nearly a third of all offspring, and the killers were usually unrelated to their victims (Balme and Hunter 2013)."),
          ("Do female leopards kill cubs?", "Very rarely. Only three cases were recorded in the Sabi Sand study area, compared with 63 observed male infanticide incidents since 2002 (le Roex et al. 2023)."),
          ("Does trophy hunting affect infanticide in lions?", "It can. Modelling based on 40 years of Tanzanian lion data found that frequent male replacements raise extinction risk through infanticide, but hunting only males above a minimum age could be sustainable (Whitman et al. 2004).")],
     related=[("Lion facts", "lion.html"), ("Leopard facts", "leopard.html"), ("Why do lions live in prides?", "blog/why-do-lions-live-in-prides.html"), ("Why do male lions have manes?", "blog/why-do-male-lions-have-manes.html"), ("Why do so few cheetah cubs survive?", "blog/why-do-so-few-cheetah-cubs-survive.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[PACKER1983AN, PACKER1983AB, BALME2013, LEROEX2023, WHITMAN2004, CSG["lion"], CSG["leopard"]])


post("what-do-tigers-eat", "What Do Tigers Eat? Prey Preferences and How Often They Kill | BigCatWise",
     "Tigers prefer large prey of 60 to 250 kg, especially wild boar and sambar deer. What diet studies from India, Nepal and Russia show about how often tigers kill.",
     "What do tigers eat? What the research on tiger diet and prey shows", headline="What do tigers eat?",
     published="2026-10-28", modified="2026-10-28",
     lead="Tigers eat mainly large hoofed mammals, especially deer, wild pigs and wild cattle. A review of 3,187 kills and scats covering 32 prey species found that tigers most prefer wild boar and sambar deer, and favour prey weighing about 60 to 250 kg (Hayward and colleagues, 2012). Where very large prey is common, tigers take even bigger animals such as gaur. They do not eat every day: GPS collared Amur tigers in Russia made a kill about once every 6.5 days and ate an estimated 8.9 kg of meat a day on average.",
     body='''<section class="card"><h2>Which animals do tigers prefer?</h2>
<p>Matt Hayward, Wlodzimierz Jedrzejewski and Bogumila Jedrzejewska pulled together published studies of tiger diet and prey availability across the species' range (<i>Journal of Zoology</i>, 2012). Rather than simply counting what tigers ate, they compared each prey species' share of the diet with how common it was, using a measure called Jacobs' electivity index. That separates true preference from animals that are eaten simply because they are everywhere.</p>
<p>Across 3,187 kills or scats of 32 prey species, two animals stood out as significantly preferred:</p>
<ul>
<li><b>Wild boar</b> (wild pig)</li>
<li><b>Sambar deer</b>, a large forest deer of South and Southeast Asia</li>
</ul>
<p>Red deer and barasingha (swamp deer) also looked likely to be preferred, but the authors noted that a larger sample would be needed to confirm it. Other common prey in tiger studies includes chital (spotted deer), gaur, hog deer and muntjac, which appear throughout the regional studies below.</p></section>
<section class="card"><h2>Why size matters most</h2>
<p>The single factor that explained tiger preferences in the 2012 review was prey body mass. Species weighing roughly 60 to 250 kg were preferred. That works out to a predator to preferred prey weight ratio of about 1:1, meaning tigers prefer animals around their own size, which the authors found is similar to other solitary cats. Lions, which hunt in groups, prefer heavier prey still; see <a href="what-do-lions-eat.html">what do lions eat?</a></p>
<p>Kota Ullas Karanth and Mel Sunquist found the same pull towards big prey in Nagarahole, southern India, where they studied tigers, leopards and dholes (wild dogs) between 1986 and 1990 (<i>Journal of Animal Ecology</i>, 1995). There, with a rich mix of large mammals at about 91 animals per square kilometre:</p>
<ul>
<li>Gaur, a massive wild ox, was preferred by tigers.</li>
<li>Tigers selected prey weighing more than 176 kg, while leopards and dholes focused on prey of 30 to 175 kg.</li>
<li>The average weight of the main prey killed was 91.5 kg for tigers, compared with 37.6 kg for leopards and 43.4 kg for dholes.</li>
<li>Tigers were biased towards adult males of chital, sambar and wild pig, and towards young gaur rather than full grown adults.</li>
</ul>
<p>The authors suggested that when large carnivores have a choice, they kill larger prey, and that this size split may help tigers, leopards and dholes live side by side. For a closer look at the leopard side of the story, see our <a href="../leopard.html">leopard facts</a>.</p></section>
<section class="card"><h2>What tigers eat when big prey is scarce</h2>
<p>Preference is not the same as what ends up on the menu. In the Karnali floodplain of Bardia National Park, Nepal, Ole Gunnar Stoen and Per Wegge studied tiger diet in the dry season from 1990 to 1994 (<i>Mammalia</i>, 1996). Three medium sized species, chital, wild boar and hog deer, made up more than 90% of the biomass tigers killed. Larger animals that might seem ideal for a tiger, such as nilgai and barasingha, were not eaten preferentially, probably because they were scarce. Even among the medium sized prey, tigers were selective: wild boar was preferred and muntjac was under-represented in the diet.</p>
<p>The same study estimated that tigers removed only about 3.1% of the available hoofed mammal biomass, a low figure compared with other studies, and found leopards pushed to the edges of the park.</p></section>
<section class="card"><h2>How often do tigers kill, and how much do they eat?</h2>
<p>Amur tigers in the Russian Far East live at the northern edge of the species' range and with the lowest prey densities of any tiger population. Clayton Miller and colleagues fitted GPS collars to tigers there between 2009 and 2012 and visited 380 clusters of locations where tigers had lingered, finding 111 kill sites (<i>Journal of Mammalogy</i>, 2013). Using a model built from those visits, they estimated that the tigers:</p>
<ul>
<li>Made a kill about <b>once every 6.5 days</b> (95% confidence interval 5.9 to 7.2 days).</li>
<li>Ate an estimated average of <b>8.9 kg of prey a day</b>.</li>
</ul>
<p>That pattern of a big kill followed by days of feeding fits what is seen elsewhere: a tiger often drags a carcass into cover and returns to it, a behaviour described on our <a href="../tiger.html#hunting">tiger facts</a> page. The IUCN Cat Specialist Group estimates that a tiger needs around 50 to 60 large prey animals a year. Most hunting happens at night and around dawn and dusk; see <a href="are-tigers-nocturnal.html">are tigers nocturnal?</a></p></section>
<section class="card"><h2>Why prey decides how many tigers there can be</h2>
<p>Because tigers depend on large prey, the amount of prey sets how many tigers an area can hold. Karanth and colleagues tested this across 11 sites in India from 1995 to 2003 (<i>PNAS</i>, 2004). Prey densities ranged from 5.3 to 63.8 hoofed animals per square kilometre, and tiger densities from 3.2 to 16.8 tigers per 100 km&sup2;, reasonably consistent with what a simple model based on prey density predicted. Prey also shapes how far tigers roam: see <a href="how-big-is-a-tigers-territory.html">how big is a tiger's territory?</a></p>
<p>This is why researchers stress that protecting deer, wild pigs and wild cattle is as important as stopping poaching of tigers themselves. Miller and colleagues concluded that reversing tiger declines depends partly on conserving large hoofed mammals at adequate densities. Read more on our <a href="../conservation.html">big cat conservation</a> page.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Tigers mainly eat large hoofed mammals: deer, wild pigs and wild cattle.</li>
<li>Wild boar and sambar deer are significantly preferred across the range, with preferred prey weighing about 60 to 250 kg (Hayward et al. 2012).</li>
<li>Where gaur are available, tigers take very large prey; in Nagarahole they selected animals over 176 kg (Karanth and Sunquist 1995).</li>
<li>Where big prey is scarce, medium sized chital, wild boar and hog deer can make up over 90% of what tigers kill (Stoen and Wegge 1996).</li>
<li>Amur tigers killed about once every 6.5 days and ate about 8.9 kg a day (Miller et al. 2013).</li>
<li>Tiger numbers track prey numbers, so prey protection is tiger protection (Karanth et al. 2004).</li>
</ul></section>''',
     faq=[("What is a tiger's favourite food?", "Across 32 prey species in published studies, wild boar and sambar deer were the prey tigers significantly preferred, with red deer and barasingha also likely preferred (Hayward et al. 2012)."),
          ("How big are the animals tigers hunt?", "Tigers prefer prey of about 60 to 250 kg, roughly their own size (Hayward et al. 2012). In Nagarahole, India, the average main prey killed by tigers weighed 91.5 kg, and tigers selected prey over 176 kg such as gaur (Karanth and Sunquist 1995)."),
          ("How often do tigers eat?", "Not every day. GPS collared Amur tigers in the Russian Far East made a kill about once every 6.5 days and ate an estimated 8.9 kg of prey per day on average (Miller et al. 2013)."),
          ("Do tigers and leopards eat the same prey?", "They overlap, but in Nagarahole, India, tigers selected prey over 176 kg while leopards and dholes focused on prey of 30 to 175 kg, which may help them coexist (Karanth and Sunquist 1995)."),
          ("Why does prey matter for tiger conservation?", "Tiger densities across 11 Indian sites were reasonably consistent with predictions based on prey density (Karanth et al. 2004), so losing deer, wild pigs and wild cattle means fewer tigers.")],
     related=[("Tiger facts", "tiger.html"), ("How big is a tiger's territory?", "blog/how-big-is-a-tigers-territory.html"), ("Are tigers nocturnal?", "blog/are-tigers-nocturnal.html"), ("What do lions eat?", "blog/what-do-lions-eat.html"), ("What do snow leopards eat?", "blog/what-do-snow-leopards-eat.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[HAYWARD2012T, KARANTH1995, STOEN1996, MILLER2013, KARANTH2004, CSG["tiger"]])


post("what-do-jaguars-eat", "What Do Jaguars Eat? Jaguar Diet, Prey and Kill Rates | BigCatWise",
     "Jaguars eat peccaries, armadillos, caiman, capybaras and more. What GPS collar and scat studies from Brazil, Belize and Guatemala show about jaguar diet.",
     "What do jaguars eat? What the research on jaguar diet and prey shows", headline="What do jaguars eat?",
     published="2026-10-30", modified="2026-10-30",
     lead="Jaguars eat a wide range of animals, and what they eat depends heavily on where they live. In rainforests of Belize and Guatemala, scat studies show that medium sized prey such as nine-banded armadillos, pacas and coatis dominate the diet. In Brazil's Pantanal wetland, GPS collared jaguars mostly killed cattle, caiman and peccaries, and made a kill about every 4.3 days on average (Cavalcanti and Gese, 2010). Across 25 studies, the prey jaguars most clearly preferred were capybaras and giant anteaters (Hayward and colleagues, 2016).",
     body='''<section class="card"><h2>A flexible hunter, not a picky one</h2>
<p>The jaguar is the largest cat in the Americas, but it does not specialise in one kind of prey. The IUCN Cat Specialist Group lists more than 85 prey species recorded in jaguar diets, from peccaries and deer to turtles and fish. Researchers measure diet in two main ways: by collecting droppings (scats) and identifying the hair, bones and scales inside, or by fitting GPS collars and visiting the places where a cat lingered to find the remains of kills. Both methods tell a similar story: jaguar diet tracks the local prey community, with some clear preferences on top.</p></section>
<section class="card"><h2>What jaguars eat in the Pantanal</h2>
<p>Sandra Cavalcanti and Eric Gese followed 10 GPS collared jaguars in the southern Pantanal of Brazil, a vast seasonal wetland with cattle ranches, between October 2001 and April 2004 (<i>Journal of Mammalogy</i>, 2010). From 11,787 GPS locations they visited clusters where the cats had stopped, found prey remains at 415 kill sites and identified 438 prey items. The kills were made up of:</p>
<ul>
<li><b>Cattle:</b> 31.7% (9.8% adults and 21.9% calves)</li>
<li><b>Caiman</b> (yacare caiman): 24.4%</li>
<li><b>Peccaries</b>, mostly white-lipped peccaries: 21.0%</li>
<li><b>Feral hogs:</b> 4.1%</li>
<li><b>Marsh deer:</b> 3.9%</li>
<li><b>Giant anteaters:</b> 3.2%</li>
<li><b>Capybaras:</b> 2.0%</li>
<li><b>Brocket deer:</b> 1.6%, plus a range of other birds, mammals and reptiles</li>
</ul>
<p>Individual jaguars differed a lot. All 10 cats killed cattle at least sometimes, but five had cattle making up more than 35% of their kills while three killed few cattle (under 15%). Males and females killed cattle in similar proportions, but males took more peccaries and females took more caiman.</p>
<p>Water levels drove the seasons. As the floods rose, caiman spread out across the landscape and jaguars killed more of them. As the water fell, caiman became less plentiful and ranchers moved cattle out into the pastures, making cattle available to more jaguars. Over the four years, kill rates on peccaries rose steadily while kill rates on cattle fell. For more on how jaguars use rivers and wetlands, including fish in their diet, see <a href="do-jaguars-hunt-in-water.html">do jaguars hunt in water?</a></p></section>
<section class="card"><h2>What jaguars eat in the rainforest</h2>
<p>In dense tropical forest the menu shifts towards smaller animals. Michael Weckel, William Giuliano and Scott Silver reconstructed jaguar diet from scats in the Cockscomb Basin Wildlife Sanctuary, Belize, and used camera traps to measure how common each prey species was (<i>Journal of Zoology</i>, 2006). Nine-banded armadillos and pacas, a large forest rodent, made up 56.6% of total consumption.</p>
<p>Overall, jaguars there ate prey roughly in proportion to how common it was, which looks opportunistic. But among the larger animals they were selective: they ate collared peccaries more than their availability predicted, and ate the equally common white-lipped peccary and Baird's tapir less than expected. Armadillos and pacas tended to use trail-less forest and small mammal trails away from the man-made paths that jaguars travelled along, which led the authors to suggest that jaguars rely on more than chance encounters to find them.</p>
<p>A companion study by the same team compared jaguar diet in Cockscomb in 2002 with a study from the 1980s (<i>Biotropica</i>, 2006). The diets overlapped strongly. Nine-banded armadillo was still the most frequently eaten prey, but collared peccary consumption had risen by nearly 20 percent while dietary breadth fell by 60 percent, which the authors linked to more prey being available after two decades of reduced human hunting.</p></section>
<section class="card"><h2>Does hunting by people change what jaguars eat?</h2>
<p>Rony Novack and colleagues tested this directly in the Maya Biosphere Reserve, Guatemala, by comparing areas with and without subsistence hunting (<i>Journal of Zoology</i>, 2005). They identified 76 jaguar scats and 145 puma scats using DNA and estimated prey densities along transects. White-lipped peccaries, collared peccaries and brocket deer were less abundant, and coatis more abundant, where people hunted.</p>
<p>Even so, jaguar diets did not differ between the hunted and non-hunted areas when measured by prey biomass. In both, jaguar diets were dominated by medium sized prey, particularly armadillos and coatis. Pumas in the same forest ate more deer and large rodents such as pacas and agoutis, and dietary overlap between the two cats was low, one way two large predators can share the same forest.</p></section>
<section class="card"><h2>Which prey do jaguars prefer?</h2>
<p>Eating a lot of something is not the same as preferring it. Matt Hayward and colleagues reviewed 25 studies reporting 3,214 jaguar kills and compared what jaguars ate with what was available (<i>Frontiers in Ecology and Evolution</i>, 2016). Jaguars significantly preferred capybaras and giant anteaters, and avoided agoutis, carnivores, primates, black-eared opossums and tapirs. Prey selection was explained more by how abundant a species was and its herd size than by body size.</p>
<p>The prey weight range jaguars could readily take was 6 to 60 kg, and the preferred range was 45 to 85 kg. The mean mass of significantly preferred prey was about 32 kg, giving a predator to prey body mass ratio that the authors note is much smaller than for other solitary big cats. By comparison, tigers prefer prey roughly their own size; see <a href="what-do-tigers-eat.html">what do tigers eat?</a> The authors suggest the loss of large prey at the end of the Pleistocene may still shape how jaguars hunt today.</p>
<p>Jaguars are also known for a distinctive killing method: the IUCN Cat Specialist Group describes them as the only big cat that regularly kills by biting through the skull, which may help with armoured prey such as turtles. Read more on our <a href="../jaguar.html#bite">jaguar facts</a> page.</p></section>
<section class="card"><h2>Why jaguar diet matters for conservation</h2>
<p>Where wild prey is depleted and cattle are close by, livestock can make up a large share of what jaguars kill, as the Pantanal study shows. Cavalcanti and Gese introduce their work by noting that this predation brings jaguars into conflict with people, and that kill rates had not been well documented before. Their finding that cattle kills fell as peccary kills rose over four years, and the Belize result that diet shifted after hunting pressure fell, both point to the same idea: healthy wild prey populations matter for jaguars. See <a href="../conservation.html">big cat conservation</a> for the wider picture.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>In the Pantanal, kills were mostly cattle (31.7%), caiman (24.4%) and peccaries (21.0%), with a kill about every 4.3 days (Cavalcanti and Gese 2010).</li>
<li>In Belize rainforest, armadillos and pacas made up 56.6% of consumption, and collared peccaries were eaten more than their availability predicted (Weckel et al. 2006).</li>
<li>In Guatemala, armadillos and coatis dominated jaguar diet in both hunted and non-hunted forest (Novack et al. 2005).</li>
<li>Across 25 studies, capybaras and giant anteaters were the significantly preferred prey (Hayward et al. 2016).</li>
</ul></section>''',
     faq=[("What is a jaguar's favourite food?", "Across 25 studies covering 3,214 kills, jaguars significantly preferred capybaras and giant anteaters (Hayward et al. 2016). Locally, peccaries, armadillos and caiman are often the most important prey."),
          ("Do jaguars eat caiman?", "Yes. In the southern Pantanal, caiman made up 24.4% of 438 prey items found at jaguar kill sites, and females killed more caiman than males (Cavalcanti and Gese 2010)."),
          ("How often do jaguars kill?", "GPS collared jaguars in the Pantanal made a kill on average every 4.3 days, with longer gaps after bigger prey (Cavalcanti and Gese 2010)."),
          ("Do jaguars eat cattle?", "They can. In a Pantanal ranching area cattle were 31.7% of kills, though individual jaguars varied from under 15% to over 35% (Cavalcanti and Gese 2010)."),
          ("What do jaguars eat in the rainforest?", "Mostly medium sized animals. In Belize, armadillos and pacas made up 56.6% of consumption (Weckel et al. 2006), and in Guatemala armadillos and coatis dominated (Novack et al. 2005).")],
     related=[("Jaguar facts", "jaguar.html"), ("Do jaguars hunt in water?", "blog/do-jaguars-hunt-in-water.html"), ("Leopard vs jaguar vs cheetah", "blog/leopard-vs-jaguar-vs-cheetah.html"), ("What do tigers eat?", "blog/what-do-tigers-eat.html"), ("What do lions eat?", "blog/what-do-lions-eat.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[CAVALCANTI2010, WECKEL2006JZ, WECKEL2006BT, NOVACK2005, HAYWARD2016JAG, CSG["jaguar"]])


post("what-do-leopards-eat", "What Do Leopards Eat? Leopard Diet and Prey Preferences | BigCatWise",
     "Leopards eat impala, bushbuck, duikers, hyraxes, monkeys and even dogs. What scat, kill site and prey preference studies from Africa and Asia show about leopard diet.",
     "What do leopards eat? What the research on leopard diet and prey shows", headline="What do leopards eat?",
     published="2026-11-01", modified="2026-11-01",
     lead="Leopards eat an unusually wide range of animals, but they prefer medium sized prey of about 10 to 40 kg, such as impala, bushbuck and common duiker. A review of 33 diet studies from 13 countries found the most preferred prey weight was about 25 kg (Hayward and colleagues, 2006). Where that prey is missing, leopards switch: klipspringers and rock hyraxes in South African mountains, forest antelope and monkeys in the Congo Basin, and domestic dogs in Indian farmland.",
     body='''<section class="card"><h2>A generalist with clear preferences</h2>
<p>The leopard has the largest range of any big cat, from the Kalahari to the Russian Far East, and its diet reflects that. Researchers describe it as catholic: leopards will take rodents, birds, primates, antelope, wild pigs and livestock. Diet is usually measured by collecting droppings (scats) and identifying the hair and bones inside, by finding carcasses, or by visiting places where a GPS collared leopard stopped for several hours. Comparing what leopards eat with what is available shows that, despite eating almost anything, they do pick some prey over others.</p></section>
<section class="card"><h2>Which prey do leopards prefer?</h2>
<p>Matt Hayward and colleagues pulled together 29 published and 4 unpublished leopard diet studies that also measured how common each prey species was (<i>Journal of Zoology</i>, 2006). The data covered 41 locations or time periods in 13 countries. For each prey species they calculated a preference index, then tested whether leopards ate it more or less often than its abundance predicted.</p>
<ul>
<li><b>Preferred weight range:</b> 10 to 40 kg.</li>
<li><b>Most preferred prey mass:</b> about 25 kg; the mean mass of significantly preferred species was 23 kg.</li>
<li><b>Significantly preferred species:</b> impala, bushbuck and common duiker. Chital, the spotted deer of South Asia, was likely to be preferred too, but there were too few Asian studies to be sure.</li>
<li><b>Avoided:</b> species outside the preferred weight range, species restricted to open vegetation, and species with strong anti-predator defences.</li>
</ul>
<p>The authors' explanation is that leopards favour prey that lives in small herds, in dense habitat, and that carries little risk of injury during capture. They suggest the ratio of leopard body mass to preferred prey mass may reflect the leopard's solitary hunting strategy: with no pride to help, a dangerous struggle is costly. For a contrast with a much larger solitary cat, see <a href="what-do-tigers-eat.html">what do tigers eat?</a></p></section>
<section class="card"><h2>Leopards alongside tigers in India</h2>
<p>In Nagarahole National Park, southern India, Ullas Karanth and Mel Sunquist studied tigers, leopards and dholes (wild dogs) hunting the same prey between 1986 and 1990 (<i>Journal of Animal Ecology</i>, 1995). Using scats and kills, they found that leopards and dholes focused on prey in the 30 to 175 kg size class, while tigers selected prey heavier than 176 kg. The average weight of principal prey killed by leopards was 37.6 kg, against 91.5 kg for tigers.</p>
<p>Leopards there were not simply eating whatever was common. Wild pigs were under-represented in leopard diet compared with their abundance. And unlike dholes, which selectively killed adult male chital, leopards did not single out adult males. The authors suggest that this kind of size-based prey selection may help large carnivores coexist where prey is plentiful.</p></section>
<section class="card"><h2>Mountain leopards: klipspringers and hyraxes</h2>
<p>In the Cederberg Mountains of South Africa there are no herds of impala. Quinton Martins and colleagues combined GPS collar data with scat analysis (<i>Journal of Zoology</i>, 2011). They located 53 kill or feeding sites from clusters of GPS locations and analysed 93 scats. Both methods agreed: klipspringers, a small rock-hopping antelope, and rock hyraxes were the most common prey.</p>
<p>The longer a leopard stayed at a site, the more likely researchers were to find prey remains there, and the bigger the prey tended to be. Leopards made significantly more large kills in winter than in summer, and there was no significant difference between males and females in the number of large kills. The authors stress that combining methods matters in rugged terrain, and that GPS clusters can still measure diet accurately when leopards take small prey.</p></section>
<section class="card"><h2>Rainforest leopards: antelope and monkeys</h2>
<p>In the Ituri Forest of what was then Zaire, now the Democratic Republic of the Congo, John Hart and colleagues studied the diets of leopards and African golden cats from 336 scats and 91 prey carcasses (<i>African Journal of Ecology</i>, 1996). Mammals made up almost all prey. In leopard scats, ungulates were 53.5% of identified prey items and primates 25.4%, with an estimated mean prey weight of 24.6 kg. That figure sits remarkably close to the 25 kg preference found in the later continental review.</p>
<p>Among prey of 5 kg or more, the forest cats selected five species of nocturnal ungulates and one ground-living primate. Arboreal monkeys made up 9% of prey items in the cats' scats, and the authors suggest that scavenging kills made by crowned eagles may be one way forest cats get them. They also proposed that leopards in many forested areas of Africa may be limited by competition with human hunters for the same hoofed prey.</p></section>
<section class="card"><h2>Leopards in farmland: dogs and other domestic animals</h2>
<p>Leopards can live surprisingly close to people, and their diet changes accordingly. In crop lands of Ahmednagar district, Maharashtra, India, Vidya Athreya and colleagues analysed 85 confirmed leopard scats (<i>Oryx</i>, 2016). Domestic animals made up 87% of the prey biomass eaten, and domestic dogs alone made up 39%. The only wild prey found were rodents, small Indian civets, bonnet macaques and other primates, mongooses and birds.</p>
<p>Household interviews showed goats and cattle were far more numerous than dogs, yet dogs and cats were over-represented in the leopards' diet. The authors note that the dogs and cats alone provided enough biomass to sustain the high density of carnivores in the area, although this reliance on domestic animals can bring leopards into conflict with people. For more on this, see <a href="can-leopards-live-near-people.html">can leopards live near people?</a></p></section>
<section class="card"><h2>Why diet matters for leopard conservation</h2>
<p>Knowing which prey leopards prefer lets wildlife managers predict leopard diet where it has not been studied and estimate how many predators an area can carry, uses Hayward and colleagues highlight. It also shows where conflict is likely: where wild prey is scarce and domestic animals are plentiful, leopards can come to depend on livestock and pets. Protecting medium sized wild prey is part of protecting leopards. Leopards also guard kills from lions and hyenas by hoisting them into trees; read <a href="why-do-leopards-drag-their-kills-into-trees.html">why do leopards drag their kills into trees?</a> and our <a href="../leopard.html#hunting">leopard facts</a> page.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Across 33 studies, leopards preferred prey of 10 to 40 kg, with about 25 kg most preferred (Hayward et al. 2006).</li>
<li>Impala, bushbuck and common duiker were significantly preferred; prey restricted to open habitat or with strong defences was generally avoided (Hayward et al. 2006).</li>
<li>In Nagarahole, India, leopards' principal prey averaged 37.6 kg, much smaller than tigers' 91.5 kg (Karanth and Sunquist 1995).</li>
<li>In South African mountains, klipspringers and rock hyraxes were the most common prey (Martins et al. 2011).</li>
<li>In Congo rainforest, ungulates were 53.5% and primates 25.4% of prey items in leopard scats (Hart et al. 1996).</li>
<li>In Indian farmland, 87% of prey biomass was domestic animals, with dogs alone 39% (Athreya et al. 2016).</li>
</ul></section>''',
     faq=[("What is a leopard's favourite food?", "Across 33 studies, impala, bushbuck and common duiker were the prey leopards significantly preferred, and chital deer were likely preferred in Asia (Hayward et al. 2006)."),
          ("How big are the animals leopards hunt?", "Leopards prefer prey of 10 to 40 kg, with about 25 kg most preferred (Hayward et al. 2006). In Nagarahole, India, their principal prey averaged 37.6 kg (Karanth and Sunquist 1995)."),
          ("Do leopards eat monkeys?", "Yes. In the Ituri Forest, primates made up 25.4% of identified prey items in leopard scats (Hart et al. 1996), and bonnet macaques were among the few wild prey of leopards in Maharashtra farmland (Athreya et al. 2016)."),
          ("Do leopards eat dogs?", "Where they live near people, they can. In farmland in Maharashtra, India, domestic dogs made up 39% of the prey biomass in leopard scats (Athreya et al. 2016)."),
          ("Do leopards and tigers eat the same prey?", "They overlap, but in Nagarahole, India, tigers selected prey over 176 kg while leopards focused on prey of 30 to 175 kg (Karanth and Sunquist 1995).")],
     related=[("Leopard facts", "leopard.html"), ("Why do leopards drag their kills into trees?", "blog/why-do-leopards-drag-their-kills-into-trees.html"), ("Can leopards live near people?", "blog/can-leopards-live-near-people.html"), ("What do tigers eat?", "blog/what-do-tigers-eat.html"), ("What do jaguars eat?", "blog/what-do-jaguars-eat.html"), ("Research papers", "research/index.html"), ("Blog home", "blog/index.html")],
     sources=[HAYWARD2006, KARANTH1995, MARTINS2010, HART1996, ATHREYA2016, CSG["leopard"]])


post("how-long-do-big-cats-live", "How Long Do Big Cats Live? Wild vs Captivity, by Species | BigCatWise",
     "Lions, tigers, leopards, jaguars, cheetahs and snow leopards usually live far longer in zoos than in the wild. Species by species lifespans, sourced.",
     "How long do big cats live? Wild vs captivity, by species", headline="How long do big cats live?",
     published="2026-11-02", modified="2026-11-20", reviewed="2026-11-20",
     lead="Most big cats live noticeably longer in accredited zoos than in the wild. In the wild, cheetahs survive on average only about 8 to 10 years, lions and tigers typically reach 10 to 15 years, leopards and snow leopards usually live into their early teens, and jaguars often reach the mid teens. In zoos, every one of these six species regularly lives well into its late teens, and several routinely reach their twenties. The gap comes mostly from what captivity removes: starvation, disease, territorial fights and conflict with people.",
     body='''<section class="card" id="table"><h2>Wild vs captivity, species by species</h2>
<p>The table below gives a typical range for each species. These are rounded, sourced estimates, not guarantees for any one animal; see the notes under each species for how the figures were measured.</p>
<div class="tablewrap"><table><thead><tr><th>Species</th><th>Typical wild lifespan</th><th>Typical lifespan in accredited zoos</th></tr></thead><tbody>
<tr><td><a href="../lion.html">Lion</a></td><td>Lionesses often live into their mid teens, with a documented wild maximum of 19 years; males rarely survive past 12 to 15 years because of fights over pride takeovers</td><td>Late teens to the low 20s</td></tr>
<tr><td><a href="../tiger.html">Tiger</a></td><td>10 to 15 years</td><td>Up to about 20 years</td></tr>
<tr><td><a href="../leopard.html">Leopard</a></td><td>10 to 12 years on average</td><td>Up to about 23 years; median life expectancy for the Amur subspecies in managed care is about 18 years</td></tr>
<tr><td><a href="../jaguar.html">Jaguar</a></td><td>12 to 15 years</td><td>Up to about 20 years</td></tr>
<tr><td><a href="../cheetah.html">Cheetah</a></td><td>8 to 10 years, the shortest of the six</td><td>12 to 15 years on average, with some individuals reaching 17</td></tr>
<tr><td><a href="../snow-leopard.html">Snow leopard</a></td><td>10 to 12 years</td><td>Up to about 21 to 22 years, among the longest captive lifespans of the six</td></tr>
</tbody></table></div></section>
<section class="card" id="why"><h2>Why do big cats usually live longer in zoos?</h2>
<p>A 2016 study compared longevity between wild and zoo populations across more than 50 mammal species (Tidiere and colleagues, <i>Scientific Reports</i>). Every one of the 15 carnivore species in the dataset, including the lion, lived longer in zoos than in the wild. The effect was strongest in species with a fast pace of life in the wild, meaning a naturally short lifespan, high reproduction and high mortality, because a zoo environment removes so many of the dangers those species would otherwise face.</p>
<p>For big cats, the things that usually cut a wild life short are rarely simple old age. Starvation during lean seasons, disease, fights with rivals of the same species, and conflict with people, including poaching, snaring and road deaths, all take a steady toll that reliable food, veterinary care and no territorial rivals mostly remove in a managed zoo setting. The study's authors also note that a fair before and after comparison needs an "extinct cohort," a full group of animals that have already died, so today's improved husbandry has not yet fully shown up in the data.</p></section>
<section class="card" id="lion"><h2>Lions: pride takeovers cut male lifespans short</h2>
<p>In a 2010 overview of lion biology for <i>Current Biology</i>, Craig Packer of the University of Minnesota's Lion Research Center put the maximum wild lifespan at 19 years for females and 15 years for males. The Lion Research Center's own field guide to ageing lions puts it more plainly for the typical case: males rarely reach 12 years of age in the wild, while females may live up to 19.</p>
<p>The reason is social rather than biological. A male lion holds a pride only for as long as he and any coalition partners can defend it against rival males, and a male that loses a takeover fight is usually killed or driven off to a harder life outside a pride. Lionesses, who typically stay in the pride where they were born, face fewer violent challenges over their lifetime. In zoos, where there are no rival coalitions to fight and no territory to defend, the Smithsonian's National Zoo reports that lions can live into their late teens or early 20s. The species page sets the same figures out as a direct answer, including a 2024 Serengeti note that names the lioness Lychee at 19 years: <a href="../lion.html#lifespan">how long do lions live in the wild versus in zoos?</a></p></section>
<section class="card" id="tiger"><h2>Tigers: it is rarely old age that ends a wild tiger's life</h2>
<p>The Smithsonian's National Zoo gives a wild tiger lifespan of 10 to 15 years, rising to as much as 20 in human care; its Sumatran tiger Rokan lived to almost 20, about five years past the typical wild life expectancy for his subspecies.</p>
<p>A long term radio tracking study of Amur tigers on and around Russia's Sikhote Alin Biosphere Zapovednik found that most tigers never got the chance to grow old (Goodrich and colleagues, <i>Journal of Zoology</i>, 2008). Of 24 radio collared tiger deaths recorded during the study, 83% were human caused, mostly poaching, and every radio collared subadult that tried to disperse into new territory was poached. Estimated annual survival was highest for adult females, at 81%, and lowest for dispersing subadult males, at 41%, which matches the pattern seen in lions: young, dispersing animals face the most risk.</p></section>
<section class="card" id="leopard"><h2>Leopards: location decides how long they live</h2>
<p>The African Wildlife Foundation gives wild leopards an average of 10 to 12 years, against up to 23 years in captivity; in managed care, the San Diego Zoo Wildlife Alliance records a median life expectancy of about 18 years for the Amur leopard subspecies.</p>
<p>How long a leopard survives depends heavily on where it lives. Researchers pooling 10 published and 8 unpublished telemetry studies from across southern Africa found annual survival of 0.88 inside protected areas, against only 0.55 outside them (Swanepoel and colleagues, <i>Oryx</i>, 2014). Outside protected areas, people were the leading cause of death for both sexes, through deliberate killing, problem animal control and road accidents. Inside protected areas, by contrast, young leopards (juveniles) had far lower survival than subadults or adults, mostly from natural causes rather than people. The pattern is less about age and more about place: a leopard in a well protected reserve has a much better chance of reaching an old age than one living alongside people.</p></section>
<section class="card" id="jaguar"><h2>Jaguars: a long lived cat when habitat holds up</h2>
<p>The San Diego Zoo Wildlife Alliance gives jaguars 12 to 15 years in the wilderness and up to 20 years in zoos. Reaching the high end of that wild range is well documented: in 2023, researchers surveying western Mexico's Sierra Madre del Sur recaptured on camera trap a female jaguar first photographed in 2014, estimating her free living age at 11 to 12 years and calling her the oldest documented free living female jaguar known for the Pacific coast of Mexico, and possibly for Central America (Monterrubio Rico and colleagues, <i>Mammalia</i>, 2024).</p>
<p>Jaguars also have a comparatively slow reproductive life, consistent with a longer potential lifespan. A long term study of a Pantanal population found females did not have their first litter until an average age of about 32 months, with successful litters spaced roughly 22 months apart (Fragoso and colleagues, <i>Journal of Mammalogy</i>, 2023). That slower pace of reproduction, typical of a longer lived species, is one reason jaguar populations recover slowly after a decline.</p></section>
<section class="card" id="cheetah"><h2>Cheetahs: the shortest lived big cat, wild or captive</h2>
<p>The Smithsonian's National Zoo gives wild cheetahs just 8 to 10 years, rising to 12 to 15 years in human care. Even in zoos, that is shorter than any other big cat on this page.</p>
<p>A 25 year demographic study of Serengeti cheetahs found that females who survived to independence lived an average of 6.2 years, with the oldest recorded female reaching 13.5 years; males averaged shorter lifespans still, partly because many disperse out of a study area entirely and are harder to track for life (Kelly and colleagues, <i>Journal of Zoology</i>, 1998). Short lifespans go hand in hand with the cheetah's low cub survival; for more on why so few cubs reach independence, see <a href="why-do-so-few-cheetah-cubs-survive.html">why do so few cheetah cubs survive?</a></p></section>
<section class="card" id="snow-leopard"><h2>Snow leopards: hard to study, but the captivity numbers are solid</h2>
<p>Because snow leopards live at low densities across remote, high altitude terrain, there are far fewer long term wild studies of this species than of the other five. The Snow Leopard Trust gives a wild life expectancy of 10 to 12 years, against zoo records of up to 22 years, among the longest captive lifespans of any big cat on this page. The IUCN Cat Specialist Group gives a wider working range of 10 to 20 years to reflect that uncertainty.</p></section>
<section class="card" id="method"><h2>Why do lifespan figures vary between sources?</h2>
<p>Average lifespan, median life expectancy and maximum recorded age are three different numbers, and sources do not always say which one they mean. A population can have a low average lifespan even if a few individuals live a long time, simply because many young animals die before reaching adulthood, which is especially true of cheetahs. Wild figures also usually come from much smaller sample sizes than zoo records, since tracking a wild big cat for its whole life takes years of radio collars, camera traps or individual recognition by researchers in the field.</p>
<p>Zoo figures have their own wrinkle. A fair comparison needs an extinct cohort, a group of animals that have all already died, so recent improvements in veterinary care and husbandry will not show up in the data for years to come. For these reasons, treat every figure on this page, including the table above, as a rounded, sourced estimate rather than a fixed number.</p></section>
<section class="card" id="takeaways"><h2>Key takeaways</h2><ul>
<li>All six big cats live longer on average in accredited zoos than in the wild, matching a pattern seen in every carnivore species in a 2016 comparative study (Tidiere et al. 2016).</li>
<li>The cheetah has the shortest lifespan in the wild and in captivity, at about 8 to 10 years wild and 12 to 15 years in human care (Smithsonian's National Zoo).</li>
<li>Wild male lions rarely survive past 12 to 15 years, chiefly because of fights over pride takeovers, while females can live close to 19 (Packer 2010; University of Minnesota Lion Research Center).</li>
<li>For tigers, human caused mortality, mostly poaching, accounted for 83% of deaths in a long term Russian study (Goodrich et al. 2008).</li>
<li>Leopard survival depends heavily on location: 0.88 a year inside protected areas against 0.55 outside them in a southern African study (Swanepoel et al. 2014).</li>
<li>A wild female jaguar in Mexico was confirmed alive at an estimated 11 to 12 years old, among the oldest free living female jaguars documented for the region (Monterrubio Rico et al. 2024).</li>
</ul></section>''',
     faq=[("What is the longest a big cat has lived?", "Captivity records are the longest documented: the Snow Leopard Trust reports snow leopards living as long as 22 years in zoos, and the San Diego Zoo's black jaguar Orson reached 21. Wild records are shorter; the longest documented wild lifespan among these six is a lioness, with a maximum of 19 years (Packer 2010)."),
          ("Which big cat lives the longest in the wild?", "Based on the sources above, lionesses have the highest documented wild maximum, at 19 years (Packer 2010), though well fed jaguars and leopards in good, protected habitat can also reach the mid teens."),
          ("Which big cat has the shortest lifespan?", "The cheetah, both in the wild and in zoos. Wild cheetahs average 8 to 10 years (Smithsonian's National Zoo), and a 25 year Serengeti study found females that survived to independence lived an average of 6.2 years (Kelly et al. 1998)."),
          ("Why do zoo animals usually live longer than wild animals?", "A 2016 comparative study found zoo populations lived longer than wild populations in 84% of over 50 mammal species studied, including every carnivore. Zoos remove many of the risks that shorten wild lives, such as starvation, disease, territorial fights and conflict with people (Tidiere et al. 2016)."),
          ("Do lions live longer than tigers?", "Roughly similar in the wild, but by different patterns. Wild lionesses can live close to 19 years while male lions rarely pass 12 to 15 (Packer 2010), whereas wild tigers of both sexes typically live 10 to 15 years (Smithsonian's National Zoo)."),
          ("How do scientists know how long wild big cats live?", "Mainly from long term field studies using radio collars or GPS collars to track known individuals for years, plus camera trap photo identification using unique stripes or rosettes, and in some cases decades of direct observation, as in the 25 year Serengeti cheetah study (Kelly et al. 1998).")],
     related=[("Lion facts", "lion.html"), ("Tiger facts", "tiger.html"), ("Leopard facts", "leopard.html"), ("Jaguar facts", "jaguar.html"), ("Cheetah facts", "cheetah.html"), ("Snow leopard facts", "snow-leopard.html"), ("Compare all six big cats", "compare.html"), ("Big cat behavior", "behavior.html"), ("Big cat research papers", "research/index.html"), ("How many big cats are left?", "blog/how-many-big-cats-are-left.html"), ("Why do so few cheetah cubs survive?", "blog/why-do-so-few-cheetah-cubs-survive.html"), ("Big cat FAQ", "faq.html")],
     sources=[NZP["lion"], UMN_LION_GUIDE, PACKER2010LION, NZP_TIGER_GENERAL, GOODRICH2008TIGER, AWF_LEOPARD, SDZ["leopard"], SWANEPOEL2014LEOPARD, SDZ["jaguar"], MONTERRUBIO2024JAGUAR, FRAGOSO2023JAGUAR, NZP["cheetah"], KELLY1998CHEETAH, SLT_LIFECYCLE, CSG["snow"], TIDIERE2016])
# ---------------------------------------------------------------- KAZAKHSTAN TIGER RELEASE (3 Nov 2026)
ASTANA_TIGER2 = ("The Astana Times (2 Nov 2026) Kazakhstan releases second tiger into wild as reintroduction program advances", "https://astanatimes.com/2026/11/kazakhstan-releases-second-tiger-into-wild-as-reintroduction-program-advances/")
post("kazakhstan-releases-second-tiger", "Kazakhstan Releases a Second Tiger Into the Wild: What It Means | BigCatWise",
     "On 31 October 2026 Kazakhstan released a male Amur tiger named Amur in the Ile-Balkhash reserve, joining the tigress Umit. How the tiger reintroduction works and what comes next.",
     "Kazakhstan releases a second tiger into the wild", headline="Kazakhstan releases a second tiger into the wild", published="2026-11-03", modified="2026-11-03",
     lead="On 31 October 2026, Kazakhstan released a male Amur tiger, named Amur, into the Ile-Balkhash State Nature Reserve near Lake Balkhash. He joins a tigress named Umit, released on 31 July. They are the first wild tigers in Kazakhstan in more than 70 years, and the release is the latest step in one of the most ambitious big cat reintroductions ever tried.",
     body='''<section class="card"><h2>What happened</h2>
<p>According to The Astana Times, the male tiger Amur was released on 31 October in the Ile-Balkhash State Nature Reserve in southeastern Kazakhstan. The release was attended by the country's Minister of Ecology and Natural Resources, Alibek Kuantyrov, and the head of Russia's Amur Tiger Centre, Sergei Aramilev, along with reserve staff and the reserve's anti-conflict team.</p>
<p>Amur is the second tiger set free under the programme. The first, a female named Umit, was released on 31 July 2026. Officials say Umit is exploring the territory and hunting on her own, and that her adaptation is going well.</p>
<p>The minister said the main goal is not just to return tigers to their old range, but to build a population that can live and breed independently in the wild.</p></section>
<section class="card"><h2>Where the tigers came from</h2>
<p>In May 2026, four Amur tigers caught in the wild in Russia's Khabarovsk Territory, two adults and two cubs, were brought to Kazakhstan and placed in acclimatisation enclosures inside the reserve. Wild born animals are a deliberate choice: tigers that grew up hunting real prey have the skills a captive bred cat would have to learn from scratch.</p>
<p>The two cubs are still under specialist care. A decision on releasing them will be made once they are old enough and pass the same checks as the adults.</p></section>
<section class="card"><h2>How a tiger is judged ready</h2>
<p>Before release, Amur lived in a large acclimatisation enclosure under continuous supervision. Specialists ran veterinary examinations and behavioural assessments, checking his health, his hunting skills, his ability to find food on his own and how he reacted to people. Only after those results were in was he cleared to go.</p>
<p>Both tigers wear satellite collars, so the team can follow their movements and see how they settle. That tracking matters most in the first months, when a newly released cat is learning a new landscape and setting up a territory. Tigers are solitary, and a male's range usually overlaps the ranges of one or more females; see <a href="how-big-is-a-tigers-territory.html">how big is a tiger's territory?</a></p></section>
<section class="card"><h2>Why tigers in Kazakhstan?</h2>
<p>The Ili River delta and the southern shores of Lake Balkhash were once home to the Caspian, or Turanian, tiger. It lived in tugai, the dense riverside forests and reed beds of Central Asia, along rivers such as the Ili and the Syr Darya. The subspecies disappeared from Kazakhstan in the mid 20th century because of habitat loss, falling numbers of wild hoofed prey and hunting.</p>
<p>Genetic research has shown that the Caspian tiger and the Amur tiger are very closely related, which is why Amur tigers were chosen to fill the gap. In other words, this is not an exotic species being dropped into a new place: it is the closest living relative of the tiger that used to live there.</p></section>
<section class="card"><h2>Prey first, tigers second</h2>
<p>A tiger is only as safe as its food supply. Kazakhstan created the Ile-Balkhash reserve in 2018 and spent years restoring habitat and rebuilding the prey base before any tiger arrived. Bukhara deer and kulans, a wild ass, have been moved into the reserve; in September 2026, 30 kulans were relocated there from Altyn-Emel National Park.</p>
<p>That order of work reflects what researchers have found elsewhere: tiger numbers track prey numbers closely. A tigress raising cubs needs a steady supply of large prey, and a reserve without enough deer and wild pigs pushes tigers toward livestock and people. For more on diet, see <a href="what-do-tigers-eat.html">what do tigers eat?</a></p></section>
<section class="card"><h2>Keeping people and tigers safe</h2>
<p>A dedicated anti-conflict team follows the tigers' movements, talks to local residents and responds to any incidents. The reserve's director, Kanat Kozhabekov, told The Astana Times that the release is only the start, and that the real work is the daily monitoring, protection and contact with local communities that follows.</p>
<p>Conflict prevention is the part of a reintroduction most likely to decide its success. A single attack on livestock or people can turn local opinion against a whole project, which is why teams like this one exist from day one.</p></section>
<section class="card"><h2>Who is involved</h2>
<p>The programme is run by Kazakhstan with Russia, through the Amur Tiger Centre, and with international conservation groups. WWF has supported work on the tugai forests, prey populations and reserve infrastructure, and Kazakhstan's ecology ministry signed a memorandum with WWF International in 2024 on further cooperation.</p></section>
<section class="card"><h2>What to watch next</h2>
<ul>
<li><b>Survival through winter.</b> The first winter in the wild is a big test for any released predator.</li>
<li><b>Overlap between Amur and Umit.</b> A male whose range overlaps a female's is the first step toward wild born cubs.</li>
<li><b>The two cubs.</b> Their release, once they are old enough, would bring the founding group to four.</li>
<li><b>More tigers.</b> The long term goal is a self sustaining population in the Ili delta and southern Balkhash, which will need more releases over several years.</li>
</ul>
<p>Wild tigers live today only in parts of South and Southeast Asia and the Russian Far East and northeast China. A breeding population in Central Asia would be the first return of the species to a region it was lost from on this scale. You can read more on <a href="../tiger.html">our tiger page</a> and <a href="../conservation.html">big cat conservation</a>.</p></section>''',
     faq=[("Are there tigers in Kazakhstan?", "Yes, again. Two Amur tigers have been released into the Ile-Balkhash State Nature Reserve: the tigress Umit on 31 July 2026 and the male Amur on 31 October 2026."),
          ("Why were tigers extinct in Kazakhstan?", "The Caspian tiger disappeared from Kazakhstan in the mid 20th century because of habitat loss, falling prey numbers and hunting."),
          ("Why use Amur tigers instead of Caspian tigers?", "The Caspian tiger is extinct, and genetic research shows it was very closely related to the Amur tiger, so the Amur tiger is the nearest living match."),
          ("Where did Kazakhstan's tigers come from?", "Four wild Amur tigers, two adults and two cubs, were caught in Russia's Khabarovsk Territory and brought to Kazakhstan in May 2026."),
          ("How are the released tigers monitored?", "Both wear satellite collars, and an anti-conflict team tracks their movements and works with local residents.")],
     related=[("Tiger facts", "tiger.html"), ("How big is a tiger's territory?", "blog/how-big-is-a-tigers-territory.html"), ("What do tigers eat?", "blog/what-do-tigers-eat.html"), ("Big cat conservation", "conservation.html"), ("Blog home", "blog/index.html")],
     sources=[ASTANA_TIGER2, CSG["tiger"], WWF["tiger"]])


# Inline sources for 5 Nov 2026 evergreen posts
SDZG_TIGER_BEHAVIOR = ("San Diego Zoo Wildlife Alliance Library: Tiger behavior and ecology", "https://ielc.libguides.com/sdzg/factsheets/tiger/behavior")
IFAW_LION_FACTS = ("IFAW: 10 fascinating lion facts", "https://www.ifaw.org/uk/journal/facts-about-lions")
CONV_MAMMAL_SOUND = ("The Conversation: Animals can talk over huge distances (Journal of Mammalian Evolution summary)", "https://theconversation.com/animals-can-talk-over-huge-distances-but-humans-might-be-changing-their-range-277742")

post("can-tigers-swim", "Can Tigers Swim? How Far and Why They Enter Water | BigCatWise",
     "Yes. Tigers are strong swimmers that cool off, cross rivers and sometimes hunt in water. Sourced distances and behavior.",
     "Can tigers swim? How far, and why they use water", headline="Can tigers swim?",
     published="2026-11-05", modified="2026-11-05",
     lead="Yes. Tigers are among the strongest swimmers of the big cats. They regularly enter rivers and pools to cool down, cross water barriers, and sometimes take prey in or beside water. Fact sheets from San Diego Zoo Wildlife Alliance and the Smithsonian's National Zoo report that tigers can cross rivers about 6 to 8 km (roughly 4 to 5 miles) wide, and they have been seen far offshore.",
     body='''<section class="card"><h2>The short answer</h2>
<p>Tigers swim well, and they often choose to. Unlike many smaller cats that avoid getting wet, wild tigers soak in shaded pools and streams in hot weather, swim across rivers that cut through their ranges, and in some wetland habitats use water as part of how they hunt. Our <a href="../tiger.html">tiger facts</a> page covers size, range and conservation; this post focuses on swimming.</p></section>
<section class="card"><h2>How far can a tiger swim?</h2>
<p>The San Diego Zoo Wildlife Alliance Library fact sheet on tiger behavior and ecology cites Mazak (1981) for river crossings of 6 to 8 km (about 4 to 5 miles), and Thapar (2004) for a tiger seen about 11 km (7 miles) out to sea. The Smithsonian National Zoo notes that tigers can cross rivers and lakes around 8 km (5 miles) wide. Those figures describe capable swimming over distance, not a daily commute. Most water use is shorter: a soak in a pool, a stream crossing, or a swim along a riverbank while hunting.</p></section>
<section class="card"><h2>Why do tigers go in the water?</h2>
<ul>
<li><b>Cooling.</b> Larger subspecies often lie partly submerged in shaded pools or streams for much of a hot day (Tilson and Nyhus 2010, cited by San Diego Zoo Wildlife Alliance). Wet fur and evaporation help shed heat.</li>
<li><b>Crossing habitat.</b> They swim to move between parts of a home range divided by rivers, channels or flooded forest.</li>
<li><b>Hunting.</b> Tigers are ambush hunters that sometimes take prey near water and have been recorded hunting in water.</li>
<li><b>Escape and refuge.</b> During floods, tigers have climbed trees and used high ground, and swimming lets them move when land routes flood.</li>
</ul></section>
<section class="card"><h2>How tiger swimming compares with other big cats</h2>
<p>Among the six big cats on this site, the <a href="../jaguar.html">jaguar</a> is the clearest water specialist for diet: in some Pantanal wetlands aquatic prey dominates jaguar scats. Tigers are not as aquatic in diet as those jaguars, but they are far more willing swimmers than <a href="../cheetah.html">cheetahs</a> or <a href="../lion.html">lions</a>, which enter water far less often. <a href="../leopard.html">Leopards</a> can swim but more often cache kills in trees than hunt from water. See also <a href="do-jaguars-hunt-in-water.html">do jaguars hunt in water?</a></p></section>
<section class="card"><h2>Webbed paws and a muscular body</h2>
<p>Tigers have partially webbed toes and powerful limbs, which help propulsion. They are heavy animals, so swimming is hard work, but their strength and buoyancy in fresh water make long crossings possible. Captive tigers often play in pools when given the chance, which matches the wild pattern of seeking water rather than avoiding it.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Yes, tigers swim, and they often seek water to cool off.</li>
<li>Documented crossings include rivers about 6 to 8 km wide, with rarer sightings farther offshore.</li>
<li>Water use supports cooling, travel across flooded or riverine habitat, and sometimes hunting.</li>
<li>Jaguars are the more aquatic hunter by diet; tigers are the other big cat that routinely treats water as normal habitat.</li>
</ul></section>''',
     faq=[("Can tigers swim?", "Yes. Tigers are strong, willing swimmers. They cool off in pools and streams, cross rivers, and sometimes hunt in or beside water."),
          ("How far can a tiger swim?", "San Diego Zoo Wildlife Alliance cites crossings of rivers 6 to 8 km wide, and a report of a tiger about 11 km out to sea. The Smithsonian notes crossings of about 8 km."),
          ("Do tigers like water?", "In hot climates they often do. Larger subspecies commonly rest partly submerged in shaded water for much of the day."),
          ("Do tigers hunt in water?", "They can. They are ambush hunters that take prey near water and have been recorded hunting in water."),
          ("Which big cat is the best swimmer?", "Jaguars are the clearest water specialists for hunting aquatic prey. Tigers are the other big cat that routinely swims long distances across rivers and lakes.")],
     related=[("Tiger facts", "tiger.html"), ("Do jaguars hunt in water?", "blog/do-jaguars-hunt-in-water.html"), ("What do tigers eat?", "blog/what-do-tigers-eat.html"), ("How big is a tiger's territory?", "blog/how-big-is-a-tigers-territory.html"), ("Blog home", "blog/index.html")],
     sources=[SDZG_TIGER_BEHAVIOR, NZP_TIGER_GENERAL, SDZ["tiger"], CSG["tiger"], WWF["tiger"]])

post("how-far-can-a-lion-roar-be-heard", "How Far Can a Lion Roar Be Heard? Distance, Decibels and Why | BigCatWise",
     "A lion's roar can carry about 8 km (5 miles) across open savanna. What the research says about distance, loudness and why lions roar.",
     "How far can a lion roar be heard? About 8 km on open savanna", headline="How far can a lion roar be heard?",
     published="2026-11-05", modified="2026-11-05",
     lead="Under open savanna conditions, a lion's roar can be heard by people about 8 km (5 miles) away. That figure appears in classic big cat references (Sunquist and Sunquist 2002) and in recent summaries of mammal call distance. The roar is also very loud at close range, often cited around 114 decibels, and lions use it to advertise territory, reunite pride members and intimidate rivals.",
     body='''<section class="card"><h2>The short answer</h2>
<p>About 8 km, or 5 miles, is the widely cited maximum hearing distance for a lion roar across open African savanna. IFAW states the same 8 km figure and puts peak loudness near 114 dB. Distance still depends on wind, vegetation, ground, competing noise and whether the listener is a person or another lion.</p></section>
<section class="card"><h2>Where the 8 km figure comes from</h2>
<p>Field workers and acoustic studies repeatedly cite Sunquist and Sunquist (2002) for a human hearing distance of at least 8 km. A 2011 acoustic analysis of lion roars (from Antelope Park, Zimbabwe) used that figure when describing how far enclosure lions could be heard. A later review of mammal call distances in the <i>Journal of Mammalian Evolution</i>, summarised in The Conversation, lists lion sounds travelling about 8 km on a good day in the savanna, with elephant rumbles travelling even farther.</p>
<p>So 8 km is a best case open country figure, not a guarantee in dense bush or near towns.</p></section>
<section class="card"><h2>Why a roar carries so far</h2>
<p>Lions, tigers, leopards and jaguars can roar; snow leopards and cheetahs cannot. Research by Klemuk and colleagues (2011) showed that lion and tiger vocal folds are shaped into flat pads with fatty tissue that vibrate easily at low frequencies. That helps produce a deep, rough roar without extreme lung effort. Low frequency sound also travels farther over open ground than high pitched calls, which is useful for a social cat whose pride members and rivals may be kilometres apart. See <a href="which-big-cats-can-roar.html">which big cats can roar?</a></p></section>
<section class="card"><h2>What lions use the roar for</h2>
<ul>
<li><b>Territory.</b> A roar tells neighbouring lions that a pride or coalition holds this ground.</li>
<li><b>Contact.</b> Pride members that have spread out while hunting can relocate each other at night.</li>
<li><b>Intimidation.</b> Males especially roar to deter rivals before a fight.</li>
</ul>
<p>Roaring is most common around dusk, night and dawn, when sound carries well and lions are active. Our <a href="../lion.html">lion facts</a> and <a href="../behavior.html">behavior</a> pages put this in the wider social context of prides.</p></section>
<section class="card"><h2>How loud is a lion roar?</h2>
<p>Popular science and conservation sources often cite about 114 dB for a close range roar, louder than many power tools. Exact meter readings vary with distance from the animal and the recording gear. What matters for ecology is less the peak decibel number than the combination of loudness and low frequency that lets the signal cross kilometres of savanna.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>About 8 km (5 miles) is the standard open savanna hearing distance cited for a lion roar.</li>
<li>Low frequency vocal fold design helps the roar stay loud over long range.</li>
<li>Lions roar to mark territory, find pride mates and warn rivals.</li>
<li>Real world distance shrinks with wind, trees, hills and human noise.</li>
</ul></section>''',
     faq=[("How far can a lion roar be heard?", "About 8 km (5 miles) across open savanna under good conditions, based on classic references and later mammal call distance reviews."),
          ("How loud is a lion's roar?", "Close range figures are often given around 114 dB. Exact readings vary with distance and equipment."),
          ("Why do lions roar?", "To advertise territory, keep contact with pride members and intimidate rivals, especially at night."),
          ("Can other big cats roar as far?", "Lions are usually described as the loudest. Tigers, leopards and jaguars also roar, but the 8 km figure is specifically tied to lions in open savanna."),
          ("Do female lions roar?", "Yes. Both sexes roar, though male roaring is often more conspicuous in territorial contests.")],
     related=[("Which big cats can roar?", "blog/which-big-cats-can-roar.html"), ("Lion facts", "lion.html"), ("Why do male lions have manes?", "blog/why-do-male-lions-have-manes.html"), ("Big cat behavior", "behavior.html"), ("Blog home", "blog/index.html")],
     sources=[IFAW_LION_FACTS, CONV_MAMMAL_SOUND, KLEMUK, CSG["lion"], NZP["lion"]])

# ---------------------------------------------------------------- 29 CAN LIONS AND TIGERS INTERBREED (added 18 Nov 2026, R11)
post("can-lions-and-tigers-interbreed", "Can Lions and Tigers Interbreed? Ligers and Tigons Explained | BigCatWise",
     "Yes, in captivity. A liger (lion x tigress) grows far larger than either parent; a tigon (tiger x lioness) does not. Why, and why zoos do not breed them.",
     "Can lions and tigers interbreed? Ligers and tigons explained", headline="Can lions and tigers interbreed?",
     published="2026-11-18", modified="2026-11-18",
     lead="Yes, but only where people keep the two species together. A liger, the offspring of a male lion and a female tiger, grows far larger than either parent and is the largest cat alive. A tigon, the offspring of a male tiger and a lioness, does not get that growth boost and stays closer to ordinary lion or tiger size. Both exist only in captivity: accredited zoos in North America do not breed them, and conservation biologists say they have no conservation value.",
     body='''<section class="card"><h2>The short answer</h2>
<div class="tablewrap"><table><thead><tr><th>Hybrid</th><th>Parents</th><th>Size versus parents</th></tr></thead><tbody>
<tr><td>Liger</td><td>Male lion &times; female tiger</td><td>Much larger. Guinness World Records lists Hercules, a male liger at Myrtle Beach Safari, South Carolina, as the largest living cat: 418.2 kg (922 lb), 3.33 m (131 in) long and 1.25 m (49 in) at the shoulder.</td></tr>
<tr><td>Tigon</td><td>Male tiger &times; female lion</td><td>Not larger. Guinness World Records notes that tigons, from the reciprocal cross, are often smaller than ligers and closer to normal lion or tiger size.</td></tr>
</tbody></table></div></section>
<section class="card"><h2>Why do ligers grow so much bigger?</h2>
<p>The leading explanation is genomic imprinting, a process that switches some genes on or off depending on whether they came from the mother or the father, before fertilisation even happens. The Tech Interactive's Ask a Geneticist team explains that in mice, the growth gene <i>Igf2</i> is active only on the copy inherited from the father; the maternal copy is silenced. Lion sperm appears to carry a strong "grow large" signal, which lion eggs normally counteract with an opposing "do not grow too much" signal of their own. Tiger eggs do not carry that same counteracting signal, so when they combine with lion sperm in a liger, the growth signal goes unchecked and the cub grows much larger than either parent.</p>
<p>Run the cross the other way and the effect disappears. A tigon inherits a tiger sperm's imprinting pattern, geared to ordinary tiger growth, combined with a lion egg, so there is no unusual growth signal to begin with. The Tech Interactive's explainer adds that lions live in prides where several males may mate with the same female, so a male lion's genes benefit from pushing his own cubs to grow larger and outcompete half siblings; tigers are solitary and do not face that same competitive pressure, so male tigers carry no comparable "grow large" signal.</p></section>
<section class="card"><h2>Where does this happen?</h2>
<p>Only in captivity. Wild lions live mainly in sub-Saharan Africa, with a single small population in and around Gir forest in Gujarat, India; wild tigers live only in parts of South, Southeast and East Asia and the Russian Far East, and Gir forest is not part of that range. See <a href="../lion.html#range">where lions live</a> and <a href="../tiger.html#range">where tigers live</a>. Because the two species do not share territory anywhere today, ligers and tigons are never found in the wild; every one on record has been bred by people who kept a lion and a tiger together.</p></section>
<section class="card"><h2>Why don't zoos breed them?</h2>
<p>The Association of Zoos and Aquariums, which accredits zoos across North America, does not approve of breeding ligers or other big cat hybrids, and no AZA accredited zoo does so, National Geographic reports. Lion researcher Craig Packer of the University of Minnesota Lion Research Center told the magazine that hybrids have no relevance to conservation, and National Geographic Society conservation scientist Luke Dollar called crossbreeding big cat species unethical.</p>
<p>The Big Cat Sanctuary Alliance's position paper on big cat hybrids states that crossing species has no conservation or education value and lists serious health and welfare problems linked to it, including gigantism and unsustainable growth in ligers, and high neonatal mortality and shortened lifespans in tigons. For these reasons, legitimate sanctuaries that are members of the alliance do not breed hybrid cats, and the animals seen in the media are typically kept at private, for profit attractions rather than accredited zoos or true sanctuaries.</p></section>''',
     faq=[("Can lions and tigers mate in the wild?", "No. Wild lions and wild tigers do not share any territory today, so hybrids such as ligers and tigons occur only where people keep the two species together in captivity."),
          ("Is a liger bigger than a tiger?", "Yes, typically. The largest documented liger, Hercules, weighs 418.2 kg (922 lb), well above the largest reliably recorded wild tigers. Tigons do not show the same size boost."),
          ("Why are ligers so much bigger than tigons?", "Genomic imprinting. A male lion's sperm appears to carry an unchecked growth signal that a tiger egg cannot counteract, producing oversized ligers. The reverse cross, a tigon, does not inherit that unchecked signal."),
          ("Do accredited zoos breed ligers?", "No. The Association of Zoos and Aquariums does not approve of breeding hybrid big cats, and conservation biologists say hybrids have no conservation value.")],
     related=[("Lion facts", "lion.html"), ("Tiger facts", "tiger.html"), ("Big cat comparison table", "compare.html"), ("How long do big cats live?", "blog/how-long-do-big-cats-live.html"), ("Big cat glossary", "glossary.html"), ("Blog home", "blog/index.html")],
     sources=[GWR_LIGER, THETECH_LIGER, NATGEO_HYBRID, BCSA_HYBRID, CSG["lion"], CSG["tiger"]])

# ---------------------------------------------------------------- 30 WHICH BIG CAT BITES THE HARDEST (added 18 Nov 2026, R4)
post("which-big-cat-bites-the-hardest", "Which Big Cat Bites the Hardest? Measured Bite Force Compared | BigCatWise",
     "Skull based studies put tiger and lion canine bite force above 1,500 newtons, but the jaguar bites hardest relative to its size. Bite force compared by species.",
     "Which big cat bites the hardest? Measured bite force compared", headline="Which big cat bites the hardest?",
     published="2026-11-18", modified="2026-11-18",
     lead="In raw force, the tiger and lion bite hardest: a widely cited skull based study estimated their canine bite force above 1,500 newtons. But adjusted for body size, the jaguar comes out on top of the five big cats in that same study, consistent with its unusual habit of killing prey by piercing the skull. A second, more recent study of captive zoo specimens found even higher raw forces and a different order between lion and tiger, a reminder that method and the individual skull measured both matter.",
     body='''<section class="card"><h2>The short answer</h2>
<div class="tablewrap"><table><thead><tr><th>Species</th><th>Estimated body mass</th><th>Canine bite force</th><th>Bite force quotient (size adjusted)</th></tr></thead><tbody>
<tr><td><a href="../lion.html">Lion</a></td><td>294.6 kg</td><td>1,768 N</td><td>112</td></tr>
<tr><td><a href="../tiger.html">Tiger</a></td><td>186.9 kg</td><td>1,525 N</td><td>127</td></tr>
<tr><td><a href="../jaguar.html">Jaguar</a></td><td>83.2 kg</td><td>1,014 N</td><td>137 (highest of the five)</td></tr>
<tr><td><a href="../cheetah.html">Cheetah</a></td><td>29.5 kg</td><td>472 N</td><td>119</td></tr>
<tr><td><a href="../leopard.html">Leopard</a></td><td>43.1 kg</td><td>467 N</td><td>94 (lowest of the five)</td></tr>
</tbody></table></div>
<p class="note">Figures are single specimen, skull based estimates from Wroe, McHenry and Thomason (2005), calculated at the canine teeth using the "dry skull" lever method. The snow leopard was not included in this study.</p></section>
<section class="card"><h2>Why the jaguar punches above its weight</h2>
<p>Bite force quotient (BFQ) adjusts raw bite force for body mass, so a small animal and a large one can be compared fairly; a BFQ of 100 is about average for the sample. In the Wroe, McHenry and Thomason study, the jaguar's BFQ of 137 was the highest of the five big cats measured, ahead of the tiger (127), cheetah (119), lion (112) and leopard (94). That fits the jaguar's reputation as an unusually hard biter for its size: the IUCN Cat Specialist Group describes it as the only big cat that regularly kills prey by piercing the skull with its canines, an adaptation that also lets it crack open the armoured shells of turtles and tortoises. See <a href="../jaguar.html#bite">how a jaguar kills its prey</a>.</p></section>
<section class="card"><h2>Why published numbers do not agree</h2>
<p>A 2024 study of captive zoo specimens at the Warsaw University of Life Sciences, using the same dry skull method on a small sample of lion and Bengal tiger skulls, reported much higher average canine bite forces: about 2,609 N for the lions studied and about 3,375 N for the tigers, reversing the order found by Wroe and colleagues. The authors note that each estimate depends on the particular skulls measured, that the dry skull method is known to underestimate force compared with direct, in vivo measurements in lions and tigers, and that body mass, sex and individual skull shape all affect the result. Both studies agree on the broader pattern: the big cats of the genus <i>Panthera</i> and the jaguar bite far harder, in absolute terms, than the cheetah or leopard, because bite force scales strongly with body size.</p></section>
<section class="card"><h2>What about the snow leopard?</h2>
<p>Neither of the studies above measured a snow leopard specimen, so there is no directly comparable bite force figure for it here. Separate skull and finite element research on the snow leopard's anatomy, published in Science Advances, found that its short, deep skull gives the jaw strong mechanical resistance at the canines, built for a strong but relatively slow bite that suits its main prey, wild mountain sheep and goats. See <a href="../snow-leopard.html">snow leopard facts</a> for more on its build.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Tiger and lion have the highest raw canine bite force among the big cats, estimated above 1,500 newtons in one widely cited study.</li>
<li>Adjusted for body size, the jaguar bites hardest of the five species measured, matching its unusual skull piercing kill method.</li>
<li>A newer study of captive specimens found higher absolute forces and reversed the lion and tiger order, showing results vary with the specimens and method used.</li>
<li>No directly comparable measured bite force exists yet for the snow leopard.</li></ul></section>''',
     faq=[("Which big cat has the strongest bite relative to its size?", "The jaguar. In a widely cited skull based study its bite force quotient of 137 was the highest of the five big cats measured, ahead of the tiger, cheetah, lion and leopard."),
          ("Does a tiger bite harder than a lion?", "Studies disagree. One widely cited study put the lion slightly ahead of the tiger in raw canine bite force; a newer study of different, captive specimens found the tiger ahead of the lion. Both are far harder biters than the leopard or cheetah."),
          ("What is bite force quotient?", "A way to compare bite force fairly across animals of different sizes, calculated from bite force adjusted for body mass. A quotient of 100 is about average for the sample it comes from."),
          ("Why does the jaguar bite so hard for its size?", "The jaguar is the only big cat that regularly kills prey by piercing the skull with its canines, including armoured prey like turtles, which favours a strong bite relative to its body size.")],
     related=[("How a jaguar kills its prey", "jaguar.html#bite"), ("Lion facts", "lion.html"), ("Tiger facts", "tiger.html"), ("Snow leopard facts", "snow-leopard.html"), ("Big cat behavior", "behavior.html"), ("Blog home", "blog/index.html")],
     sources=[WROE2005_BITE, ROZYCKA2024_BITE, SCIADV_SNOWLEOPARD_SKULL, CSG["jaguar"]])

# ---------------------------------------------------------------- 31 WHY CHEETAHS HAVE TEAR MARKS (added 19 Nov 2026, R11/R2)
post("why-do-cheetahs-have-tear-marks", "Why Do Cheetahs Have Black Tear Marks? The Daytime Glare Hypothesis | BigCatWise",
     "Cheetah tear marks may cut sun glare for daytime hunts, zoos and CCF say. That is a hypothesis, not a lab proof. How to spot them vs leopard spots.",
     "Why do cheetahs have black tear marks?", headline="Why do cheetahs have black tear marks?",
     published="2026-11-19", modified="2026-11-19", reviewed="2026-11-19",
     lead="The black lines that run from the inner corner of each cheetah eye down to the mouth are often called tear marks (or malar stripes). Zoos and the Cheetah Conservation Fund describe them as a way to cut sun glare so a daytime hunter can keep its eyes on prey. That glare idea is a widely repeated hypothesis, not a result that has been proven in a controlled experiment, and the Smithsonian National Zoo itself phrases it carefully as something the marks <i>may</i> do.",
     body='''<section class="card"><h2>What are cheetah tear marks?</h2>
<p>On every wild cheetah, a dark stripe of fur runs from the inner corner of each eye along the side of the muzzle to the mouth. San Diego Zoo Wildlife Alliance notes that cheetahs are the only cats with these black facial marks, which it also calls malar stripes. Together with solid round body spots (not rosettes) and a small, rounded head, the marks are one of the fastest ways to separate a cheetah from a <a href="leopard-vs-jaguar-vs-cheetah.html">leopard or jaguar</a>.</p>
<p>The marks are part of the coat pattern, not wounds or staining. They show on adults and cubs, and they are present on both sides of the face.</p></section>
<section class="card"><h2>What do the sources say they are for?</h2>
<p>The leading explanation is glare reduction. Smithsonian's National Zoo and Conservation Biology Institute writes that the dark tear marks beneath each eye <b>may</b> aid hunting by minimising the sun's glare, and that they may also help with intimidation. The Cheetah Conservation Fund's fact materials put the same idea in everyday terms: the marks reduce sun glare so cheetahs can see clearly over long distances, comparing the effect to the black grease athletes put under their eyes.</p>
<p>That framing matches how cheetahs hunt. Unlike lions, leopards and hyenas, which are often most active at night or in low light, cheetahs hunt mainly by day on open plains and grassland. Daytime hunting helps them avoid larger competitors, but it also means they often track prey under bright sky. CCF Canada's eyesight explainer links the tear marks to that daytime niche: other large African cats mainly hunt when the sun is not a problem, while cheetahs need clear vision in glare.</p>
<p class="note">Important: glare reduction is what these organisations propose. We have not found a peer reviewed experiment that measures how much the marks change retinal glare or hunting success. Treat it as a plausible, widely cited hypothesis, not as a settled laboratory fact.</p></section>
<section class="card"><h2>How tear marks fit the rest of cheetah vision</h2>
<p>Tear marks sit alongside other daytime hunting adaptations. The Smithsonian cheetah page notes elongated retinal foveas that give a sharp, wide angle view, and a flat face that places the eyes for strong binocular vision. CCF Canada adds that cheetah retinas have more cone cells (better for daylight colour and detail) and fewer rod cells than other cats, and that a horizontal streak of photoreceptors helps them scan the horizon of open habitats. High set eyes and a reported field of view around 210 degrees help a cheetah watch a herd from a mound before the sprint starts.</p>
<p>None of those traits prove the tear marks work as anti glare paint. They do show why a daytime sprinter would benefit from any feature that keeps the eyes working in bright light. For how the sprint itself works, see <a href="how-fast-is-a-cheetah.html">how fast is a cheetah?</a> and <a href="../cheetah.html#hunting">how cheetahs hunt</a>.</p>
<div class="compare-box" id="check-another"><h3>Check another spotted cat</h3>
<p>Tear marks plus solid spots almost always mean cheetah. Empty rosettes usually mean leopard; dotted rosettes and a heavy head usually mean jaguar.</p>
<ul>
<li><a href="leopard-vs-jaguar-vs-cheetah.html">Leopard vs jaguar vs cheetah</a></li>
<li><a href="../which-big-cat-is-it.html">Which big cat is it? ID guide</a></li>
<li><a href="../compare.html#row-cheetah">Compare all six big cats</a></li>
</ul></div></section>
<section class="card"><h2>Why other big cats lack them</h2>
<p>Lions, tigers, leopards, jaguars and snow leopards do not wear matching eye to mouth tear stripes. That fits their hunting styles: most rely more on night or twilight activity, cover and ambush than on long, sunlit chases across open ground. A leopard's face has small spots; a jaguar's head is broad and heavy; neither shows the cheetah's continuous dark stripe from eye to mouth. Spot pattern and face shape remain the practical field marks even when lighting is poor.</p></section>
<section class="card"><h2>Key takeaways</h2><ul>
<li>Cheetah tear marks (malar stripes) run from each eye to the mouth and are unique among cats.</li>
<li>Zoos and the Cheetah Conservation Fund present glare reduction for daytime hunting as the main function.</li>
<li>Smithsonian phrases the glare role as something the marks <i>may</i> do; it is a hypothesis, not a measured proof.</li>
<li>Combined with solid spots and a slim build, tear marks are a reliable ID cue against leopards and jaguars.</li></ul>
<p>More species context on our <a href="../cheetah.html">cheetah facts</a> page and the <a href="../behavior.html#hunting">behavior hub</a>.</p></section>''',
     faq=[("Do tear marks reduce glare?", "That is the leading hypothesis. Smithsonian says the marks may minimise sun glare while hunting; the Cheetah Conservation Fund describes the same glare reducing role. It has not been proven in a controlled experiment."),
          ("Are cheetah tear marks unique?", "Yes among cats. San Diego Zoo Wildlife Alliance states that cheetahs are the only cats with black tear marks (malar stripes) on the face."),
          ("How do I tell a cheetah from a leopard by the face?", "Look for continuous black lines from eye to mouth and a small rounded head on the cheetah. Leopards lack those tear stripes and have a face covered in small spots, with empty rosettes on the body."),
          ("Why would a cheetah need anti glare marks?", "Cheetahs hunt mainly by day on open ground, when sun glare is a real problem, partly to avoid night active lions and hyenas. Daytime vision adaptations are a theme across cheetah eyesight research.")],
     related=[("Cheetah facts", "cheetah.html"), ("How fast is a cheetah?", "blog/how-fast-is-a-cheetah.html"), ("Leopard vs jaguar vs cheetah", "blog/leopard-vs-jaguar-vs-cheetah.html"), ("Why do so few cheetah cubs survive?", "blog/why-do-so-few-cheetah-cubs-survive.html"), ("Do cheetahs abandon hunts because they overheat?", "blog/do-cheetahs-abandon-hunts-because-they-overheat.html"), ("Big cat behavior", "behavior.html")],
     sources=[NZP["cheetah"], CCF_FACTS, CCF_EYESIGHT, CCF_FACTSHEET, SDZ["cheetah"], CSG["cheetah"]])

import kept_posts  # noqa: E402  HTML articles that were not registered in the builder
import live_posts  # noqa: E402  articles that were on the live site but missing from this repo

# ---------------------------------------------------------------- BLOG INDEX
add("blog/index.html", "BigCatWise Blog: Answers to Big Cat Questions | BigCatWise",
    "Sourced answers to big cat questions: which cats roar, why lions live in prides, cheetah speed, tiger territory, leopards in trees and more.",
    "BigCatWise blog", kind="page", headline="Blog",
    lead="In depth, sourced answers to specific questions about big cats. New posts are added when there is something genuinely useful to say.",
    body='<div class="grid">' + "".join('<a class="tile" href="%s">%s<h3>%s</h3><p>%s</p></a>' % (p.path.split("/")[1], post_thumb(p.path, "../"), p.headline, p.description) for p in POSTS) + '</div>',
    related=[("Compare big cats", "compare.html"), ("Big cat FAQ", "faq.html")], priority="0.7")
