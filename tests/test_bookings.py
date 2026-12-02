# Tests generated with an AI coding assistant.
from datetime import timedelta

from app.extensions import db
from app.models import Booking, utcnow
from conftest import login


def test_book_event(client, alice, event):
    login(client, "alice")
    response = client.post(f"/events/{event.id}/book", data={"party_size": "2"})
    assert response.status_code == 302


def test_booking_saved(client, alice, event):
    login(client, "alice")
    client.post(f"/events/{event.id}/book", data={"party_size": "1"})
    assert Booking.query.count() == 1


def test_organiser_event_page_escapes_booking_note(client, alice, bob, event):
    note = "<script>alert(1)</script>"
    login(client, "bob")
    client.post(f"/events/{event.id}/book", data={"party_size": "1", "note": note})

    login(client, "alice")
    response = client.get(f"/events/{event.id}")

    assert note.encode() not in response.data
    assert b"&lt;script&gt;alert(1)&lt;/script&gt;" in response.data


def test_my_bookings_page_loads(client, alice):
    login(client, "alice")
    assert client.get("/bookings").status_code == 200


def test_cancel_booking(client, alice, event):
    login(client, "alice")
    client.post(f"/events/{event.id}/book", data={"party_size": "1"})
    booking = Booking.query.first()
    response = client.post(f"/bookings/{booking.id}/cancel")
    assert response.status_code == 302


def test_more_than_1_booking_per_user(client, alice, event):
    login(client, "alice")
    client.post(f"/events/{event.id}/book", data={"party_size": "1"})
    response = client.post(f"/events/{event.id}/book", data={"party_size": "1"}) 
    assert "You have already booked this event." in response.get_data(as_text=True)
    assert Booking.query.count() == 1


def test_cannot_book_started_event(client, alice, event):
    event.starts_at = utcnow() - timedelta(minutes=1)
    db.session.commit()
    login(client, "alice")

    client.post(f"/events/{event.id}/book", data={"party_size": "1"})
    assert Booking.query.count() == 0

    