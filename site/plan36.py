# ---------------- 30 Nov 2026 run 36: SEWING TERMS GLOSSARY (A-Z with filter + pattern sentence decoder) ----------------
# Executed from build.py after plan35.py (shares page(), top(), href(), e(), SHOP, SHOP_FOR, _svg12, _T12, colours from plan13).
# Indexing-first rule (DEMAND.md 29 Nov): this is the run's only NEW page; the rest of the run improves existing pages
# (Christmas kids/advent shop boxes with two live products that were missing from SHOP, internal links into the new page).
# Demand: R22 daily radar 30 Nov ('sewing' autocomplete #4 'sewing terms'), U3 run 35 and SERP 30 Nov 'sewing terms glossary for
# beginners': textilelearner, WeAllSew x2, SewGuide x2, FaveCrafts sewing dictionary, The Creative Curator, LoveCrafts x3, National
# Sewing Circle, Sew Creative Lounge, Sallie Tomato A-Z, UKY extension PDF, YourDictionary 25 terms. All are long static lists;
# none can be filtered by topic or searched, and none explains the words in a pattern line you paste. Ours does both.
# Definitions are our own plain-English wording of standard dressmaking terms (checked against the glossaries above, which agree;
# 5/8 in (1.5 cm) is the usual seam allowance on Big 4 US patterns, 1/4 in in quilting). Drawings are our own. JS in assets/app.js (st-*).

ST_CATS = [("fabric", "Fabric and grain"), ("cut", "Cutting and marking"), ("seam", "Stitches and seams"),
           ("shape", "Shaping and fit"), ("finish", "Edges and finishing"), ("tool", "Tools and notions"), ("pattern", "Pattern words")]

ST = [
 ("Appliqué", "finish", "A fabric shape sewn on top of another fabric as decoration, by hand or with a zigzag or satin stitch."),
 ("Backstitch (backtack)", "seam", "A few stitches sewn in reverse at the start and end of a machine seam so it can't unravel. By hand, backstitch is a strong stitch that looks like a machine line."),
 ("Basting (tacking)", "seam", "Long, loose temporary stitches that hold layers together until the real seam is sewn. They're pulled out afterwards. UK patterns call it tacking."),
 ("Bias", "fabric", "Any direction that runs diagonally across the grain. True bias is 45 degrees to the selvage and is the stretchiest direction in a woven fabric."),
 ("Bias binding (bias tape)", "finish", "Strips of fabric cut on the bias, usually folded, that wrap around a raw edge to finish it. Cut on the bias so it bends smoothly round curves."),
 ("Blind hem", "finish", "A hem stitched so the thread barely shows on the right side, by hand or with a blind hem foot."),
 ("Bobbin", "tool", "The small spool under the needle plate that holds the lower thread on a sewing machine."),
 ("Bodice", "pattern", "The part of a garment between the shoulders and the waist."),
 ("Bust point (apex)", "shape", "The fullest point of the bust, marked on patterns so darts can point towards it."),
 ("Casing", "finish", "A tunnel of fabric, often a folded-over edge, that holds elastic or a drawstring."),
 ("Clip (clip curves)", "finish", "Small snips into the seam allowance of an inward curve, almost to the stitching, so it can spread and lie flat when turned."),
 ("Crosswise grain (weft)", "fabric", "The threads that run from selvage to selvage, across the width of the fabric. It has a little more give than the lengthwise grain."),
 ("Cutting layout", "cut", "The diagram in a pattern that shows how to arrange the pieces on your fabric for your size and fabric width."),
 ("Dart", "shape", "A folded, stitched wedge that shapes flat fabric round a curve such as the bust, waist or hips. It's sewn from the wide end to a point."),
 ("Directional fabric (nap)", "fabric", "Fabric with a print, pile or shine that looks different one way up, such as velvet, corduroy or a one-way print. Cut every piece facing the same way."),
 ("Ease", "shape", "Extra room built into a pattern beyond your body measurements so you can move. Wearing ease is for comfort; design ease adds style, like a loose fit."),
 ("Easing in", "shape", "Fitting a slightly longer edge to a shorter one without tucks, as when setting in a sleeve. Sew a line of long stitches and pull gently to spread the fullness."),
 ("Edgestitch", "seam", "A line of stitching very close to an edge or seam, about 1/16 to 1/8 in (2 to 3 mm) away, to hold it flat and give a crisp finish."),
 ("Facing", "finish", "A piece of fabric sewn to a raw edge, such as a neckline or armhole, then turned to the inside to finish it neatly."),
 ("Fat quarter", "fabric", "A quilting cut made by cutting a yard (or metre) in half both ways, about 18 x 22 in (or 50 x 55 cm). See our fat quarter calculator."),
 ("Finger press", "finish", "Pressing a seam or fold flat with your fingers instead of an iron, for a quick temporary crease."),
 ("Fold line", "cut", "A line on a pattern piece that must go on the folded edge of the fabric, so you cut one piece that opens out to twice the width."),
 ("French seam", "seam", "A seam sewn twice, first wrong sides together and then right sides together, so the raw edges are sealed inside. Good for sheer fabric."),
 ("Fusible interfacing", "tool", "Interfacing with glue on one side that you iron onto fabric. Sew-in interfacing is stitched in instead."),
 ("Gathering", "shape", "Pulling fabric up on long stitches into soft folds so a wide piece fits a shorter one, as in a gathered skirt."),
 ("Grainline", "cut", "The long arrow on a pattern piece. Lay it parallel to the selvage so the piece hangs straight."),
 ("Gusset", "shape", "A small extra piece set into a seam to add room or shape, often at an underarm or crotch."),
 ("Hem", "finish", "The finished bottom edge of a garment or project, usually folded up once or twice and stitched."),
 ("Hem allowance", "finish", "The extra length below the finished line that folds up to make the hem."),
 ("Interfacing", "tool", "A layer added to the wrong side of fabric to make areas like collars, cuffs and button bands firmer."),
 ("Lengthwise grain (warp)", "fabric", "The threads that run parallel to the selvage, along the length of the fabric. It's the strongest, most stable direction."),
 ("Lining", "finish", "A second layer of fabric that covers the inside of a garment or bag, hiding the seams and helping it slide on."),
 ("Mitre (miter)", "finish", "A neat 45-degree join at a corner, as on a quilt binding or a hemmed corner of a napkin."),
 ("Muslin (toile)", "shape", "A test version of a garment made from cheap fabric to check the fit before cutting the real fabric. Muslin is also a plain cotton fabric."),
 ("Notch", "cut", "A small triangle or line on a pattern edge that you match to a notch on another piece so seams line up. Cut notches out, or snip a tiny cut into the allowance."),
 ("Notions", "tool", "All the small extras a pattern needs besides fabric: thread, zips, buttons, elastic, interfacing, hooks and so on."),
 ("Overcast stitch", "finish", "Stitches that wrap over a raw edge to stop it fraying, by hand or with a machine zigzag or overcast foot."),
 ("Pinking", "finish", "Cutting a raw edge with zigzag-bladed pinking shears so it frays less."),
 ("Pivot", "seam", "Turning the fabric at a corner with the needle down so the stitching makes a sharp turn without a gap."),
 ("Pleat", "shape", "A fold of fabric pressed or stitched in place to control fullness. Knife, box and inverted pleats are the common kinds."),
 ("Pre-wash (pre-shrink)", "fabric", "Washing and drying fabric the way you'll wash the finished item, before cutting, so it shrinks now and not after sewing."),
 ("Presser foot", "tool", "The part of a sewing machine that holds fabric flat against the feed dogs while you sew. Swap it for special feet like a zipper foot."),
 ("Press (pressing)", "finish", "Lifting and lowering the iron onto the fabric instead of sliding it, so seams set flat without stretching. Press each seam before crossing it with another."),
 ("Raw edge", "fabric", "A cut edge of fabric that hasn't been finished, so it can fray."),
 ("Right side (RS)", "fabric", "The front of the fabric, the side meant to show. Printed fabric is brighter on the right side."),
 ("Right sides together (RST)", "seam", "Placing two pieces face to face so the seam ends up on the inside when you turn them out."),
 ("Rotary cutter", "tool", "A round-bladed cutter used with a self-healing mat and a clear ruler to cut straight lines fast, especially in quilting."),
 ("Satin stitch", "seam", "Very close zigzag (or hand) stitches that form a smooth solid band, used for appliqué edges and embroidery."),
 ("Seam", "seam", "The line of stitching that joins two pieces of fabric."),
 ("Seam allowance (SA)", "seam", "The fabric between the cut edge and the stitching line. Most US dressmaking patterns use 5/8 in (1.5 cm); quilting uses 1/4 in. Always check your pattern."),
 ("Seam finish", "finish", "Any method that stops seam allowances fraying: zigzag, overlocking (serging), pinking, a French seam, a flat-felled seam or binding."),
 ("Seam ripper (unpicker)", "tool", "A small forked tool with a blade for cutting stitches to undo a seam."),
 ("Selvage (selvedge)", "fabric", "The tightly woven finished edges that run down both long sides of a woven fabric. They don't fray and often carry the maker's name."),
 ("Serger (overlocker)", "tool", "A machine that sews a seam, trims it and wraps the edge in thread in one pass, giving a stretchy, fray-proof finish."),
 ("Shank button", "tool", "A button with a loop on the back instead of holes. A sew-through button needs a thread shank so it sits on top of thick fabric."),
 ("Slip stitch (ladder stitch)", "seam", "A nearly invisible hand stitch used to close an opening, such as the turning gap in a cushion or toy, or to hem."),
 ("Stay stitching", "seam", "A line of stitching just inside the seam line, sewn on a single layer before assembly, to stop curved or bias edges such as necklines stretching."),
 ("Stitch in the ditch", "seam", "Stitching right in the groove of an existing seam on the right side, so it hides, to hold a facing, binding or quilt layers in place."),
 ("Stitch length", "seam", "How long each machine stitch is, in millimetres. About 2.5 mm is normal sewing; 4 to 5 mm is for basting and gathering."),
 ("Topstitch", "seam", "A line of stitching on the right side, usually 1/4 in (6 mm) from an edge or seam, that shows and holds things flat. It can be decorative, in a contrast thread."),
 ("Tracing wheel", "tool", "A wheel with teeth or a smooth edge that you roll over dressmaker's carbon paper to transfer pattern markings onto fabric."),
 ("Trim (grade)", "finish", "Cutting seam allowances narrower to reduce bulk. Grading means trimming each layer to a different width so no ridge shows."),
 ("Turn out (turn right side out)", "finish", "Pulling a sewn piece through its opening so the right sides face out and the seams are hidden."),
 ("Understitch", "finish", "Stitching a facing or lining to its seam allowances, close to the seam, so it rolls to the inside and doesn't peek out."),
 ("Walking foot", "tool", "A presser foot with its own feed teeth that moves the top layer along with the bottom, so thick layers and quilts don't shift."),
 ("Wrong side (WS)", "fabric", "The back of the fabric, the side that faces inwards on the finished item."),
 ("Yardage", "pattern", "How much fabric you need, given in yards or metres on the pattern envelope for each size and fabric width. Our fabric yardage calculator works it out."),
 ("Zigzag stitch", "seam", "A machine stitch that goes side to side. Used to finish raw edges, sew stretch fabric and attach elastic."),
 ("Zipper foot", "tool", "A narrow presser foot that lets the needle stitch right next to zip teeth or piping."),
 ("Bias cut", "cut", "Cutting a pattern piece with its grainline at 45 degrees to the selvage, so it drapes and stretches, as in a bias-cut skirt."),
 ("Clip and notch", "finish", "On curves: clip inward curves and cut small wedges (notches) out of outward curves, so the seam lies flat when turned."),
 ("Cut 2 (cut 1 pair)", "cut", "Pattern instruction to cut two of a piece, usually from folded fabric so you get a left and a right."),
 ("Cut on fold (place on fold)", "cut", "Put the marked edge of the pattern on the folded edge of fabric and don't cut along it."),
 ("Dressmaker's chalk / marking pen", "tool", "Tools for drawing pattern marks on fabric that brush, wash or fade away. Test on a scrap first."),
 ("Feed dogs", "tool", "The little metal teeth under the presser foot that move fabric through the machine. Lower them for free-motion sewing."),
 ("Flat-felled seam", "seam", "A strong, flat seam where one allowance is trimmed and the other folds over it and is stitched down, as on jeans and shirt side seams."),
 ("Hand (drape)", "fabric", "How fabric feels and falls. Patterns list fabrics with the right drape, such as soft rayon for a flowy dress or firm denim for trousers."),
 ("Knit fabric", "fabric", "Fabric made from looped yarn, like a T-shirt, that stretches. Sew it with a stretch or ballpoint needle and a stretch or zigzag stitch."),
 ("Woven fabric", "fabric", "Fabric made from threads crossing at right angles, like cotton poplin or denim. It frays at cut edges and stretches only on the bias."),
 ("Interlining / underlining", "finish", "A layer cut the same as the outer fabric and treated as one with it, to add body, warmth or opacity."),
 ("Lengthen/shorten line", "shape", "Double lines on a pattern piece where you can add or remove length without changing the shape."),
 ("Pattern size vs ready-to-wear size", "pattern", "Sewing pattern sizes run smaller than shop sizes, so choose by your body measurements on the envelope, not your usual size."),
 ("Finished garment measurements", "pattern", "The size of the sewn garment, often printed on the pattern tissue. Compare it with your body to see how much ease you'll have."),
 ("Interfacing weight", "tool", "Interfacing comes in light, medium and heavy weights. Choose one the same weight as your fabric or lighter."),
 ("Box corner (boxed corner)", "shape", "A flat base made by stitching across the corner triangle of a bag or pouch so it stands up."),
 ("Piping", "finish", "A fabric-covered cord sewn into a seam as a decorative edge, as on cushions."),
 ("Quarter inch foot", "tool", "A presser foot whose edge is exactly 1/4 in from the needle, for accurate quilting seams."),
]
ST.sort(key=lambda t: t[0].lower())
_st_cat = dict(ST_CATS)


def _st_grain_svg():
    g = (f'<rect x="20" y="24" width="200" height="140" fill="#f6efe2" stroke="{_INK}" stroke-width="1.4"/>'
         + "".join(f'<line x1="{24 + i * 10}" y1="26" x2="{24 + i * 10}" y2="162" stroke="#e6dcc8" stroke-width="1"/>' for i in range(20))
         + f'<rect x="20" y="24" width="200" height="10" fill="{_TEAL}" opacity=".55"/><rect x="20" y="154" width="200" height="10" fill="{_TEAL}" opacity=".55"/>'
         + f'<line x1="40" y1="94" x2="200" y2="94" stroke="{_BERRY}" stroke-width="2.4" marker-end="url(#sta)" marker-start="url(#sta)"/>'
         + f'<line x1="120" y1="44" x2="120" y2="146" stroke="{_GOLD}" stroke-width="2.4" marker-end="url(#sta)" marker-start="url(#sta)"/>'
         + f'<line x1="60" y1="146" x2="160" y2="46" stroke="{_INK}" stroke-width="2" stroke-dasharray="5 4"/>'
         + '<path d="M220 24 l6 6 l-6 6 l6 6 l-6 6 l6 6 l-6 6 l6 6 l-6 6 l6 6 l-6 6 l6 6 l-6 6 l6 6 l-6 6 l6 6 l-6 6 l6 6 l-6 6 l6 6 l-6 6 l6 6 l-6 6" fill="none" stroke="#9aa3b5" stroke-width="1"/>'
         + f'<text x="24" y="20" {_T12}>selvage</text><text x="24" y="180" {_T12}>selvage</text>'
         + f'<text x="150" y="88" {_T12} fill="{_BERRY}">lengthwise grain</text><text x="126" y="58" {_T12}>crosswise</text>'
         + f'<text x="64" y="134" {_T12} transform="rotate(-45 64 134)">true bias 45°</text><text x="232" y="96" {_T12}>raw</text><text x="232" y="110" {_T12}>edge</text>')
    defs = f'<defs><marker id="sta" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="{_INK}"/></marker></defs>'
    return _svg12(defs + g, "Diagram of woven fabric: selvages along the top and bottom edges, the lengthwise grain parallel to them, the crosswise grain across, true bias at 45 degrees and a cut raw edge on the right", vb="0 0 280 190")


def _st_seam_svg():
    g = (f'<rect x="30" y="40" width="210" height="46" fill="#f3c9d9" stroke="{_INK}" stroke-width="1.4"/>'
         f'<rect x="30" y="86" width="210" height="46" fill="#cfe6e3" stroke="{_INK}" stroke-width="1.4"/>'
         f'<line x1="30" y1="62" x2="240" y2="62" stroke="{_INK}" stroke-width="2" stroke-dasharray="7 4"/>'
         f'<line x1="250" y1="40" x2="250" y2="62" stroke="{_BERRY}" stroke-width="2"/><line x1="245" y1="40" x2="255" y2="40" stroke="{_BERRY}" stroke-width="2"/><line x1="245" y1="62" x2="255" y2="62" stroke="{_BERRY}" stroke-width="2"/>'
         f'<text x="34" y="34" {_T12}>raw edges lined up (right sides together)</text>'
         f'<text x="34" y="56" {_T12}>seam allowance</text><text x="34" y="78" {_T12}>stitching line</text>'
         f'<text x="34" y="150" {_T12}>5/8 in (1.5 cm) garments · 1/4 in quilting</text>'
         f'<text x="34" y="104" {_T12}>the rest of the piece</text>')
    return _svg12(g, "Two fabric pieces laid right sides together with their raw edges matched along the top; a dashed stitching line runs parallel to the edge and the gap between them is labelled seam allowance", vb="0 0 280 160")


_st_seg = '<button type="button" data-v="all" aria-pressed="true">All</button>' + "".join(f'<button type="button" data-v="{k}" aria-pressed="false">{e(n)}</button>' for k, n in ST_CATS)
_st_letters = sorted({t[0][0].upper() for t in ST})
_st_dl = ""
for _L in _st_letters:
    _st_dl += f'<h3 class="st-l" id="st-{_L}">{_L}</h3><dl class="st-dl">'
    for _t, _c, _d in [x for x in ST if x[0][0].upper() == _L]:
        _st_dl += f'<div class="st-it" data-c="{_c}"><dt>{e(_t)} <span class="st-tag">{e(_st_cat[_c])}</span></dt><dd>{e(_d)}</dd></div>'
    _st_dl += "</dl>"
_st_js = json.dumps([[t.split(" (")[0].split(" / ")[0], t, d] for t, _, d in ST] + [["RST", "Right sides together (RST)", ""], ["WS", "Wrong side (WS)", ""], ["RS", "Right side (RS)", ""], ["SA", "Seam allowance (SA)", ""], ["tacking", "Basting (tacking)", ""], ["selvedge", "Selvage (selvedge)", ""], ["overlock", "Serger (overlocker)", ""], ["toile", "Muslin (toile)", ""], ["grade", "Trim (grade)", ""], ["clip", "Clip (clip curves)", ""], ["notches", "Notch", ""], ["darts", "Dart", ""], ["gather", "Gathering", ""], ["baste", "Basting (tacking)", ""], ["press", "Press (pressing)", ""], ["on the fold", "Cut on fold (place on fold)", ""], ["bias tape", "Bias binding (bias tape)", ""], ["serge", "Serger (overlocker)", ""], ["edge stitch", "Edgestitch", ""], ["top stitch", "Topstitch", ""], ["topstitching", "Topstitch", ""], ["understitching", "Understitch", ""], ["pleats", "Pleat", ""], ["hemline", "Hem", ""]])

st = top("Sewing terms: an A to Z glossary for beginners", f"{len(ST)} sewing words explained in plain English, from basting and bias to understitching and zigzag. Filter by topic, search the list, or paste a line from your pattern and we'll explain every sewing term in it.", "Sewing terms") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> the sewing terms beginners meet first are <strong>right side and wrong side</strong> (the front and back of the fabric), <strong>right sides together</strong> (face to face, so the seam ends up inside), <strong>seam allowance</strong> (the gap between the cut edge and the stitching, usually 5/8 in or 1.5 cm on garment patterns and 1/4 in in quilting), <strong>selvage</strong> (the finished long edge of the fabric), <strong>grainline</strong> (the pattern arrow you lay parallel to the selvage), <strong>basting</strong> (long temporary stitches), <strong>backstitch</strong> (a few reverse stitches to lock a seam) and <strong>press</strong> (iron each seam flat as you go).</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Pattern sentence decoder</h3>
<div class="field"><label for="st-in">Paste a line from your sewing pattern</label><textarea id="st-in" rows="3">With right sides together, stitch the side seams with a 5/8 in seam allowance. Clip the curves, press the seam open and understitch the facing.</textarea></div>
<p class="hint">We'll find every sewing term in it and explain it. Nothing you type leaves your device.</p>
</div><div class="result" aria-live="polite" id="st-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<div class="gq-figs"><figure class="gq-fig"><div>{_st_grain_svg()}<figcaption><strong>Grain, selvage and bias.</strong> Our own drawing of a piece of woven fabric.</figcaption></div></figure>
<figure class="gq-fig"><div>{_st_seam_svg()}<figcaption><strong>Seam allowance.</strong> Two pieces right sides together, stitched a set distance from the edge.</figcaption></div></figure></div>
<h2>All sewing terms, A to Z</h2>
<p><label class="sr-only" for="st-q">Search sewing terms</label><input id="st-q" class="ag-q" type="search" placeholder="Search, e.g. bias, dart, hem" autocomplete="off"></p>
<div class="field"><span class="label" id="st-c-l">Topic</span><div class="seg st-seg" role="group" aria-labelledby="st-c-l" id="st-c">{_st_seg}</div></div>
<nav class="ag-jump st-jump" aria-label="Letters">{"".join(f'<a href="#st-{L}">{L}</a>' for L in _st_letters)}</nav>
<div id="st-list">{_st_dl}</div>
<p class="ag-none" id="st-none" hidden>No term matches that. Try a shorter word, or pick "All".</p>
<h2>Sewing abbreviations in patterns</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Abbreviation</th><th>Means</th></tr></thead><tbody>
<tr><td>RS / WS</td><td>Right side / wrong side of the fabric</td></tr><tr><td>RST</td><td>Right sides together</td></tr><tr><td>WST</td><td>Wrong sides together</td></tr>
<tr><td>SA</td><td>Seam allowance</td></tr><tr><td>CF / CB</td><td>Centre front / centre back</td></tr><tr><td>SS</td><td>Side seam</td></tr>
<tr><td>BP</td><td>Bust point</td></tr><tr><td>WOF</td><td>Width of fabric (selvage to selvage, used in quilting)</td></tr><tr><td>FQ</td><td>Fat quarter</td></tr>
<tr><td>HST</td><td>Half-square triangle (quilting)</td></tr><tr><td>DS</td><td>Directional stitching: sew in the direction of the arrow</td></tr></tbody></table></div>
<h2>US and UK sewing words</h2>
<p>Most sewing words are the same on both sides of the Atlantic, but a few differ. <strong>Basting</strong> is <strong>tacking</strong> in the UK, a <strong>serger</strong> is an <strong>overlocker</strong>, a <strong>seam ripper</strong> is an <strong>unpicker</strong>, a <strong>zipper</strong> is a <strong>zip</strong>, a test garment in <strong>muslin</strong> is a <strong>toile</strong>, and <strong>selvage</strong> is often spelled <strong>selvedge</strong>. US patterns give fabric in yards and seam allowances in inches; UK and European patterns use metres and centimetres.</p>
<h2>How to use a sewing pattern's words in order</h2>
<ol><li><strong>Pre-wash</strong> the fabric and press it.</li><li>Find your size by body measurement, then follow the <strong>cutting layout</strong>: pieces marked <strong>cut on fold</strong> go on the folded edge, and every <strong>grainline</strong> arrow runs parallel to the <strong>selvage</strong>.</li>
<li>Transfer <strong>notches</strong>, <strong>darts</strong> and dots with chalk or a <strong>tracing wheel</strong> before you unpin the pattern.</li><li><strong>Stay stitch</strong> necklines and curves, then sew darts.</li>
<li>Pin <strong>right sides together</strong>, matching notches, and sew at the pattern's <strong>seam allowance</strong>, with a <strong>backstitch</strong> at each end.</li><li><strong>Press</strong> every seam, finish the raw edges, then <strong>clip</strong>, <strong>trim</strong> or <strong>grade</strong> where needed, and finish with facings, the <strong>hem</strong> and buttons.</li></ol>
<p>Ready to sew? Our <a href="{href("hand-sewing-stitches.html")}">hand sewing stitches</a> guide shows backstitch, slip stitch and blanket stitch, the <a href="{href("sewing-seam-allowance.html")}">seam allowance converter</a> adds or removes allowance on any pattern, and the <a href="{href("fabric-yardage-calculator.html")}">fabric yardage calculator</a> works out how much to buy. Start small with <a href="{href("how-to-sew-a-button.html")}">how to sew a button</a> or <a href="{href("how-to-hem-pants-by-hand.html")}">how to hem pants by hand</a>. Knit or crochet too? See the <a href="{href("knitting-abbreviations.html")}">knitting abbreviations</a> and <a href="{href("crochet-terms.html")}">crochet terms</a> lists.</p>
<p class="note">Definitions and drawings are our own (30 Nov 2026), written in plain English and checked against several established sewing glossaries, which agree on these meanings. Seam allowances vary by pattern company: always follow the one printed on your pattern.</p>
</div></div></section>'''
st_faq = [
    ("What are the basic sewing terms every beginner should know?", "Right side and wrong side, right sides together, seam allowance, selvage, grainline, raw edge, basting, backstitch, press, hem, notch and cut on fold. With those you can follow most beginner patterns."),
    ("What does RST mean in sewing?", "Right sides together: place the two pieces with their good sides facing each other, so the seam ends up on the inside when you turn the item out."),
    ("What is the standard seam allowance?", "Most US dressmaking patterns use 5/8 in (1.5 cm). Quilting uses 1/4 in, and many indie and European patterns use 1 cm or 3/8 in. Always use the seam allowance printed on your pattern."),
    ("What is the difference between basting and backstitching?", "Basting is long, temporary stitching that holds pieces together and is removed later. Backstitching is a few stitches sewn in reverse at the start and end of a seam so it doesn't come undone."),
    ("What is the selvage on fabric?", "The firm, finished edge that runs down both long sides of woven fabric. It doesn't fray. Pattern grainlines are laid parallel to it."),
    ("What does bias mean in sewing?", "Bias is any diagonal direction across the fabric's grain; true bias is at 45 degrees to the selvage. Fabric cut on the bias stretches and drapes, which is why bias binding bends neatly round curves."),
    ("What is the difference between pressing and ironing?", "Ironing slides the iron back and forth. Pressing lifts the iron and sets it down on each section, which flattens seams without stretching the fabric. Sewing patterns almost always mean press."),
]
SHOP_FOR["sewing-terms.html"] = ["crochet-knitting-pricing-calculator", "small-business-pricing-inventory-spreadsheet", "2027-crochet-knitting-planner", "christmas-gift-tags"]
page("sewing-terms.html", "Sewing Terms: A to Z Glossary for Beginners + Pattern Decoder",
     f"{len(ST)} sewing terms explained in plain English (basting, bias, RST, seam allowance, understitch...), filter by topic, and a decoder for any pattern line.",
     st, st_faq, "Sewing terms", scripts=f"<script>window.ST={_st_js};</script>", app_name="Sewing pattern sentence decoder")

