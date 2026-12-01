from playwright.sync_api import Page, expect


class RegistrationPage:
    def __init__(self, page: Page):
        self.page = page
        self.name_input_locator = page.locator('#reg-name')
        self.email_input_locator = page.locator('#reg-email')
        self.password_input_locator = page.locator('#reg-password')
        self.register_link_locator = page.locator('#show-register')
        self.submit_button = page.locator('form[id="register-form"] button[type="submit"]')
        self.message = page.locator("#message")
        self.login_form = page.locator("#login-form")


    def goto(self) -> RegistrationPage:
        self.page.goto("/")
        self.register_link_locator.click()
        return self


    def fill(self, name: str, email: str, password: str) -> RegistrationPage:
        self.name_input_locator.fill(name)
        self.email_input_locator.fill(email)
        self.password_input_locator.fill(password)
        return self


    def submit(self) -> RegistrationPage:
        self.submit_button.click()
        return self


    def is_success_message_visible(self):
        expect(self.message).to_contain_text("создан", timeout=3000)
        return self.message.is_visible()


    def is_login_form_visible(self):
        expect(self.login_form).to_be_visible(timeout=5000)
        return self.login_form.is_visible()
        


