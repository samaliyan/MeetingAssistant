"""6.47: the window in Persian. English stays the language of the program and the default; web/fa.json holds the Persian text."""
import json
import os
import re
from html.parser import HTMLParser

WEB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "web")
PAGE = open(os.path.join(WEB, "index.html"), encoding="utf-8").read()
WORDS = json.load(open(os.path.join(WEB, "fa.json"), encoding="utf-8"))


def test_english_is_the_default_and_the_choice_is_checked(app):
    assert app.DEFAULTS["ui_lang"] == "en"
    assert app.sanitize({"ui_lang": "fa"})["ui_lang"] == "fa"
    for bad in ("de", "", None, 5, ["fa"]):
        assert app.sanitize({"ui_lang": bad})["ui_lang"] == "en"


def test_the_page_gets_its_persian_words_only_when_asked(app):
    assert '<html lang="en"' in PAGE and 'id="uiText"' not in PAGE and "\n<script>\n" in PAGE
    fa = app.persian_page(PAGE)
    assert '<html lang="fa" dir="rtl"' in fa
    text = re.search(r'<script type="application/json" id="uiText">(.*?)</script>', fa, re.S).group(1)
    assert json.loads(text) == WORDS and "<" not in text          # nothing in a phrase can end the script it is in


def test_a_broken_file_leaves_the_window_english(app, tmp_path, monkeypatch):
    monkeypatch.setattr(app, "WEB_DIR", str(tmp_path))
    plain = PAGE.replace('<html lang="en"', '<html lang="en" data-ui="fa"', 1)      # English, and it says what was asked (no endless reloading)
    assert app.persian_page(PAGE) == plain
    for bad in ("{", "[]"):
        (tmp_path / "fa.json").write_text(bad, encoding="utf-8")
        assert app.persian_page(PAGE) == plain


def test_every_phrase_keeps_its_parts():
    assert len(WORDS) > 2500
    for en, fa in WORDS.items():
        assert en == " ".join(en.split()), en                     # (looked up with single spaces)
        assert fa.strip() and re.search(r"[\u0600-\u06ff]", fa) or not re.search(r"[A-Za-z]{2}", re.sub(r"\{\d\}|<.*?>", "", en)) or fa, en
        assert sorted(set(re.findall(r"\{\d\}", en))) == sorted(set(re.findall(r"\{\d\}", fa))), en
        tags = lambda t: sorted(re.findall(r"</?\d/?>", t))
        assert tags(en) == tags(fa), en
        if re.search(r"\{\d\}", en):                               # a pattern has words of its own: it never matches just anything
            assert len(re.findall(r"[A-Za-z]", re.sub(r"\{\d\}|</?\d/?>", "", en))) >= 2, en


class Names(HTMLParser):
    """The tooltips, placeholders and labels of the page as written, and the text of its plain buttons and headings."""

    def __init__(self):
        super().__init__()
        self.found, self.open = [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.open.append((tag, "data-raw" in a or tag in ("script", "style", "kbd", "code", "textarea")))
        self.found += [a[k] for k in ("title", "placeholder", "aria-label") if a.get(k)]
        if tag in ("input", "br", "img", "meta", "link", "hr", "path", "circle", "rect"):
            self.open.pop()

    def handle_endtag(self, tag):
        while self.open and self.open.pop()[0] != tag:
            pass

    def handle_data(self, text):
        if self.open and self.open[-1][0] in ("button", "h2", "h3", "label", "summary") and not any(raw for _, raw in self.open):
            self.found.append(text)


SAME = {"Meeting Assistant", "Cisco", "Oracle DBA", "Groq", "EN", "Space"}         # names


def test_the_names_and_buttons_of_the_page_have_persian_words():
    p = Names()
    p.feed(PAGE[PAGE.index("<body"):PAGE.index("\n<script>\n")])
    texts = {" ".join(t.split()) for t in p.found}
    patterns = [re.compile("[\\s\\S]+?".join(re.escape(x) for x in re.split(r"\{\d\}", k)) + "$") for k in WORDS if "{" in k]
    begins = [re.split(r"<\d", k)[0].strip() for k in WORDS if "<0" in k]                # (part of a sentence with a key or a bold word in it)
    missing = [t for t in texts if re.search(r"[A-Za-z]{3}", t) and t not in WORDS and t not in SAME and t not in begins
               and not re.match(r"(https?:|gsk_|OSPF|[a-z.]+$)", t) and not any(x.match(t) for x in patterns)]
    assert not missing
