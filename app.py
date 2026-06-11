"""
Jupiter Tour Corp — Main Application
Interactive CLI demo for spacecraft room scheduling.

Usage:
    python app.py
"""

import sys

from data.spacecraft_data import MISSION_TIMELINE, SPACECRAFT
from models import Passenger
from scheduler import Scheduler

# ── ANSI colour helpers (no external deps) ───────────────────────────────────
RESET  = "\033[0m"
BOLD   = "\033[1m"
CYAN   = "\033[96m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
RED    = "\033[91m"
MAGENTA = "\033[95m"
DIM    = "\033[2m"


def c(text: str, colour: str) -> str:
    return f"{colour}{text}{RESET}"


# ── Banner ────────────────────────────────────────────────────────────────────

BANNER = rf"""
{CYAN}{BOLD}
     ██╗██╗   ██╗██████╗ ██╗████████╗███████╗██████╗
     ██║██║   ██║██╔══██╗██║╚══██╔══╝██╔════╝██╔══██╗
     ██║██║   ██║██████╔╝██║   ██║   █████╗  ██████╔╝
██   ██║██║   ██║██╔═══╝ ██║   ██║   ██╔══╝  ██╔══██╗
╚█████╔╝╚██████╔╝██║     ██║   ██║   ███████╗██║  ██║
 ╚════╝  ╚═════╝ ╚═╝     ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
{RESET}
{YELLOW}{BOLD}           ✦  T O U R   C O R P  ✦{RESET}
{DIM}        Your luxury gateway to the Jovian system{RESET}

{MAGENTA}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RESET}
"""


def print_banner() -> None:
    print(BANNER)


# ── Helpers ───────────────────────────────────────────────────────────────────

def print_section(title: str) -> None:
    print(f"\n{CYAN}{BOLD}{'─' * 56}{RESET}")
    print(f"{CYAN}{BOLD}  {title}{RESET}")
    print(f"{CYAN}{BOLD}{'─' * 56}{RESET}")


def pause() -> None:
    input(f"\n{DIM}  Press Enter to continue…{RESET}\n")


# ── Feature screens ───────────────────────────────────────────────────────────

def show_spacecraft_info() -> None:
    print_section("SPACECRAFT MANIFEST — JTC Odyssey")
    sc = SPACECRAFT
    fields = [
        ("Vessel ID",      sc["id"]),
        ("Name",           sc["name"]),
        ("Class",          sc["class"]),
        ("Passenger Cap.", sc["capacity"]),
        ("Departure",      sc["departure"]),
        ("Arrival",        sc["arrival_jupiter"]),
        ("Cruise Speed",   f"{sc['cruise_speed_km_s']} km/s"),
        ("Total Distance", f"{sc['distance_km']:,} km"),
    ]
    for label, value in fields:
        print(f"  {YELLOW}{label:<18}{RESET} {value}")


def show_mission_timeline() -> None:
    print_section("MISSION TIMELINE")
    for milestone in MISSION_TIMELINE:
        day_label = c(f"Day {milestone['day']:>4}", MAGENTA)
        print(f"  {day_label}  {milestone['event']}")


def show_all_rooms(scheduler: Scheduler) -> None:
    print_section("ROOM CATALOGUE — JTC Odyssey")
    rooms = scheduler.list_rooms()
    for room in rooms:
        status_colour = GREEN if room.available else RED
        status = c(f"[{room.status_label():>9}]", status_colour)
        price  = c(room.display_price(), YELLOW)
        print(
            f"  {status}  {BOLD}{room.id}{RESET}  {room.name}\n"
            f"           Deck {room.deck} | {room.type} | "
            f"Cap: {room.capacity} | {price}"
        )
        print(f"           Amenities: {', '.join(room.amenities)}")
        print()


def show_available_rooms(scheduler: Scheduler) -> None:
    print_section("AVAILABLE ROOMS")
    available = scheduler.available_rooms()
    if not available:
        print(c("  No rooms currently available.", RED))
        return
    for room in available:
        price = c(room.display_price(), YELLOW)
        print(f"  {GREEN}✔{RESET} {BOLD}{room.id}{RESET}  {room.name}")
        print(f"      Deck {room.deck} | {room.type} | Cap: {room.capacity} | {price}")
        print()


def show_bookings(scheduler: Scheduler) -> None:
    print_section("CURRENT BOOKINGS")
    if not scheduler.bookings:
        print(c("  No bookings on record.", DIM))
        return
    for booking in scheduler.bookings:
        colour = GREEN if booking.status == "CONFIRMED" else RED
        status = c(booking.status, colour)
        print(
            f"  {BOLD}{booking.booking_id}{RESET}  "
            f"{booking.passenger.name:<28} "
            f"{booking.room.name:<34} "
            f"{status}"
        )


def show_occupancy(scheduler: Scheduler) -> None:
    print_section("OCCUPANCY DASHBOARD")
    summary = scheduler.occupancy_summary()
    bar_width = 40
    filled = int(bar_width * summary["occupancy_pct"] / 100)
    bar = c("█" * filled, MAGENTA) + c("░" * (bar_width - filled), DIM)
    print(f"  {bar}  {YELLOW}{summary['occupancy_pct']}%{RESET}")
    print()
    print(f"  {'Total rooms':<20} {summary['total_rooms']}")
    print(f"  {GREEN}{'Available':<20}{RESET} {summary['available']}")
    print(f"  {RED}{'Booked':<20}{RESET} {summary['booked']}")


def demo_new_booking(scheduler: Scheduler) -> None:
    """Walk through creating a new demo booking interactively."""
    print_section("NEW BOOKING DEMO")

    available = scheduler.available_rooms()
    if not available:
        print(c("  All rooms are currently booked.", RED))
        return

    # Pick the first available room for the live demo
    room = available[0]
    passenger = Passenger(
        name="Alex Rivera",
        email="alex.rivera@jtc.space",
        passport_id="EARTH-2026-AR-9981",
        vip=False,
    )

    print(f"  Booking {BOLD}{room.name}{RESET} for {BOLD}{passenger.name}{RESET}…\n")
    booking = scheduler.book_room(
        passenger=passenger,
        room_id=room.id,
        check_in=SPACECRAFT["departure"],
        check_out=SPACECRAFT["arrival_jupiter"],
        nights=195,
    )
    print(booking.summary())


# ── Main menu ─────────────────────────────────────────────────────────────────

MENU_OPTIONS = [
    ("1", "Spacecraft Information",    lambda s: show_spacecraft_info()),
    ("2", "Mission Timeline",          lambda s: show_mission_timeline()),
    ("3", "All Rooms",                 show_all_rooms),
    ("4", "Available Rooms",           show_available_rooms),
    ("5", "Current Bookings",          show_bookings),
    ("6", "Occupancy Dashboard",       show_occupancy),
    ("7", "Demo: Create New Booking",  demo_new_booking),
    ("0", "Exit",                      None),
]


def print_menu() -> None:
    print_section("MAIN MENU")
    for key, label, _ in MENU_OPTIONS:
        colour = RED if key == "0" else CYAN
        print(f"  {c(f'[{key}]', colour)}  {label}")
    print()


def main() -> None:
    print_banner()
    scheduler = Scheduler()

    while True:
        print_menu()
        choice = input(f"  {YELLOW}Select an option: {RESET}").strip()
        print()

        for key, _, action in MENU_OPTIONS:
            if choice == key:
                if action is None:
                    print(c("\n  Safe travels, and enjoy the Jovian view!  🪐\n", CYAN))
                    sys.exit(0)
                action(scheduler)
                break
        else:
            print(c("  Unknown option. Please try again.", RED))

        pause()


if __name__ == "__main__":
    main()
