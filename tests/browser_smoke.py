from pathlib import Path

from playwright.sync_api import sync_playwright


def main() -> None:
    screenshot_path = Path("docs/screenshots/control-tower.png")
    screenshot_path.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1600, "height": 1700}, color_scheme="dark")
        page.goto("http://127.0.0.1:3000", wait_until="domcontentloaded")
        page.get_by_text("Causal Bandit Orchestrator").wait_for(timeout=30000)
        page.screenshot(path=str(screenshot_path), full_page=True)
        browser.close()

    print(f"browser smoke passed: {screenshot_path}")


if __name__ == "__main__":
    main()
