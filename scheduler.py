"""
Jupiter Tour Corp — Room Scheduler
Handles listing, filtering, and booking rooms aboard the JTC Odyssey.
Data is loaded from the static catalogue in data/spacecraft_data.py.
"""

from __future__ import annotations

import re
import uuid
from typing import List, Optional

from data.spacecraft_data import DEMO_BOOKINGS, ROOMS
from models import Booking, Passenger, Room


def _make_email(name: str) -> str:
    """Convert a passenger name to a safe lowercase email local-part."""
    local = name.lower().strip()
    local = re.sub(r"[^a-z0-9]+", ".", local)  # keep only alphanumerics, collapse rest to dots
    local = local.strip(".")
    return f"{local}@jtc.space"


class Scheduler:
    """Core scheduling engine for Jupiter Tour Corp."""

    def __init__(self) -> None:
        self.rooms: List[Room] = [Room(**r) for r in ROOMS]
        self.bookings: List[Booking] = self._load_demo_bookings()

    # ------------------------------------------------------------------
    # Room queries
    # ------------------------------------------------------------------

    def list_rooms(
        self,
        room_type: Optional[str] = None,
        available_only: bool = False,
        max_price: Optional[float] = None,
    ) -> List[Room]:
        """Return rooms filtered by optional criteria."""
        results = self.rooms
        if room_type:
            results = [r for r in results if r.type.lower() == room_type.lower()]
        if available_only:
            results = [r for r in results if r.available]
        if max_price is not None:
            results = [r for r in results if r.price_per_night_usd <= max_price]
        return results

    def get_room(self, room_id: str) -> Optional[Room]:
        """Return a room by its ID, or None if not found."""
        for room in self.rooms:
            if room.id == room_id:
                return room
        return None

    def available_rooms(self) -> List[Room]:
        """Shortcut: all currently available rooms."""
        return self.list_rooms(available_only=True)

    # ------------------------------------------------------------------
    # Booking operations
    # ------------------------------------------------------------------

    def book_room(
        self,
        passenger: Passenger,
        room_id: str,
        check_in: str,
        check_out: str,
        nights: int,
    ) -> Booking:
        """
        Create a new booking for a passenger.

        Raises:
            ValueError: if the room does not exist or is not available.
        """
        room = self.get_room(room_id)
        if room is None:
            raise ValueError(f"Room '{room_id}' not found.")
        if not room.available:
            raise ValueError(f"Room '{room_id}' ({room.name}) is not available.")

        booking_id = f"BKG-{str(uuid.uuid4())[:8].upper()}"
        booking = Booking(
            booking_id=booking_id,
            passenger=passenger,
            room=room,
            check_in=check_in,
            check_out=check_out,
            nights=nights,
            status="CONFIRMED",
        )
        room.available = False
        self.bookings.append(booking)
        return booking

    def cancel_booking(self, booking_id: str) -> bool:
        """Cancel an existing booking and release the room."""
        for booking in self.bookings:
            if booking.booking_id == booking_id:
                booking.status = "CANCELLED"
                booking.room.available = True
                return True
        return False

    def get_booking(self, booking_id: str) -> Optional[Booking]:
        """Return a booking by ID."""
        for booking in self.bookings:
            if booking.booking_id == booking_id:
                return booking
        return None

    def bookings_for_passenger(self, passenger_name: str) -> List[Booking]:
        """Return all bookings for a given passenger name."""
        return [b for b in self.bookings if b.passenger.name == passenger_name]

    # ------------------------------------------------------------------
    # Statistics
    # ------------------------------------------------------------------

    def occupancy_summary(self) -> dict:
        """Return a simple occupancy summary."""
        total = len(self.rooms)
        booked = sum(1 for r in self.rooms if not r.available)
        return {
            "total_rooms": total,
            "booked": booked,
            "available": total - booked,
            "occupancy_pct": round(booked / total * 100, 1) if total else 0,
        }

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _load_demo_bookings(self) -> List[Booking]:
        """Seed the scheduler with pre-defined demo bookings."""
        bookings: List[Booking] = []
        for data in DEMO_BOOKINGS:
            room = self.get_room(data["room_id"])
            if room is None:
                continue
            passenger = Passenger(
                name=data["passenger_name"],
                email=_make_email(data["passenger_name"]),
                passport_id=f"JTC-DEMO-{data['booking_id']}",
            )
            booking = Booking(
                booking_id=data["booking_id"],
                passenger=passenger,
                room=room,
                check_in=data["check_in"],
                check_out=data["check_out"],
                nights=data["nights"],
                status=data["status"],
            )
            bookings.append(booking)
        return bookings
