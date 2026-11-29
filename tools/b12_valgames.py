"""Valentine's & Galentine's Party Games Bundle (batch 12, lane d/g): 30 printable pages, US Letter + A4, original artwork (SVG/CSS).
20 unique bingo cards + caller cards, trivia (24 Q, checked facts) + key, would you rather, most likely to, find the guest who,
word scramble, word search, finish the love phrase (+ keys), couples quiz, Galentine's awards, conversation cards, truth or dare,
a fill-in love story, score sheet + prize tags."""
import random, sys
sys.path.insert(0, ".")
from render import render

INK, RED, PINK, BLUSH, CREAM, GOLD, MUTE = "#3b2430", "#c8324f", "#f2a7b8", "#fbe3e8", "#fff8f5", "#c9a24a", "#9a8189"
CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: Poppins, "Liberation Sans", sans-serif; color: #3b2430; }
.page { width: var(--pw); height: var(--ph); position: relative; overflow: hidden; page-break-after: always; background: #fff8f5; contain: strict; }
.serif { font-family: Lora, serif; }
.script { font-family: "TeX Gyre Chorus", Lora, serif; }
.h { position: absolute; left: 0.6in; right: 0.6in; top: 0.5in; text-align: center; }
.h .k { font-size: 8pt; letter-spacing: .32em; color: #c8324f; font-weight: 600; }
.h .t { font-family: Lora, serif; font-style: italic; font-weight: 700; font-size: 30pt; line-height: 1.05; margin-top: 4pt; }
.h .s { font-size: 9.5pt; color: #7d6670; margin-top: 5pt; }
.box { position: absolute; left: 0.65in; right: 0.65in; }
.ln { border-bottom: 1.2px solid #3b2430; flex: 1; }
.q { display: flex; gap: 8pt; align-items: flex-end; font-size: 10pt; }
.n { color: #c8324f; font-weight: 700; width: 18pt; flex: none; }
.cut { outline: 1px dashed rgba(0,0,0,.3); outline-offset: 0; }
.foot { position: absolute; bottom: 0.22in; left: 0; right: 0; text-align: center; font-size: 6.5pt; color: #c3aab2; letter-spacing: .16em; }
svg { display: block; }
"""
H = "M0 12 C-22 -4 -14 -24 0 -12 C14 -24 22 -4 0 12Z"

def heart(x, y, s, col=RED, rot=0, op=1):
    return f'<svg style="position:absolute;left:{x}in;top:{y}in;width:{s}in;height:{s}in;transform:rotate({rot}deg);opacity:{op}" viewBox="-20 -22 40 36"><path d="{H}" fill="{col}"/></svg>'

def hearts_deco():
    return heart(0.45, 0.4, 0.42, PINK, -15) + heart(0.9, 0.85, 0.22, RED, 10) + heart(7.55, 0.45, 0.38, PINK, 15) + heart(7.2, 0.95, 0.2, RED, -10)

def head(k, t, s=""):
    return hearts_deco() + f'<div class="h"><div class="k">{k}</div><div class="t">{t}</div>{f"<div class=s>{s}</div>" if s else ""}</div>'

def foot(t="VALENTINE'S PARTY GAMES"):
    return f'<div class="foot">PURL &amp; PAPER · {t} · FOR PERSONAL USE</div>'

def page(body, bg=CREAM):
    return f'<div class="page" style="background:{bg}">{body}</div>'

# ---------- content ----------
BINGO = ["Cupid", "Roses", "Chocolate", "Love Letter", "Heart", "Kiss", "Hug", "Arrow", "Teddy Bear", "Candy Hearts", "Date Night", "Card",
         "Bouquet", "Crush", "Sweetheart", "Romance", "Valentine", "Galentine", "Besties", "Cupcake", "Bubbly", "Candles", "Lipstick", "Dinner",
         "Ribbon", "Lace", "Dancing", "Love Song", "Pink", "Red", "XOXO", "Secret Admirer", "Cookies", "Picnic", "Movie Night", "Blush",
         "Sparkle", "Strawberries", "Mocktail", "Be Mine"]
TRIVIA = [("Which Roman god of love is shown with a bow and arrows?", "Cupid"), ("What is the name of Cupid's Greek counterpart?", "Eros"),
          ("Which Greek goddess ruled love and beauty?", "Aphrodite"), ("Which planet is named after the Roman goddess of love?", "Venus"),
          ("Galentine's Day is celebrated on which date?", "February 13"), ("Which TV comedy made Galentine's Day famous?", "Parks and Recreation"),
          ("What is February's birthstone?", "Amethyst"), ("Which colour of rose traditionally means friendship?", "Yellow"),
          ("Who wrote Romeo and Juliet?", "William Shakespeare"), ("In which Italian city is Romeo and Juliet set?", "Verona"),
          ("What zodiac sign is someone born on February 14?", "Aquarius"), ("Chocolate is made from the beans of which tree?", "Cacao (cocoa)"),
          ("What does XOXO stand for?", "Hugs and kisses"), ("What is the word for a fear of falling in love?", "Philophobia"),
          ("What does the Latin 'amor vincit omnia' mean?", "Love conquers all"), ("In which country is the Taj Mahal, built as a monument to love?", "India"),
          ("How many chambers does the human heart have?", "Four"), ("In Japan, who traditionally gives chocolate on Valentine's Day?", "Women give it (men reply on White Day)"),
          ("On which date is White Day, Japan's answer to Valentine's?", "March 14"), ("Wales has its own day of love on January 25. Whose day is it?", "St Dwynwen's Day"),
          ("'Amour' is the French word for what?", "Love"), ("Saint Valentine is linked to which ancient empire?", "The Roman Empire"),
          ("Which flower is the classic Valentine's gift?", "The red rose"), ("What is Valentine's Day called in many Spanish-speaking countries?", "Día del Amor y la Amistad")]
WYR = ["Get flowers every week OR chocolate every day?", "Go on a fancy dinner date OR a cosy pizza-and-movie night in?", "Have a secret admirer OR know exactly who likes you?",
       "Only watch rom-coms for a year OR never watch one again?", "Receive a handwritten love letter OR a surprise trip?", "Be serenaded in public OR get a poem read to you in private?",
       "Plan the perfect Galentine's brunch OR be surprised with one?", "Wear pink every day for a month OR red every day for a month?", "Give up chocolate OR give up candy hearts forever?",
       "Have your bestie pick your outfit OR your date pick your outfit?", "Dance like no one's watching OR sing karaoke like everyone is?", "Have a picnic in the park OR breakfast in bed?",
       "Know every love song lyric OR every rom-com plot twist?", "Live in a romantic old castle OR a cosy cottage?", "Get a giant teddy bear OR a tiny box of fancy chocolates?",
       "Go on a road trip with your besties OR a spa day with your besties?", "Only text in emojis for a day OR only speak in song lyrics for an hour?", "Have a funny first date story OR a perfect first date?",
       "Always be 10 minutes early OR always be fashionably late?", "Bake heart cookies together OR order the fanciest dessert on the menu?"]
MLT = ["cry at a rom-com", "plan the next girls' trip", "fall in love on vacation", "send a 2 a.m. text", "forget Valentine's Day", "own the most pink clothes",
       "write a love song", "say 'I love you' first", "marry a celebrity", "eat all the chocolate", "give the best advice", "show up with snacks",
       "get a secret admirer", "have the cutest date idea", "start a dance party", "know the gossip first", "fall asleep during the movie", "stalk an ex's profile",
       "get matching tattoos with a friend", "plan a surprise party"]
GUEST = ["has been on a blind date", "has a pet with a love-themed name", "can name 3 rom-coms in 10 seconds", "has written a love letter", "is wearing red right now",
         "has been to Paris", "can wink with both eyes", "has met a celebrity", "loves dark chocolate", "has known the host 10+ years", "has a February birthday",
         "has baked something heart-shaped", "can sing a love song chorus", "has a matching friendship item", "has been a bridesmaid", "has never seen Titanic",
         "met a best friend at school", "has a playlist for crying", "prefers tulips to roses", "will dance if the song is right"]
SCRAMBLE = ["CUPID", "ROSES", "SWEETHEART", "CHOCOLATE", "VALENTINE", "ROMANCE", "BOUQUET", "ADMIRER", "BESTIES", "CUPCAKE", "TEDDY", "ARROW", "CANDLES", "DARLING", "FOREVER", "SPARKLE"]
SEARCH = ["CUPID", "ROSES", "HEART", "KISS", "HUGS", "LOVE", "ROMANCE", "DATE", "CANDY", "BOUQUET", "PINK", "CRUSH", "SWEET", "ARROW", "TEDDY", "BESTIE"]
PHRASES = [("Head over ____", "heels"), ("Love at first ____", "sight"), ("A match made in ____", "heaven"), ("Two peas in a ____", "pod"), ("Hopeless ____", "romantic"),
           ("Puppy ____", "love"), ("Wear your heart on your ____", "sleeve"), ("Lovey-____", "dovey"), ("Tie the ____", "knot"), ("Pop the ____", "question"),
           ("Sweep someone off their ____", "feet"), ("Sealed with a ____", "kiss"), ("My better ____", "half"), ("Cross my ____", "heart"), ("Partner in ____", "crime"),
           ("Birds of a ____", "feather"), ("Ride or ____", "die"), ("Love is ____", "blind")]
COUPLE = ["Where did we first meet?", "What was our first date?", "What's my favourite food?", "What's my go-to coffee or drink order?", "What's my dream holiday?",
          "Who said 'I love you' first?", "What's my biggest pet peeve?", "What's my favourite movie?", "What's my love language?", "Which song reminds me of us?",
          "What's my most-used emoji?", "Who's the better cook?", "What's my hidden talent?", "What would I grab first in a fire?", "What's my favourite thing about you?",
          "Who takes longer to get ready?", "What was my first job?", "What's my comfort TV show?", "Where would I go if I won the lottery?", "What's our song?"]
AWARDS = [("Best Hype Girl", "for cheering louder than anyone"), ("Queen of Snacks", "never arrives empty-handed"), ("Rom-Com Crier", "tissues at the ready"),
          ("Best Advice Giver", "the group's therapist (unpaid)"), ("Fashion Icon", "always the best dressed"), ("Fashionably Late", "worth the wait, every time"),
          ("Group Chat MVP", "memes, voice notes and plans"), ("Best Dance Moves", "first on the floor, last off")]
CONVO = ["What's the best compliment you've ever received?", "Describe your perfect day off.", "What's a small thing that always makes you smile?", "Who was your first celebrity crush?",
         "What's your favourite memory with someone in this room?", "What's the best gift you've ever given?", "What song would play when you walk in a room?", "What's on your bucket list this year?",
         "What's the kindest thing a stranger has done for you?", "What's your love language?", "Which friend would you call first with big news?", "What's your go-to karaoke song?",
         "What's a tradition you'd love to start?", "What's the funniest date you've heard of?", "What do your friends love most about you?", "Where would you go on a dream girls' trip?",
         "What's the best advice your mum or gran gave you?", "What's a book or film that changed you?", "What's your hidden talent?", "Which rom-com would you live in for a week?",
         "What's your perfect comfort meal?", "What are you proud of this year?", "Describe your best friend in 3 words.", "What makes you feel most loved?"]
TRUTH = ["Who was your first crush?", "What's the cheesiest pickup line you've used?", "Have you ever had a secret admirer?", "What's your worst date story?",
         "What's the last song you sang in the shower?", "Who in this room would you swap closets with?", "What's your most-played love song?", "What's a 'red flag' you secretly like?",
         "What's the most romantic thing you've done?", "What's your guilty-pleasure rom-com?", "Who here knows you best?", "What's the last thing you searched online?"]
DARE = ["Serenade the group with a love song chorus", "Do your best runway walk", "Read the last text you sent out loud", "Speak in a French accent for 2 rounds",
        "Give everyone a compliment", "Do 10 seconds of interpretive dance", "Draw a heart with your eyes closed", "Send a 'thinking of you' text to a friend",
        "Strike a Valentine's card pose", "Tell a joke until someone laughs", "Act out a rom-com scene with someone", "Make up a 2-line love poem now"]

# ---------- pages ----------
def cover():
    tiles = ["Bingo", "Trivia", "Would You Rather", "Most Likely To", "Find the Guest", "Word Scramble", "Word Search", "Finish the Phrase", "Couples Quiz", "Awards", "Conversation Cards", "Truth or Dare"]
    deco = "".join(heart(x, y, s, c, r, o) for x, y, s, c, r, o in [(0.6, 0.6, 0.9, PINK, -15, .8), (1.5, 1.4, 0.4, RED, 10, 1), (6.8, 0.7, 0.8, PINK, 18, .8), (6.5, 1.6, 0.35, RED, -12, 1),
                                                               (0.5, 9.6, 0.45, RED, 8, .9), (7.3, 9.7, 0.5, PINK, -10, .8)])
    return page(deco + f'<div class="box" style="top:1.55in;text-align:center"><div style="font-size:9pt;letter-spacing:.38em;color:{RED};font-weight:600">PRINTABLE PARTY BUNDLE · 28 PAGES</div>'
                f'<div class="script" style="font-size:44pt;color:{RED};margin-top:8pt;line-height:1">Valentine\'s &amp; Galentine\'s</div>'
                f'<div class="serif" style="font-size:56pt;font-style:italic;font-weight:700;line-height:1;margin-top:2pt">Party Games</div>'
                f'<div style="font-size:12pt;color:#7d6670;margin-top:10pt">12 games for girls\' night, date night, the office or a family party</div>'
                f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:7pt;margin:22pt 0.3in 0">'
                + "".join(f'<div style="background:#fff;border:1.4px solid {PINK};border-radius:30px;padding:6pt;font-size:10pt;font-weight:600;color:{INK}">{t}</div>' for t in tiles)
                + f'</div><div style="font-size:9pt;color:{MUTE};margin-top:22pt">20 unique bingo cards · answer keys included · US Letter + A4</div></div>'
                + f'<div style="position:absolute;left:2.05in;top:6.55in;width:4.4in;transform:rotate(-4deg) scale(.62);transform-origin:top center;background:#fff;border-radius:14px;box-shadow:0 8px 24px rgba(59,36,48,.18);padding:0.25in">'
                + f'<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:6px;text-align:center;font-family:Lora;font-style:italic;font-weight:700;font-size:26pt;color:{RED}">' + "".join(f"<div>{c}</div>" for c in "LOVES") + '</div>'
                + f'<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-top:4px">' + "".join(f'<div style="height:0.7in;border:2px solid {PINK};border-radius:8px;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.1;font-size:9.5pt;font-weight:600;{"background:"+RED+";color:#fff" if i == 12 else ""}">{"FREE" if i == 12 else w}</div>' for i, w in enumerate(BINGO[:25])) + '</div></div>'
                + f'<div style="position:absolute;left:5.6in;top:7.0in;width:2.0in;height:1.3in;transform:rotate(7deg);background:{BLUSH};border-radius:10px;box-shadow:0 6px 16px rgba(59,36,48,.15);padding:0.15in;text-align:center">'
                + f'<div style="font-size:6.5pt;letter-spacing:.2em;color:{RED};font-weight:700">WOULD YOU RATHER</div><div style="font-size:9pt;font-weight:600;margin-top:5pt;line-height:1.3">Flowers every week <b style="color:{RED}">OR</b> chocolate every day?</div></div>'
                + f'<div style="position:absolute;left:0.75in;top:7.4in;width:1.8in;height:1.25in;transform:rotate(-8deg);background:#fff;border-radius:10px;box-shadow:0 6px 16px rgba(59,36,48,.15);padding:0.15in;text-align:center">'
                + f'<div style="font-size:6.5pt;letter-spacing:.2em;color:{GOLD};font-weight:700">GALENTINE\'S AWARD</div><div class="serif" style="font-style:italic;font-weight:700;font-size:14pt;margin-top:4pt">Best Hype Girl</div></div>' + foot())

def guide():
    rows = [("Bingo", "3-12, 13", "Cut the caller cards, draw one at a time. 5 in a row wins.", "6+"), ("Trivia", "14, 15", "Teams answer; 1 point each. Key on the next page.", "2+"),
            ("Would You Rather", "16", "Read one aloud; everyone picks a side and explains.", "3+"), ("Most Likely To", "17", "Write a name for each. Compare and laugh.", "4+"),
            ("Find the Guest Who", "18", "Mingle; get a guest to sign each square that fits them.", "8+"), ("Word Scramble", "19", "First to unscramble all 16 wins.", "2+"),
            ("Word Search", "20", "Find 16 hidden words: across, down and diagonal.", "1+"), ("Finish the Phrase", "21", "Fill in the love sayings. Keys on page 22.", "2+"),
            ("Couples Quiz", "23", "Answer about your partner, then check. 1 point each.", "2"), ("Galentine's Awards", "24", "Cut and hand out at the end of the night.", "8"),
            ("Conversation Cards", "25", "Cut, shuffle, take turns.", "2+"), ("Truth or Dare", "26", "Friendly and fun, nothing too spicy.", "3+"), ("Love Story", "27", "Collect words first, then read the story aloud.", "2+")]
    tr = "".join(f'<tr><td style="padding:4pt 6pt;font-weight:700">{a}</td><td style="padding:4pt 6pt;color:{MUTE}">p. {b}</td><td style="padding:4pt 6pt">{c}</td><td style="padding:4pt 6pt;color:{MUTE}">{d}</td></tr>' for a, b, c, d in rows)
    return page(head("HOW TO PLAY", "Your game guide", "Print at 100% / actual size. Card stock makes the cut cards sturdier.")
                + f'<div class="box" style="top:1.75in"><table style="width:100%;border-collapse:collapse;font-size:9pt">'
                f'<tr style="background:{BLUSH};font-size:7.5pt;letter-spacing:.1em;color:{RED}"><th style="text-align:left;padding:5pt 6pt">GAME</th><th style="text-align:left;padding:5pt 6pt">PAGES</th><th style="text-align:left;padding:5pt 6pt">HOW</th><th style="text-align:left;padding:5pt 6pt">PLAYERS</th></tr>'
                + tr.replace("<tr>", f'<tr style="border-bottom:1px solid {BLUSH}">') + "</table>"
                + f'<div style="margin-top:18pt;font-size:9.5pt;line-height:1.6;color:#5d4a53"><b>Prize ideas:</b> chocolate, a mini candle, nail polish, a lip balm, a single rose or a scratch-off ticket. Prize tags are on page 28.<br>'
                f'<b>Party tip:</b> play bingo while people arrive, trivia in teams with drinks, and finish with the awards.</div></div>' + foot())

def bingo_card(words, n):
    cells = ""
    for i in range(25):
        if i == 12:
            cells += f'<div style="background:{RED};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;border-radius:6px"><svg viewBox="-20 -22 40 36" style="width:0.38in"><path d="{H}" fill="#fff"/></svg><span style="font-size:7pt;font-weight:700;letter-spacing:.1em">FREE</span></div>'
        else:
            w = words.pop()
            cells += f'<div style="background:#fff;border:1.3px solid {PINK};border-radius:6px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:{9.5 if len(w) < 11 else 8.2}pt;font-weight:600;padding:2pt;line-height:1.1">{w}</div>'
    letters = "".join(f'<div style="text-align:center;font-family:Lora;font-style:italic;font-weight:700;font-size:20pt;color:{RED}">{c}</div>' for c in "LOVES")
    return (f'<div class="cut" style="position:relative;padding:0.18in 0.9in 0.1in;display:flex;flex-direction:column;align-items:center">'
            f'<div style="display:grid;grid-template-columns:repeat(5,0.86in);gap:0.06in">{letters}</div>'
            f'<div style="display:grid;grid-template-columns:repeat(5,0.86in);grid-template-rows:repeat(5,0.72in);gap:0.06in">{cells}</div>'
            f'<div style="position:absolute;right:0.25in;bottom:0.12in;font-size:6.5pt;color:{MUTE}">card {n}</div></div>')

def bingo_pages():
    out = []
    rng = random.Random(14)
    cards = []
    seen = set()
    while len(cards) < 20:
        w = rng.sample(BINGO, 24)
        k = frozenset(w)
        if k in seen: continue
        seen.add(k); cards.append(w)
    for p in range(10):
        out.append(page(f'<div style="position:absolute;left:0;right:0;top:0.12in;text-align:center;font-size:6.5pt;letter-spacing:.2em;color:{MUTE}">VALENTINE\'S BINGO · 2 CARDS PER PAGE · CUT ON THE DASHED LINE</div>'
                        f'<div style="position:absolute;left:0.25in;right:0.25in;top:0.32in;bottom:0.3in;display:grid;grid-template-rows:1fr 1fr">{bingo_card(list(cards[2 * p]), 2 * p + 1)}{bingo_card(list(cards[2 * p + 1]), 2 * p + 2)}</div>', bg="#ffffff"))
    return out

def caller():
    cells = "".join(f'<div class="cut" style="display:flex;align-items:center;justify-content:center;flex-direction:column;background:#fff"><svg viewBox="-20 -22 40 36" style="width:0.22in"><path d="{H}" fill="{PINK}"/></svg>'
                    f'<span style="font-size:10pt;font-weight:600;margin-top:2pt">{w}</span></div>' for w in BINGO)
    return page(head("BINGO", "Caller Cards", "Cut out, fold, and draw from a bowl. Tick them off here as you go:")
                + f'<div style="position:absolute;left:0.5in;right:0.5in;top:1.75in;bottom:0.5in;display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(8,1fr)">{cells}</div>' + foot())

def trivia(key=False):
    half = len(TRIVIA) // 2
    def col(a, b):
        return "".join(f'<div style="margin-bottom:{0.11 if key else 0.06}in"><div style="display:flex;gap:6pt;font-size:9pt;line-height:1.3"><span class="n">{i + 1}</span><span>{q}</span></div>'
                       + (f'<div style="margin-left:24pt;font-size:9.5pt;color:{RED};font-weight:700">{a_}</div>' if key else '<div style="margin-left:24pt;border-bottom:1.1px solid #3b2430;height:0.24in"></div>') + "</div>"
                       for i, (q, a_) in list(enumerate(TRIVIA))[a:b])
    return page(head("ANSWER KEY" if key else "VALENTINE'S TRIVIA", "Trivia Answers" if key else "Love Trivia", "" if key else "One point per correct answer. Team name: ____________________")
                + f'<div class="box" style="top:1.7in;display:grid;grid-template-columns:1fr 1fr;gap:0.35in">{"<div>" + col(0, half) + "</div><div>" + col(half, len(TRIVIA)) + "</div>"}</div>'
                + f'<div class="box" style="bottom:0.55in;text-align:right;font-size:11pt;font-weight:700">{"" if key else "SCORE: ______ / 24"}</div>' + foot())

def wyr():
    rows = "".join(f'<div style="display:flex;gap:8pt;align-items:center;padding:6pt 10pt;background:{"#fff" if i % 2 else BLUSH};border-radius:8px;font-size:10pt"><span class="n">{i + 1}</span><span>{q.replace(" OR ", f" <b style=color:{RED}>OR</b> ")}</span></div>' for i, q in enumerate(WYR))
    return page(head("GALENTINE'S EDITION", "Would You Rather", "Read one aloud. Everyone picks a side, then defends it!") + f'<div class="box" style="top:1.7in;display:flex;flex-direction:column;gap:0.06in">{rows}</div>' + foot())

def mlt():
    rows = "".join(f'<div class="q" style="height:0.37in"><span class="n">{i + 1}</span><span style="width:3.3in">Most likely to {t}</span><span class="ln"></span></div>' for i, t in enumerate(MLT))
    return page(head("PARTY GAME", "Who's Most Likely To...", "Write the name of the guest who fits best. Compare answers at the end.") + f'<div class="box" style="top:1.75in">{rows}</div>' + foot())

def guest():
    cells = "".join(f'<div style="background:#fff;border:1.4px solid {PINK};border-radius:8px;padding:6pt;display:flex;flex-direction:column;justify-content:space-between">'
                    f'<span style="font-size:9pt;font-weight:600;line-height:1.25">Find someone who {t}</span><span style="border-bottom:1px solid {INK};font-size:6.5pt;color:{MUTE}">signature</span></div>' for t in GUEST)
    return page(head("ICEBREAKER", "Find the Guest Who...", "Mingle! Each guest can sign only one square on your sheet. First to fill a row wins.")
                + f'<div class="box" style="top:1.75in;bottom:0.6in;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(5,1fr);gap:0.1in">{cells}</div>' + foot())

def scr(w, seed):
    r = random.Random(seed); l = list(w)
    while "".join(l) == w: r.shuffle(l)
    return "".join(l)

def scramble():
    rows = "".join(f'<div class="q" style="height:0.47in"><span class="n">{i + 1}</span><span style="width:2.4in;letter-spacing:.22em;font-weight:700;font-size:12pt">{scr(w, i)}</span><span class="ln"></span></div>' for i, w in enumerate(SCRAMBLE))
    return page(head("WORD GAME", "Love Word Scramble", "Unscramble the Valentine's words. Fastest correct sheet wins!") + f'<div class="box" style="top:1.75in">{rows}</div>' + foot())

def make_search(words, n=14, seed=7):
    rng = random.Random(seed)
    g = [[""] * n for _ in range(n)]; pos = {}
    dirs = [(0, 1), (1, 0), (1, 1), (-1, 1)]
    for w in sorted(words, key=len, reverse=True):
        for _ in range(500):
            dr, dc = rng.choice(dirs); r = rng.randrange(n); c = rng.randrange(n)
            cells = [(r + dr * i, c + dc * i) for i in range(len(w))]
            if all(0 <= a < n and 0 <= b < n and g[a][b] in ("", w[i]) for i, (a, b) in enumerate(cells)):
                for i, (a, b) in enumerate(cells): g[a][b] = w[i]
                pos[w] = cells; break
        else:
            raise RuntimeError(w)
    for a in range(n):
        for b in range(n):
            if not g[a][b]: g[a][b] = rng.choice("ABCDEFGHIKLMNOPRSTUVWY")
    return g, pos

SG, SP = make_search(SEARCH)

def search_grid(key=False, cell=0.42):
    hit = {c for cs in SP.values() for c in cs} if key else set()
    cells = "".join(f'<div style="width:{cell}in;height:{cell}in;display:flex;align-items:center;justify-content:center;font-size:{cell * 30:.0f}pt;font-weight:600;'
                    f'{f"background:{PINK};border-radius:50%;color:{INK}" if (a, b) in hit else ""}">{SG[a][b]}</div>' for a in range(14) for b in range(14))
    return f'<div style="display:grid;grid-template-columns:repeat(14,{cell}in);justify-content:center;background:#fff;border:1.5px solid {PINK};border-radius:12px;padding:0.12in;width:max-content;margin:0 auto">{cells}</div>'

def search():
    words = "".join(f'<span style="padding:3pt 9pt;border:1.2px solid {PINK};border-radius:20px;font-size:9pt;font-weight:600;background:#fff">{w}</span>' for w in SEARCH)
    return page(head("WORD GAME", "Valentine's Word Search", "Words go across, down and diagonally.") + f'<div class="box" style="top:1.7in">{search_grid()}'
                f'<div style="display:flex;flex-wrap:wrap;gap:6pt;justify-content:center;margin-top:16pt">{words}</div></div>' + foot())

def phrases():
    rows = "".join(f'<div class="q" style="height:0.43in"><span class="n">{i + 1}</span><span style="font-size:11pt">{p.replace("____", '<span style="display:inline-block;width:1.6in;border-bottom:1.2px solid #3b2430"></span>')}</span></div>' for i, (p, a) in enumerate(PHRASES))
    return page(head("WORD GAME", "Finish the Love Phrase", "Complete each saying. 1 point each, 18 to win the crown.") + f'<div class="box" style="top:1.75in;columns:1">{rows}</div>' + foot())

def keys():
    scr_k = "".join(f'<div style="font-size:9pt;margin-bottom:3pt"><span class="n" style="display:inline-block">{i + 1}</span>{scr(w, i)} = <b style="color:{RED}">{w}</b></div>' for i, w in enumerate(SCRAMBLE))
    ph_k = "".join(f'<div style="font-size:9pt;margin-bottom:3pt"><span class="n" style="display:inline-block">{i + 1}</span>{p.replace("____", f"<b style=color:{RED}>{a}</b>")}</div>' for i, (p, a) in enumerate(PHRASES))
    return page(head("ANSWER KEYS", "Answer Keys", "Word scramble, finish the phrase and word search")
                + f'<div class="box" style="top:1.6in;display:grid;grid-template-columns:1fr 1fr;gap:0.3in"><div><div class="serif" style="font-style:italic;font-weight:700;font-size:13pt;margin-bottom:5pt">Word scramble</div>{scr_k}</div>'
                f'<div><div class="serif" style="font-style:italic;font-weight:700;font-size:13pt;margin-bottom:5pt">Finish the phrase</div>{ph_k}</div></div>'
                f'<div class="box" style="top:6.15in"><div class="serif" style="font-style:italic;font-weight:700;font-size:13pt;margin-bottom:5pt;text-align:center">Word search</div>{search_grid(True, 0.27)}</div>' + foot())

def couples():
    rows = "".join(f'<div style="display:grid;grid-template-columns:2.9in 1fr 1fr;gap:0.15in;align-items:end;height:0.38in;font-size:9pt"><span><span class="n" style="display:inline-block">{i + 1}</span>{q}</span><span class="ln" style="display:block"></span><span class="ln" style="display:block"></span></div>' for i, q in enumerate(COUPLE))
    return page(head("DATE NIGHT", "How Well Do You Know Me?", "Guess your partner's answers, then swap and check. 1 point each.")
                + f'<div class="box" style="top:1.7in"><div style="display:grid;grid-template-columns:2.9in 1fr 1fr;gap:0.15in;font-size:7.5pt;letter-spacing:.12em;color:{RED};font-weight:700"><span></span><span>MY GUESS</span><span>THE REAL ANSWER</span></div>{rows}'
                f'<div style="text-align:right;margin-top:12pt;font-weight:700">SCORE ______ / 20</div></div>' + foot())

def awards():
    cells = "".join(f'<div class="cut" style="background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0.15in;position:relative">'
                    f'<svg viewBox="0 0 80 80" style="width:0.7in"><circle cx="40" cy="34" r="24" fill="{GOLD}"/><circle cx="40" cy="34" r="18" fill="none" stroke="#fff" stroke-width="2"/>'
                    f'<path d="M28 54 L22 76 L32 70 L38 78 L40 58Z M52 54 L58 76 L48 70 L42 78 L40 58Z" fill="{RED}"/><path transform="translate(40 34) scale(.5)" d="{H}" fill="#fff"/></svg>'
                    f'<div style="font-size:7pt;letter-spacing:.25em;color:{RED};font-weight:600;margin-top:4pt">GALENTINE\'S AWARD</div><div class="serif" style="font-style:italic;font-weight:700;font-size:17pt;line-height:1.1">{t}</div>'
                    f'<div style="font-size:8.5pt;color:{MUTE}">{s}</div><div style="margin-top:10pt;width:70%;border-bottom:1px solid {INK};font-size:6.5pt;color:{MUTE}">awarded to</div></div>' for t, s in AWARDS)
    return page(f'<div style="position:absolute;left:0;right:0;top:0.14in;text-align:center;font-size:6.5pt;letter-spacing:.2em;color:{MUTE}">GALENTINE\'S AWARDS · CUT ON THE DASHED LINES</div>'
                f'<div style="position:absolute;left:0.3in;right:0.3in;top:0.35in;bottom:0.35in;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr)">{cells}</div>', bg="#ffffff")

def cards_page(items, label, cols=4, rows=6, colr=RED, bgs=None):
    cells = "".join(f'<div class="cut" style="background:{(bgs[i % len(bgs)] if bgs else "#fff")};display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0.12in">'
                    f'<div style="font-size:6pt;letter-spacing:.2em;color:{colr if not t.startswith("§") else RED};font-weight:700;margin-bottom:4pt">{t.split("|")[0].lstrip("§")}</div>'
                    f'<div style="font-size:9.5pt;font-weight:600;line-height:1.3">{t.split("|")[1]}</div></div>' for i, t in enumerate(items))
    return page(f'<div style="position:absolute;left:0;right:0;top:0.14in;text-align:center;font-size:6.5pt;letter-spacing:.2em;color:{MUTE}">{label} · CUT ON THE DASHED LINES</div>'
                f'<div style="position:absolute;left:0.3in;right:0.3in;top:0.35in;bottom:0.35in;display:grid;grid-template-columns:repeat({cols},1fr);grid-template-rows:repeat({rows},1fr)">{cells}</div>', bg="#ffffff")

STORY = ("This Valentine's Day, {name} woke up feeling extremely {adj1}. After a breakfast of {food} and {plural1}, they put on their most {adj2} outfit and set off for "
         "{place}. On the way, a {animal} handed them a {adj3} note that said: “Meet me at {time} by the {noun1}.” {name} was so {emotion} they {verb_past} all the way there. "
         "Waiting by the {noun1} was {celebrity}, holding {number} {plural2} and singing “{song}” very {adverb}. Together they shared a giant {dessert}, danced the {dance} and "
         "laughed until {number2} in the morning. It was the most {adj4} Valentine's Day in the history of {place2}. The end... or is it?")
BLANKS = [("name", "a friend's name"), ("adj1", "adjective"), ("food", "a food"), ("plural1", "plural noun"), ("adj2", "adjective"), ("place", "a place"), ("animal", "an animal"),
          ("adj3", "adjective"), ("time", "a time"), ("noun1", "a noun"), ("emotion", "a feeling"), ("verb_past", "verb ending in -ed"), ("celebrity", "a famous person"),
          ("number", "a number"), ("plural2", "plural noun"), ("song", "a song title"), ("adverb", "adverb (-ly)"), ("dessert", "a dessert"), ("dance", "a dance"),
          ("number2", "a number 1-12"), ("adj4", "adjective"), ("place2", "a town or country")]

def story():
    lst = "".join(f'<div class="q" style="height:0.33in;font-size:8.5pt"><span class="n">{i + 1}</span><span class="ln"></span><span style="width:1.25in;color:{MUTE};font-size:7.5pt">{lab}</span></div>' for i, (k, lab) in enumerate(BLANKS))
    idx = {k: i + 1 for i, (k, _) in enumerate(BLANKS)}
    txt = STORY.format(**{k: f'<span style="display:inline-block;min-width:0.85in;border-bottom:1.1px solid {INK};text-align:center;font-size:6.5pt;color:{RED}">{idx[k]}</span>' for k in idx})
    return page(head("FILL-IN STORY", "A Very Valentine Story", "Ask for the words on the left first (no peeking!), then write them in the story and read it aloud.")
                + f'<div class="box" style="top:1.8in;display:grid;grid-template-columns:2.35in 1fr;gap:0.35in"><div>{lst}</div>'
                f'<div style="font-family:Lora;font-size:11pt;line-height:2.15;background:#fff;border-radius:12px;padding:0.2in;border:1.3px solid {PINK}">{txt}</div></div>' + foot())

def score():
    tr = "".join(f'<tr>{"".join(f"<td style=height:0.36in;border:1px solid {PINK}></td>" for _ in range(7))}</tr>' for _ in range(12))
    tags = "".join(f'<div class="cut" style="background:#fff;display:flex;align-items:center;gap:8pt;padding:0.1in 0.15in"><svg viewBox="-20 -22 40 36" style="width:0.45in;flex:none"><path d="{H}" fill="{c}"/></svg>'
                   f'<div><div class="script" style="font-size:18pt;color:{RED};line-height:1">{t}</div><div style="font-size:7pt;color:{MUTE}">winner of ________________</div></div></div>'
                   for t, c in [("You're a winner!", RED), ("Champion of love", PINK), ("Bingo queen", RED), ("Trivia genius", PINK), ("Best guesser", RED), ("Party MVP", PINK)])
    return page(head("SCORES + PRIZES", "Score Sheet", "Keep score across the night. Prize tags below: cut and tie to a treat.")
                + f'<div class="box" style="top:1.7in"><table style="width:100%;border-collapse:collapse;font-size:7.5pt"><tr style="background:{BLUSH};color:{RED};letter-spacing:.08em">'
                + "".join(f'<th style="padding:4pt;border:1px solid {PINK}">{h}</th>' for h in ["PLAYER / TEAM", "BINGO", "TRIVIA", "SCRAMBLE", "SEARCH", "PHRASES", "TOTAL"]) + f"</tr>{tr}</table></div>"
                + f'<div class="box" style="top:7.0in;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,0.95in)">{tags}</div>' + foot())

def build():
    pages = [cover(), guide()] + bingo_pages() + [caller(), trivia(), trivia(True), wyr(), mlt(), guest(), scramble(), search(), phrases(), keys(), couples(), awards()]
    pages.append(cards_page([f"CONVERSATION|{c}" for c in CONVO], "CONVERSATION CARDS", bgs=["#ffffff", BLUSH]))
    pages.append(cards_page([f"TRUTH|{t}" for t in TRUTH] + [f"§DARE|{d}" for d in DARE], "TRUTH OR DARE", bgs=["#ffffff"] * 12 + [BLUSH] * 12))
    pages += [story(), score()]
    return CSS, pages

if __name__ == "__main__":
    out = sys.argv[1]
    for size in ("letter", "a4"):
        css, pages = build()
        render(css, pages, size, f"{out}/valentines-galentines-party-games-{'US-Letter' if size == 'letter' else 'A4'}.pdf")
    print("pages", len(pages))
