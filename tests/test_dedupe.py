from minibench.dedupe import dedupe_contacts


def test_preserves_phone_when_newest_row_has_blank_phone():
    rows = [
        {
            "email": "A@example.com",
            "name": "A Old",
            "phone": "555-0100",
            "updated_at": 10,
        },
        {
            "email": "a@example.com",
            "name": "A New",
            "phone": "",
            "updated_at": 20,
        },
    ]

    [contact] = dedupe_contacts(rows)
    assert contact["name"] == "A New"
    assert contact["phone"] == "555-0100"

