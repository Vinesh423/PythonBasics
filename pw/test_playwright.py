from playwright.sync_api import Page, expect

def test_verifyPageUrl(page:Page):
    page.goto("https://tutorialsninja.com/demo/")
    expect(page).to_have_url("https://tutorialsninja.com/demo/")

def test_verifyTitle(page:Page):
    page.goto("https://tutorialsninja.com/demo/")
    expect(page).to_have_title("Your Store")