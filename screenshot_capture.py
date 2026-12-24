from playwright.sync_api import sync_playwright

def take_screenshot(screenshot_name):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, slow_mo=500)
        context = browser.new_context(storage_state="/data/state.json", viewport={"width": 1920, "height": 1080})

        page = context.new_page()
        # Open the chart directly: the homepage menu is hidden when a sidebar is open
        page.goto("https://www.tradingview.com/chart/?interval=15", wait_until="domcontentloaded")
        # Logged out, TradingView shows a default chart instead of the saved one
        if page.locator("html.is-not-authenticated").count():
            raise RuntimeError("TradingView login expired - replace /data/state.json")
        page.locator("#header-toolbar-intervals").get_by_label("15 minutes").first.wait_for()
        page.wait_for_timeout(5000)  # let the candles and indicators draw
        reject_cookies = page.get_by_role("button", name="Don't allow")
        if reject_cookies.is_visible():
            reject_cookies.click()
        page.screenshot(path=f"{screenshot_name}.png")
