# ---------------- 30 Nov 2026 competitor watch quick win: YARN COLOUR PALETTE GENERATOR ----------------
# Executed from build.py after sleevedec.py (shares page(), top(), href(), e(), AD).
# Demand: COMPETITOR WATCH 26-30 Nov (DEMAND.md): The Loopy Lamb lists a crochet colour palette generator first on its tools page; open gap since 26 Nov.
# Better than theirs: value (light/dark) check in greyscale with a 'these two will blur' warning, blanket + granny square preview,
# shareable link, saved palettes, and one tap to send the colours to our stripe generator. Pure colour maths, wording our own. JS in assets/app.js (pg-*).

pg_faq = [
    ("How do I pick colours that go together for a crochet blanket?", "Start from one colour you love, pick a colour scheme (analogous for calm, complementary for bold, triadic for playful), then make sure the colours run from light to dark. The generator does all three and warns you when two colours have the same lightness."),
    ("What is the 60-30-10 rule for yarn colours?", "Use your main colour for about 60% of the project, a second colour for about 30% and an accent for about 10%. It keeps a blanket from looking busy, and the accent pops more because there is less of it."),
    ("Why do my colours look muddy together?", "Usually because they are all the same lightness. Take a black and white photo of the yarn: if two balls look the same grey, they will blur together in stripes or squares. Swap one for a lighter or darker shade."),
    ("How many colours should a granny square blanket have?", "Three to five is easy to plan and still looks colourful. A scrappy blanket can use 8 or more, often held together by one joining colour, like cream or charcoal, that surrounds every square."),
    ("Can I use the palette in the stripe generator?", "Yes. Press 'Use in stripe generator' and your colours load there, ready for random, Fibonacci or even stripes."),
    ("Will the colours on screen match my yarn?", "Not exactly: screens and dye lots vary. Use the palette as a guide, then hold the real skeins together in daylight before you buy."),
]

_pg_h = ''.join(f'<option value="{v}"{" selected" if v == "analogous" else ""}>{n}</option>' for v, n in (
    ("analogous", "Analogous (neighbours: calm)"), ("complementary", "Complementary (opposites: bold)"), ("split", "Split complementary (bold, softer)"),
    ("triadic", "Triadic (three apart: playful)"), ("tetradic", "Square (four apart: lively)"), ("mono", "One colour, light to dark")))
_pg_m = ''.join(f'<option value="{v}"{" selected" if v == "base" else ""}>{n}</option>' for v, n in (
    ("base", "Like my starting colour"), ("pastel", "Soft pastel"), ("earthy", "Muted and earthy"), ("bright", "Bright and saturated"), ("deep", "Deep and moody"), ("winter", "Winter (icy and cool)"), ("autumn", "Autumn (warm and rich)")))

pg = top("Yarn colour palette generator", "Pick one yarn colour you love and get a palette that goes with it, for a blanket, granny squares or stripes. Lock the colours you like, shuffle the rest, and check that they won't blur together before you buy the yarn.", "Colour palette generator") + f'''
<section style="padding-top:10px"><div class="wrap">
<div class="quick"><strong>Quick answer:</strong> choose a starting colour and a colour scheme, and the generator builds a 3 to 6 colour palette around it, spread from light to dark so every colour stands out. Lock any colour you want to keep, press <strong>Shuffle</strong> for new ideas, and read the <strong>value check</strong>: it shows the palette in black and white and warns you when two colours have almost the same lightness, which is the main reason yarn colours look muddy together.</div></div></section>
<section style="padding-top:0"><div class="wrap tool">
<div class="sheet">
<div class="field"><label for="pg-base">Starting colour</label><div class="sg-col"><input type="color" id="pg-base" value="#2f8f8a" aria-label="Starting colour"><span class="note" id="pg-basename">teal</span></div></div>
<div class="row2"><div class="field"><label for="pg-h">Colour scheme</label><select id="pg-h">{_pg_h}</select></div>
<div class="field"><label for="pg-n">How many colours?</label><select id="pg-n"><option>3</option><option>4</option><option selected>5</option><option>6</option></select></div></div>
<div class="field"><label for="pg-m">Mood</label><select id="pg-m">{_pg_m}</select></div>
<div class="field"><label><input type="checkbox" id="pg-v" checked> Spread from light to dark (recommended)</label></div>
<div class="field"><label>Your palette</label><div class="pg-sw" id="pg-sw"></div><p class="note" style="margin:6px 0 0">Tap a swatch to change it by hand. Locked colours stay when you shuffle.</p></div>
<div class="btns" style="margin-top:8px"><button type="button" class="btn" id="pg-go">Shuffle</button><button type="button" class="btn ghost" id="pg-sg">Use in stripe generator</button><button type="button" class="btn ghost" id="pg-copy">Copy link</button><button type="button" class="btn ghost" id="pg-save">Save palette</button></div>
<div id="pg-saved"></div>
</div>
<div class="result" aria-live="polite"><figure class="co-fig" style="margin:0 0 12px"><svg id="pg-svg" viewBox="0 0 300 150" role="img" aria-label="Your palette as a striped blanket and a granny square, in colour and in black and white"></svg><figcaption class="note">Top: a striped blanket and a granny square in your colours. Bottom: the same in black and white, the way your eye reads contrast.</figcaption></figure><div id="pg-out"></div></div>
</div></section>
{AD.format("pg-mid")}
<section style="padding-top:0"><div class="narrow prose">
<h2>How do I choose yarn colours that go together?</h2>
<p>Start with the one colour you're sure about: the skein you fell for, the colour of the sofa the blanket is for, or the recipient's favourite. Then pick how adventurous you want to be. Colours that sit next to each other on the colour wheel (analogous) look calm and grown-up. Opposites (complementary) look bold and bright. Three evenly spaced colours (triadic) look cheerful, which suits baby blankets and toys. The generator works out the matching hues for you, so all you choose is the feel.</p>
<h2>Why does lightness matter more than colour?</h2>
<p>Your eye reads stitches by light and dark first and by hue second. Two colours that look very different on the shelf, like a mid red and a mid green, can turn into one flat band when they sit next to each other in a blanket, because they're the same lightness. That's why the generator draws your palette in black and white too and flags any pair that's too close. The fix is easy: keep the hue, but pick a lighter or darker shade of it.</p>
<h2>How much of each colour should I use?</h2>
<p>An easy rule is 60-30-10: about 60% main colour, 30% second colour and 10% accent. In a granny square blanket the main colour is often the last round and the joining yarn, which ties scrappy centres together. In stripes, give the boldest colour the narrowest stripes. Once you know your project's total yarn, the <a href="{href("stripe-generator.html")}">stripe generator</a> splits it between the colours for you.</p>
<h2>Which colour schemes work best for blankets?</h2>
<ul><li><strong>Calm living-room throw:</strong> analogous or one colour light to dark, with the "muted and earthy" mood.</li>
<li><strong>Baby blanket:</strong> soft pastel with a triadic scheme, plus one cream or white to rest the eye.</li>
<li><strong>Christmas or winter:</strong> the winter mood with a complementary scheme gives icy blues with a warm red or gold accent.</li>
<li><strong>Granny squares from leftovers:</strong> any scheme for the centres, then one strong neutral (cream, grey or navy) for every outer round.</li>
<li><strong>Temperature blanket:</strong> a wide spread from cold to hot hues; plan it day by day with the <a href="{href("temperature-blanket-planner.html")}">temperature blanket planner</a>.</li></ul>
<h2>Will the screen colours match real yarn?</h2>
<p>Close, but not exact. Screens show colour differently, yarn has texture and shadow, and dye lots vary. Use the hex codes and names as a shopping guide, then hold the real skeins together in daylight. A quick black and white phone photo of the skeins gives you the same value check as the tool.</p>
<div class="callout"><strong>Next steps:</strong> send your colours to the <a href="{href("stripe-generator.html")}">random stripe generator</a>, work out yarn with the <a href="{href("blanket-size-calculator.html")}">blanket size calculator</a>, plan squares with the <a href="{href("granny-square-blanket-calculator.html")}">granny square blanket calculator</a>, and learn neat colour changes in <a href="{href("how-to-change-colors-in-crochet.html")}">how to change colours in crochet</a>.</div>
</div></section>'''

page("yarn-color-palette-generator.html", "Yarn Colour Palette Generator for Crochet + Knitting (Free) | Purl & Paper",
     "Free yarn colour palette generator for crochet and knitting: pick a colour, get a palette that goes with it, check light and dark contrast, send it to the stripe generator.",
     pg, pg_faq, "Colour palette generator", app_name="Yarn colour palette generator")
