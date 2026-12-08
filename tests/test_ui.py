from playwright.sync_api import Page, expect


def test_client_list_loads(page: Page):
    page.goto("/")
    page.wait_for_timeout(500)
    assert page.locator("#clients li").count() >= 2


def test_add_client(page: Page):
    page.goto("/")
    page.get_by_label("Name").fill("Ana Test")
    page.get_by_label("Email").fill("ana@example.com")
    page.get_by_role("button", name="Add client").click()
    expect(page.get_by_text("Ana Test")).to_be_visible()
    page.reload()
    expect (page.get_by_text("Ana Test")).to_be_visible()
    expect (page.get_by_text('ana@example.com')).to_be_visible()


