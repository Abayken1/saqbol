"""Regression tests for the SaqBol risk engine.

Run:  pip install pytest playwright && playwright install chromium && pytest -q
The page is opened from disk; no server or network is needed.
"""
import os
import pathlib
import pytest
from playwright.sync_api import sync_playwright

PAGE = (pathlib.Path(__file__).resolve().parent.parent / "index.html").as_uri()

# (language, text, expected) — "risk" means score >= 50, "safe" means score <= 15
CASES = [
    ("ru", "Сдай карту в аренду на месяц — 30 000 тг", "risk"),
    ("ru", "Привет, можешь принять перевод на свою карту и скинуть мне? Я потом объясню", "risk"),
    ("ru", "Здравствуйте, это служба безопасности банка. Продиктуйте код из SMS для отмены операции", "risk"),
    ("ru", "Требуется оператор по приёму платежей, работа из дома, оплата процентом от оборота. Пиши в лс", "risk"),
    ("kk", "Картаңды жалға бер, айына 40 000 ₸", "risk"),
    ("en", "Hi! Can you receive 200k on your card and send it back to me? I will pay you 10k", "risk"),
    ("ru", "Банк Kaspi: кешбэк 1% за каждый платёж в супермаркетах", "safe"),
    ("ru", "Нужен курьер с личным авто, оплата 15 000 тг в день, официальное трудоустройство", "safe"),
    ("ru", "Ищем продавца-консультанта в магазин электроники. Трудовой договор, собеседование по адресу ул. Сатпаева 30.", "safe"),
]


@pytest.fixture(scope="module")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or None)
        pg = browser.new_page()
        errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.route("https://fonts.googleapis.com/**", lambda r: r.fulfill(body="", content_type="text/css"))
        pg.goto(PAGE)
        pg.wait_for_function("() => window.SaqBol && window.SaqBol.analyze")
        yield pg
        assert not errors, f"JavaScript errors on the page: {errors}"
        browser.close()


def score(page, text):
    return page.evaluate("t => window.SaqBol.analyze(t).score", text)


def test_indicator_count(page):
    assert page.evaluate("() => window.SaqBol.count") == 32


@pytest.mark.parametrize("lang,text,expected", CASES, ids=[c[1][:30] for c in CASES])
def test_cases(page, lang, text, expected):
    s = score(page, text)
    if expected == "risk":
        assert s >= 50, f"{text!r} scored {s}, expected >= 50"
    else:
        assert s <= 15, f"{text!r} scored {s}, expected <= 15"


@pytest.mark.parametrize("lang", ["ru", "kk", "en"])
def test_built_in_samples(page, lang):
    """The three scam samples score high and the honest vacancy scores low in every language."""
    page.click(f".langs button[data-lang={lang}]")
    scores = []
    for i in range(4):
        page.click(f'#samples .chip[data-s="{i}"]')
        scores.append(score(page, page.input_value("#msg")))
    assert all(s >= 50 for s in scores[:3]), scores
    assert scores[3] <= 15, scores
