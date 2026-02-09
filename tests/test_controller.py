from unittest.mock import patch, MagicMock
import controller

def test_add_contact_controller_success():
    mock_pb = MagicMock()
    mock_pb.add_contact.return_value = True

    with patch('controller.view.input_message', side_effect=["Alex", "111111111", "Me"]):
        with patch('controller.view.print_message') as mock_print:
            controller.phonebook = mock_pb

            controller.add_contact_controller()

            mock_pb.add_contact.assert_called_once_with("Alex", "111111111", "Me")

            mock_print.assert_called_with("Contact added successfully!")


def test_add_contact_controller_failure():
    mock_pb = MagicMock()
    mock_pb.add_contact.return_value = False

    with patch('controller.view.input_message', side_effect=["Alex", "", "Me"]):
        with patch('controller.view.print_message') as mock_print:
            controller.phonebook = mock_pb
            controller.add_contact_controller()

            mock_pb.add_contact.assert_called_once_with("Alex", "", "Me")

            mock_print.assert_called_with("Invalid properties contact not added!")


def test_delete_contact_controller_success():
    mock_pb = MagicMock()
    mock_pb.delete_contact.return_value = True

    controller.phonebook = mock_pb

    with patch('controller.view.input_message', side_effect=["1"]):
        with patch('controller.view.print_message') as mock_print:
            controller.delete_contact_controller()

            mock_pb.delete_contact.assert_called_once_with("1")

            mock_print.assert_called_with("Contact deleted successfully!")


def test_delete_contact_controller_failure():
    mock_pb = MagicMock()
    mock_pb.delete_contact.return_value = False

    controller.phonebook = mock_pb

    with patch('controller.view.input_message', side_effect=["1"]):
        with patch('controller.view.print_message') as mock_print:
            controller.delete_contact_controller()

            mock_pb.delete_contact.assert_called_once_with("1")

            mock_print.assert_called_with("Contact not found, try again")


def test_view_all_contacts_controller_success():
    mock_pb = MagicMock()
    mock_pb.get_all_contacts.return_value = [
        {"id": "1", "name": "Alex", "phone": "1111111", "comment": "Me"},
        {"id": "2", "name": "Bob", "phone": "2222222", "comment": "Work"},
    ]

    controller.phonebook = mock_pb

    with patch('controller.view.print_message') as mock_print:
        controller.view_all_contacts_controller()

        mock_print.assert_any_call("ID | Name | Phone | Comment")
        mock_print.assert_any_call("-" * 30)

        mock_print.assert_any_call("1 | Alex | 1111111 | Me")
        mock_print.assert_any_call("2 | Bob | 2222222 | Work")


def test_view_all_contacts_controller_failure():
    mock_pb = MagicMock()
    mock_pb.get_all_contacts.return_value = []

    controller.phonebook = mock_pb

    with patch('controller.view.print_message') as mock_print:
        controller.view_all_contacts_controller()

        mock_print.assert_any_call("No contacts found")


def test_search_by_name_controller_success():
    mock_pb = MagicMock()
    mock_pb.search_by_name.return_value = [
        {"id": "1", "name": "Alex", "phone": "1111111", "comment": "Me"}
    ]

    controller.phonebook = mock_pb

    with patch('controller.view.input_message', return_value="Alex"):
        with patch('controller.view.print_message') as mock_print:
            result = controller.search_by_name_controller()

            mock_pb.search_by_name.assert_called_once_with("Alex")

            mock_print.assert_called_with("1: Alex | 1111111 | Me")

            assert result is True


def test_search_by_name_controller_no_results():
    mock_pb = MagicMock()
    mock_pb.search_by_name.return_value = []

    controller.phonebook = mock_pb

    with patch('controller.view.input_message', return_value="Unknown"):
        with patch('controller.view.print_message') as mock_print:
            result = controller.search_by_name_controller()

            mock_pb.search_by_name.assert_called_once_with("Unknown")
            mock_print.assert_called_with("No contacts found")
            assert result is False


def test_edit_contact_controller_success():
    mock_pb = MagicMock()
    mock_pb.edit_contact.return_value = True

    controller.phonebook = mock_pb

    with patch(
        'controller.view.input_message',
        side_effect=["1", "Alex", "2222222", "Friend"]
    ):
        with patch('controller.view.print_message') as mock_print:
            controller.edit_contact_controller()

            mock_pb.edit_contact.assert_called_once_with(
                "1", "Alex", "2222222", "Friend"
            )

            mock_print.assert_called_with("Contact Updated")


def test_edit_contact_controller_failure():
    mock_pb = MagicMock()
    mock_pb.edit_contact.return_value = False

    controller.phonebook = mock_pb

    with patch(
        'controller.view.input_message',
        side_effect=["1", "Alex", "2222222", "Friend"]
    ):
        with patch('controller.view.print_message') as mock_print:
            controller.edit_contact_controller()

            mock_pb.edit_contact.assert_called_once_with(
                "1", "Alex", "2222222", "Friend"
            )

            mock_print.assert_called_with("Contact not found, try again")


def test_open_contacts_controller_success():
    mock_pb = MagicMock()
    mock_pb.open_contacts.return_value = True

    controller.phonebook = mock_pb

    with patch('controller.view.print_message') as mock_print:
        controller.open_contacts_controller()

        mock_pb.open_contacts.assert_called_once_with("phonebook.csv")
        mock_print.assert_called_with("Contacts Opened")


def test_open_contacts_controller_failure():
    mock_pb = MagicMock()
    mock_pb.open_contacts.return_value = False

    controller.phonebook = mock_pb

    with patch('controller.view.print_message') as mock_print:
        controller.open_contacts_controller()

        mock_pb.open_contacts.assert_called_once_with("phonebook.csv")
        mock_print.assert_called_with("No contacts opened")


def test_save_file_controller_success():
    mock_pb = MagicMock()
    mock_pb.save_file.return_value = True

    controller.phonebook = mock_pb

    with patch('controller.view.print_message') as mock_print:
        controller.save_file_controller()

        mock_pb.save_file.assert_called_once()
        mock_print.assert_called_with("File Saved")


def test_save_file_controller_failure():
    mock_pb = MagicMock()
    mock_pb.save_file.return_value = False

    controller.phonebook = mock_pb

    with patch('controller.view.print_message') as mock_print:
        controller.save_file_controller()

        mock_pb.save_file.assert_called_once()
        mock_print.assert_called_with("File Not Saved")
