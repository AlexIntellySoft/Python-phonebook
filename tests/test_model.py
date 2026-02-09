import pytest
import model

def test_get_all_contacts():
    pb = model.Phonebook()

    pb.add_contact("Alex", "1111111", "Me")
    pb.add_contact("Bob", "2222222", "Work")

    contacts = pb.get_all_contacts()

    assert len(contacts) == 2
    assert contacts[0]["name"] == "Alex"
    assert contacts[1]["name"] == "Bob"


@pytest.mark.parametrize("name,phone,comment,expected", [
    ("Alex", "111-1111", "Work", True),
    ("", "111-1111", "Work", False),
    ("A"*101, "111-1111", "Work", False),
    ("Alex", "", "Work", False),
    ("Alex", "111"*10, "Work", False),
])
def test_add_contact(name, phone, comment, expected):
    pb = model.Phonebook()
    assert pb.add_contact(name, phone, comment) is expected



def test_delete_contact():
    pb =  model.Phonebook()
    pb.add_contact("Alex", "1111111", "Me")
    pb.add_contact("Bob", "2222222", "Work")

    pb.delete_contact('1')

    assert len(pb.contacts) == 1
    assert pb.contacts[0]["name"] == "Bob"
    assert pb.contacts[0]["id"] == 2


def test_view_all_contacts():
    pb = model.Phonebook()

    pb.add_contact("Alex", "1111111", "Me")
    assert pb.view_all_contacts() == True
    pb.delete_contact("1")
    assert pb.view_all_contacts() == False


def test_open_contacts(tmp_path):
    file = tmp_path/ "contacts.csv"
    file.write_text("id,name,phone,comment\n1,Alex,111111111,Me\n")

    pb = model.Phonebook()
    result = pb.open_contacts(file)

    assert result is True
    assert len(pb.contacts) == 1


def test_search_by_name():
    pb = model.Phonebook()

    pb.add_contact("Alex", "1111111", "Me")
    pb.add_contact("Bob", "2222222", "Work")

    results = pb.search_by_name("Alex")

    assert len(results) == 1
    assert results[0]["name"] == "Alex"


def test_edit_contact():
    pb = model.Phonebook()

    pb.add_contact("Alex", "1111111", "Me")
    pb.add_contact("Bob", "2222222", "Work")

    result = pb.edit_contact("1", "Alex", "2222223", "Work")

    assert result is True
    assert pb.contacts[0]["phone"] == "2222223"


def test_save_file(tmp_path):
    filename = tmp_path / "contacts.csv"

    pb = model.Phonebook()
    pb.add_contact("Alex", "1111111", "Me")
    pb.add_contact("Bob", "2222222", "Work")

    result = pb.save_file(str(filename))

    assert result is True

    content = filename.read_text()
    lines = content.strip().split("\n")

    assert len(lines) == 3








