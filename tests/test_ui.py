from playwright.sync_api import Page, expect

# Test clients data - application starts with these clients
CLIENT_1 = "Maria Jones"
CLIENT_1_EMAIL = "maria@example.com"
CLIENT_2 = "Peter Smith"
CLIENT_2_EMAIL = "peter@example.com"


def test_client_list_loads(page: Page):
    page.goto("/")
    expect(page.get_by_text(CLIENT_1)).to_be_visible()
    expect(page.get_by_text(CLIENT_1_EMAIL)).to_be_visible()
    expect(page.get_by_text(CLIENT_2)).to_be_visible()
    expect(page.get_by_text(CLIENT_2_EMAIL)).to_be_visible()



def test_add_client(page: Page):
    page.goto("/")
    page.get_by_label("Name").fill("Ana Test")
    page.get_by_label("Email").fill("ana@example.com")
    page.get_by_role("button", name="Add client").click()
    expect(page.get_by_text("Ana Test")).to_be_visible()
    page.reload()
    expect(page.get_by_text("Ana Test")).to_be_visible()
    expect(page.get_by_text("ana@example.com")).to_be_visible()