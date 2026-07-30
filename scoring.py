from playwright.sync_api import sync_playwright

URL = "https://shopee.co.id/Nestle-Dancow-1-Susu-Pertumbuhan-Rasa-Madu-1-3-Tahun-Box-1-kg-x2-dancow-i.165522216.7142126458"

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=False
    )

    page = browser.new_page()

    page.goto(URL, wait_until="networkidle")

    print("Title :", page.title())
    print("URL   :", page.url)

    page.wait_for_timeout(5000)

    browser.close()