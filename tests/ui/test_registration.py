from pages.registration_page import RegistrationPage
from playwright.sync_api import Page
import allure

@allure.feature("Registration Page")
@allure.story("Create user")
def test_registration_create_user_success(page: Page):
    reg_page = RegistrationPage(page)
    reg_page.goto()

    with allure.step("Заполнение формы регистрации"):
        reg_page.fill("Test User", "test@example.com", "SecurePass123!")
        allure.attach(
            page.screenshot(),
            name="Форма после заполнения",
            attachment_type=allure.attachment_type.PNG,
        )

    reg_page.submit()

    with allure.step("Проверка сообщения об успехе"):
        assert reg_page.is_success_message_visible()
        allure.attach(
            page.screenshot(),
            name="Сообщение об успехе",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверяю форму входа"):
        assert reg_page.is_login_form_visible()
        allure.attach(
            page.screenshot(),
            name="Форма входа видна",
            attachment_type=allure.attachment_type.PNG,
        )


# @allure.story("Create user")
# def 