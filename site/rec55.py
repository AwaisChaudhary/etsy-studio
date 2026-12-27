# 28 Dec 2026 RECOVERY run 55: improve /how-to-price-amigurumi (exec'd from build.py just before its page() call).
# Patches amp (page body) and am_faq in place. Table, drawing and wording are ours.
# Sources (read 27-28 Dec 2026): CPSC "Small Batch Manufacturers and Third Party Testing" (cpsc.gov/smallbatch) and
# CPSC FAQ "Small Batch" (register on saferproducts.gov each calendar year; revenue limit about $1.5 million adjusted
# for inflation (page shows $1,526,073 and $1,436,864) and no more than 7,500 units of a product; small parts and lead in
# paint/surface coatings still need a CPSC-accepted lab; a small batch maker must still issue a Children's Product
# Certificate; tracking labels mandatory regardless); CPSC ASTM F963 chart (stuffing materials 4.3.7 and stuffed toys
# 4.27 are third-party tested sections); Craftybase "CPSC compliance and your handmade shop" (children's product =
# 12 and under; CPCs are kept on file, not sent to CPSC; tracking label: business name, where and when made, batch;
# small batch registration is free); Compliance Gate "Regulations for handicrafts and handmade products in the US"
# (Apr 2025: CPSIA does not exempt handmade children's products); GOV.UK "Toys (Safety) Regulations 2011: Great
# Britain" (toys for children under 14; safety assessment, technical documentation kept 10 years, declaration of
# conformity, UKCA or CE mark, name and contact address, warnings in English starting with "Warning"; CE recognised in
# GB indefinitely, CE needed for EEA and Northern Ireland).
_N5, _B5, _T5, _G5, _M5 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#6b6458"
def _t5(x, y, t, s=12, a="middle", f=_N5, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _label55_svg():
    s = '<rect width="560" height="250" fill="#fff"/>'
    s += _t5(280, 22, "A sewn-in tracking label for a crochet toy (US)", 13, w="700")
    # toy: round body + head + ears, label sewn into the side seam
    s += f'<ellipse cx="120" cy="170" rx="62" ry="56" fill="#f6d9a8" stroke="{_N5}" stroke-width="2"/>'
    s += f'<circle cx="120" cy="92" r="44" fill="#f6d9a8" stroke="{_N5}" stroke-width="2"/>'
    s += f'<ellipse cx="88" cy="56" rx="12" ry="16" fill="#f6d9a8" stroke="{_N5}" stroke-width="2"/><ellipse cx="152" cy="56" rx="12" ry="16" fill="#f6d9a8" stroke="{_N5}" stroke-width="2"/>'
    s += f'<g stroke="{_N5}" stroke-width="2.4" stroke-linecap="round"><path d="M104 88 v6"/><path d="M136 88 v6"/></g>'
    s += f'<path d="M114 106 q6 6 12 0" fill="none" stroke="{_N5}" stroke-width="2" stroke-linecap="round"/>'
    s += _t5(120, 242, "Embroidered eyes", 10, f=_M5)
    # label tail coming out of the side seam
    s += f'<path d="M178 176 l34 -6 l0 26 l-34 -6 z" fill="#ffffff" stroke="{_B5}" stroke-width="2"/>'
    s += f'<path d="M178 176 v14" stroke="{_N5}" stroke-width="2" stroke-dasharray="3 3"/>'
    # leader line to the big label
    s += f'<path d="M214 183 H250" stroke="{_B5}" stroke-width="2"/><path d="M244 177 l8 6 -8 6" fill="none" stroke="{_B5}" stroke-width="2"/>'
    # enlarged label
    s += f'<rect x="258" y="44" width="286" height="178" rx="10" fill="#fbf8f2" stroke="{_B5}" stroke-width="2"/>'
    rows = [("Who made it", "Your Shop Name, your email or site"), ("Where", "City, State, USA"), ("When", "Made 12/2026"),
            ("Batch", "Batch BEE-07"), ("Materials", "100% acrylic, polyester fill"), ("Care", "Hand wash cold, dry flat")]
    for k, (a, b) in enumerate(rows):
        y = 74 + k * 25
        s += _t5(272, y, a, 11, "start", _B5, "700") + _t5(352, y, b, 11, "start")
    s += _t5(401, 238, "Example wording. Batch = the run you made together.", 10, f=_M5)
    return ('<figure class="ts-fig"><svg viewBox="0 0 560 250" role="img" aria-label="Drawing: a crochet bear with a fabric label sewn into its side seam, '
            'and the label enlarged showing who made it, where, when, the batch code, materials and care">' + s + '</svg>'
            '<figcaption class="note">Our drawing. A permanent label sewn into a seam stays with the toy; a paper hang tag can be torn off.</figcaption></figure>')


_am55_rows = [
    ("United States", "12 and under", "Meet the toy standard (ASTM F963) and the other children's product rules; write a Children's Product Certificate (you issue it yourself and keep it on file, it isn't sent to the CPSC); sew in a permanent tracking label.",
     "Register free as a small batch manufacturer (renew every calendar year) if your revenue and output are under CPSC's limits (about $1.5 million a year, and no more than 7,500 of one product). That gives relief from some lab tests, but small parts and lead in paint still need a CPSC-accepted lab, and the certificate and label are still required."),
    ("Great Britain", "under 14", "Do a safety assessment; keep technical documentation and a declaration of conformity for 10 years; put the UKCA or CE mark and your name and contact address on the toy, a label or the packaging; write any warnings in English, starting with \"Warning\".",
     "The regulations have no exemption for handmade toys. CE marking is still accepted in Great Britain."),
    ("EU and Northern Ireland", "under 14", "The same kind of steps under the EU toy rules, with the CE mark.",
     "Check your country's guidance before you sell or ship toys there."),
]
_am55_trows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td><td>{e(d)}</td></tr>' for a, b, c, d in _am55_rows)

_am55_safety = f'''<h2 id="safety">Toy safety rules for selling amigurumi (and what they add to the price)</h2>
<p><strong>Short answer:</strong> a crochet toy made for children counts as a toy, even if it's handmade and you only sell a few. In the US that means a Children's Product Certificate, a permanent tracking label and some lab testing; in Great Britain, a safety assessment, paperwork, a UKCA or CE mark and your name and address on the toy. None of it is free, so it belongs in your price.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Where you sell</th><th scope="col">Toy rules cover children</th><th scope="col">What you have to do</th><th scope="col">If you're a very small maker</th></tr></thead><tbody>{_am55_trows}</tbody></table></div>
<p class="note" style="margin-top:12px">Our plain-English summary of the CPSC small batch pages and the GOV.UK guide to the Toys (Safety) Regulations 2011, checked December 2026. Limits change; check the official pages before you sell. This is general information, not legal advice.</p></div>
<div class="narrow prose">
<h3>What a tracking label says</h3>
<p>In the US, each toy needs a permanent label with who made it, where and when it was made, and a batch code, so a toy can be traced if there's a problem. Many makers add the fibre content and care too. A small fabric label sewn into a seam does the job and costs cents.</p>
{_label55_svg()}
<h3>Toy or decoration?</h3>
<p>What counts is who the item is made and sold for. A cuddly bunny listed as a baby gift is a children's toy whatever the listing says at the bottom. A detailed figure for an adult collector, a car mirror charm or a tree ornament, shown and described for adults, may not be. If a child is the obvious buyer, treat it as a toy. Our safer-design habits either way:</p>
<ul><li><strong>Embroider eyes and noses</strong> on anything for babies and young children, and skip buttons, beads and bells.</li>
<li><strong>Sew parts on through several stitches</strong> and give each a firm pull; with safety eyes, use locking backs and pull-test them too.</li>
<li><strong>Use new polyester fiberfill</strong> made for toys, stuffed firmly enough that seams don't gape.</li>
<li><strong>No long cords or loops</strong> on toys for small children.</li></ul>
<h3>Putting the cost in your price</h3>
<p>Add the per-toy costs (label, any tag) to the "Stuffing, eyes, tag, bag" box in the calculator. Spread one-off costs, such as a lab test for a design, across the toys you expect to make from it: if a test cost $200 and you'll make 40 of that design, that's $5 a toy. This is one more reason to keep a small range of designs and make each one many times, rather than lots of one-offs.</p>
<p>More on certificates and small batch registration for other children's items is in our guide to <a href="{href("christmas-crafts-to-sell.html")}">crafts to make and sell</a>, and eye sizes and safety for toys in our <a href="{href("safety-eyes-size-chart.html")}">safety eyes size chart</a>.</p>
'''

_s0 = amp.index('<h2>Are there safety rules for selling crochet toys?</h2>')
_s1 = amp.index('</p>', _s0) + 4
amp = amp[:_s0] + _am55_safety + amp[_s1:]
_w0 = amp.index('<p>What next? Need something to make and sell?')
amp = amp[:_w0] + ('<div class="note" style="margin:6px 0 18px"><strong>How we checked this page:</strong> pricing method from PlanetJune (June Gilbank) and Hostinger\'s pricing guide; '
                   'market prices from a Ribblr forum seller; wholesale at about half of retail from Craftybase and Aeolidia; stuffing price from Hobby Lobby (December 2026); '
                   'toy rules from the CPSC small batch pages, the CPSC ASTM F963 chart, Craftybase and the GOV.UK guide to the Toys (Safety) Regulations 2011. '
                   'Hours, materials and prices in the tables are our estimates from our own model, so time your own toys. Tables, drawings and wording are our own. Last checked 28 December 2026.</div>\n') + amp[_w0:]
amp = amp.replace('Updated 21 December 2026. Also on this page:', 'Updated 28 December 2026. Also on this page:', 1)
amp = amp.replace('and <a href="#mistakes">pricing mistakes to avoid</a>.</p>',
                  '<a href="#mistakes">pricing mistakes to avoid</a> and <a href="#safety">toy safety rules for sellers</a> (US and UK).</p>', 1)
assert 'id="safety"' in amp and "Updated 28 December 2026" in amp and 'href="#safety"' in amp and "Last checked 28 December 2026" in amp
am_faq[:] = [q for q in am_faq if q[0] != "Do I need safety eyes or embroidered eyes for toys I sell?"]
am_faq += [
    ("Do I need safety eyes or embroidered eyes for toys I sell?", "For babies and young children, embroider the eyes and nose. If you use safety eyes on toys for older children, use ones with locking backs and pull-test each one. Toy safety rules apply either way."),
    ("Do I need a Children's Product Certificate to sell crochet toys in the US?", "Yes, if the toy is made mainly for children 12 and under. You write the certificate yourself, based on the required tests, and keep it on file; it isn't sent to the CPSC. Registering as a small batch manufacturer doesn't remove the need for it."),
    ("Is small batch manufacturer registration free?", "Yes. It's done online through the CPSC and has to be renewed each calendar year. It gives small makers relief from some third-party tests, but not the small parts or lead in paint tests."),
    ("What does a tracking label on a handmade toy need to say?", "Who made it, where and when it was made, and a batch code. Many makers also add the fibre content and care instructions. Sew it into a seam so it stays with the toy."),
    ("Can I sell crochet toys in the UK without a UKCA mark?", "A toy for children under 14 needs a UKCA or CE mark, a safety assessment, technical documentation and a declaration of conformity, plus your name and contact address. There's no handmade exemption in the regulations."),
]
