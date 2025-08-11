import time
from pages.add_remove_elements_page import AddRemovePage
from pages.main_page import MainPage

def test_btn_add(browser):
    main_page = MainPage(browser)
    add_remove_elements_page = AddRemovePage(browser)
    main_page.visit()

    assert main_page.link_add_remove_elements.visible()
    main_page.link_add_remove_elements.click()
    time.sleep(2)

    assert browser.current_url == 'https://the-internet.herokuapp.com/add_remove_elements/'
    assert add_remove_elements_page.add_element_btn.visible()
    assert add_remove_elements_page.add_element_btn.get_dom_attribute('onclick') == 'addElement()'

    for i in range(4):
        add_remove_elements_page.add_element_btn.click()

    time.sleep(2)

    assert add_remove_elements_page.delete_btns.check_count_elements(4)

    for element in add_remove_elements_page.delete_btns.find_elements():
        assert element.text == 'Delete'

    while add_remove_elements_page.delete_btns.exist():
        add_remove_elements_page.delete_btns.click()

    assert not add_remove_elements_page.delete_btns.exist()

    time.sleep(5)