"""JWAT Short 12/1: "Owe the IRS? Read this before you apply for a loan" (9:16). Wayne approved the script 12/1.
Promotes blog/behind-on-irs-payments-business-financing.html (Community Tax free consultation, Awin mid 130537).
Community Tax rules: no "debt"/"investigation"/"forgiveness"/"risk-free", no guarantees, no IRS logos or implied IRS ties,
call it a "free consultation". "#ad" on screen the whole video (FTC). Reuses the pipeline from tiktok-week-1102.py.
Usage: python short-irs-balance-1201.py
"""
import importlib.util
from pathlib import Path
from PIL import Image

spec = importlib.util.spec_from_file_location("wk1102", Path(__file__).parent / "tiktok-week-1102.py")
wk1102 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wk1102)
wk1 = wk1102.wk1
W, text, pill, bullets, card, ad_tag = wk1102.W, wk1102.text, wk1102.pill, wk1102.bullets, wk1102.card, wk1102.ad_tag
GOLD, MUTED, RED, GREEN = wk1102.GOLD, wk1102.MUTED, wk1102.RED, wk1102.GREEN
CTAX = Image.open(Path(__file__).parent.parent / "images" / "partners" / "community-tax.png").convert("RGB")
CTAX = CTAX.resize((int(CTAX.width * 1.6), int(CTAX.height * 1.6)), Image.LANCZOS)


def s1(d, p, img):
    text(d, 500, "OWE THE IRS?", 110)
    text(d, 640, "DON'T APPLY FOR", 80, GOLD)
    text(d, 740, "A LOAN YET.", 80, GOLD)
    text(d, 1000, "Read this first.", 60)


def s2(d, p, img):
    text(d, 470, "WHAT LENDERS CHECK", 84, GOLD)
    bullets(d, p, ["Tax lien filings", "Your IRS transcripts", "The SBA's direct question"], 660, step=150, size=60)


def s3(d, p, img):
    text(d, 470, "IT'S NOT THE BALANCE", 74)
    text(d, 570, "IT'S THE PLAN", 90, GOLD)
    card(d, [90, 720, 525, 1200], "NO PLAN", "STOP", "red flag", RED)
    card(d, [555, 720, 990, 1200], "PAYMENT PLAN", "GO", "kept current", GREEN)


def s4(d, p, img):
    text(d, 470, "DO THIS FIRST", 96, GOLD)
    bullets(d, p, ["1. File missing returns", "2. Get your exact balance", "3. Set up a payment plan", "4. Keep the paperwork"], 660, step=140, size=56)


def s5(d, p, img):
    text(d, 450, "OWE $7,000 OR MORE?", 76)
    text(d, 560, "Free consultation", 62, GOLD)
    img.paste(CTAX, ((W - CTAX.width) // 2, 680))
    y = 680 + CTAX.height
    pill(d, y + 120, "Link in description →", size=56)
    text(d, y + 250, "We may earn a commission", 38, MUTED, bold=False)
    text(d, y + 310, "Community Tax is not the IRS", 38, MUTED, bold=False)
    text(d, y + 370, "Not tax advice", 38, MUTED, bold=False)


CFG = dict(key="irs-balance", slug="irs-balance-loan",
    segments=["Owe the IRS and about to apply for a business loan? Wait.",
              "Lenders check for tax liens, pull your IRS transcripts, and the SBA asks you directly.",
              "The balance usually isn't the deal-breaker. A balance with no plan is.",
              "File every missing return. Get your exact balance. Set up a payment plan, and keep the paperwork.",
              "Owe seven thousand or more? Community Tax offers a free consultation. Link in the description."],
    funcs=[ad_tag(f) for f in (s1, s2, s3, s4, s5)])

if __name__ == "__main__":
    wk1.render(CFG)
