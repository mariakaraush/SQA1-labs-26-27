from app.booking_rules import booking_error, places_remaining


def test_places_remaining():
    # Capacity 10, with bookings of 2 and 3 places: 5 should be left
    assert places_remaining(10, [2, 3]) == 5


def test_valid_booking_has_no_error():
    # Capacity 10, no bookings yet: booking 2 places should be allowed (no error)
    assert booking_error(10, [], 2) is None


def test_full_event_is_rejected():
    # Capacity 5, already full with one booking of 5: booking 1 more should be rejected
    assert booking_error(5, [5], 1) is not None


def test_party_size_of_one_is_allowed():
    assert booking_error(10, [], 1) is None


def test_party_size_of_zero_is_rejected():
    assert booking_error(10, [], 0) == "Please book at least one place."


def test_party_size_exceeding_max_is_rejected():
    assert booking_error(10, [], 5) == "You can book at most 4 places."


def test_party_size_equal_to_max_party_is_allowed():
    assert booking_error(10, [], 4) is None


def test_booking_error_when_not_enough_places_left():
    # Capacity 10, with bookings of 3 and 4 places: only 3 left, booking 4 should be rejected
    assert booking_error(10, [3, 4], 4) == "Sorry, there are not enough places left."


def test_party_size_equal_to_remaining_places_is_allowed():
    # Capacity 10, with bookings of 3 and 4 places: only 3 left, booking 3 should be allowed
    assert booking_error(10, [3, 4], 3) is None
