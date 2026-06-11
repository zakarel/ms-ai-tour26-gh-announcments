"""
Jupiter Tour Corp — Data Models
Simple dataclass-based models for rooms, passengers, and bookings.
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Room:
    """Represents a bookable room aboard the JTC Odyssey."""

    id: str
    name: str
    deck: int
    type: str
    capacity: int
    amenities: List[str]
    price_per_night_usd: float
    available: bool = True

    def display_price(self) -> str:
        if self.price_per_night_usd == 0:
            return "Complimentary"
        return f"${self.price_per_night_usd:,.0f} / night"

    def status_label(self) -> str:
        return "Available" if self.available else "Booked"

    def __str__(self) -> str:
        return (
            f"[{self.id}] {self.name} — Deck {self.deck} | "
            f"{self.type} | Capacity: {self.capacity} | "
            f"{self.display_price()} | {self.status_label()}"
        )


@dataclass
class Passenger:
    """Represents a passenger travelling aboard the JTC Odyssey."""

    name: str
    email: str
    passport_id: str
    vip: bool = False

    def __str__(self) -> str:
        tier = "VIP " if self.vip else ""
        return f"{tier}Passenger: {self.name} ({self.email})"


@dataclass
class Booking:
    """Represents a confirmed room booking."""

    booking_id: str
    passenger: Passenger
    room: Room
    check_in: str
    check_out: str
    nights: int
    status: str = "CONFIRMED"

    @property
    def total_usd(self) -> float:
        return self.nights * self.room.price_per_night_usd

    def summary(self) -> str:
        lines = [
            "=" * 56,
            f"  BOOKING CONFIRMATION — {self.booking_id}",
            "=" * 56,
            f"  Passenger : {self.passenger.name}",
            f"  Room      : {self.room.name} ({self.room.id})",
            f"  Deck      : {self.room.deck}",
            f"  Type      : {self.room.type}",
            f"  Check-in  : {self.check_in}",
            f"  Check-out : {self.check_out}",
            f"  Nights    : {self.nights}",
            f"  Total     : ${self.total_usd:,.0f}",
            f"  Status    : {self.status}",
            "=" * 56,
        ]
        return "\n".join(lines)

    def __str__(self) -> str:
        return (
            f"Booking {self.booking_id}: {self.passenger.name} → "
            f"{self.room.name} ({self.check_in} – {self.check_out}) | "
            f"${self.total_usd:,.0f} | {self.status}"
        )
