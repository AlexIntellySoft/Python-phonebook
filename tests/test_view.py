from view import print_message, input_message, show_menu
from unittest.mock import patch

# Simple test functions
def test_print_message():
    print_message("Hello World!")
    print_message("")

def test_input_message():
    with patch("builtins.input", return_value="Alex"):
        input_message("Enter your name: ")

def test_show_menu():
    with patch("builtins.input", return_value="5"):
        show_menu()
