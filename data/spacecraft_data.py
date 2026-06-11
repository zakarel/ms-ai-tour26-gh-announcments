"""
Jupiter Tour Corp — Static Spacecraft & Room Data
All data in this file is pre-defined for demo / presentation purposes.
"""

# ---------------------------------------------------------------------------
# Spacecraft manifest
# ---------------------------------------------------------------------------
SPACECRAFT = {
    "id": "JTC-ODYSSEY-01",
    "name": "JTC Odyssey",
    "class": "Interplanetary Luxury Cruiser",
    "capacity": 240,
    "departure": "2026-09-01",
    "arrival_jupiter": "2027-03-15",
    "cruise_speed_km_s": 18.5,
    "distance_km": 628_730_000,
}

# ---------------------------------------------------------------------------
# Room catalogue
# Each room has:
#   id, name, deck, type, capacity, amenities, price_per_night_usd, available
# ---------------------------------------------------------------------------
ROOMS = [
    # ── Observation Deck Suites ────────────────────────────────────────────
    {
        "id": "OBS-101",
        "name": "Ganymede Vista Suite",
        "deck": 10,
        "type": "Observation Suite",
        "capacity": 2,
        "amenities": ["360° panoramic dome", "king bed", "zero-g lounge", "AI concierge"],
        "price_per_night_usd": 4_200,
        "available": True,
    },
    {
        "id": "OBS-102",
        "name": "Callisto Panorama Suite",
        "deck": 10,
        "type": "Observation Suite",
        "capacity": 2,
        "amenities": ["360° panoramic dome", "queen bed", "zero-g lounge", "AI concierge"],
        "price_per_night_usd": 3_900,
        "available": True,
    },
    {
        "id": "OBS-103",
        "name": "Europa Horizon Suite",
        "deck": 10,
        "type": "Observation Suite",
        "capacity": 4,
        "amenities": ["panoramic porthole wall", "2 double beds", "private lounge"],
        "price_per_night_usd": 5_800,
        "available": False,  # already booked
    },
    # ── Science Labs ──────────────────────────────────────────────────────
    {
        "id": "LAB-201",
        "name": "Jovian Research Lab Alpha",
        "deck": 5,
        "type": "Science Lab",
        "capacity": 8,
        "amenities": ["telescope array", "micro-gravity bench", "holographic display", "data uplink"],
        "price_per_night_usd": 1_500,
        "available": True,
    },
    {
        "id": "LAB-202",
        "name": "Jovian Research Lab Beta",
        "deck": 5,
        "type": "Science Lab",
        "capacity": 6,
        "amenities": ["spectrometer", "sample storage", "holographic display"],
        "price_per_night_usd": 1_200,
        "available": True,
    },
    # ── Crew Quarters ─────────────────────────────────────────────────────
    {
        "id": "CRW-301",
        "name": "Io Crew Cabin",
        "deck": 3,
        "type": "Crew Quarters",
        "capacity": 1,
        "amenities": ["single bunk", "personal storage", "entertainment screen"],
        "price_per_night_usd": 450,
        "available": True,
    },
    {
        "id": "CRW-302",
        "name": "Amalthea Crew Cabin",
        "deck": 3,
        "type": "Crew Quarters",
        "capacity": 1,
        "amenities": ["single bunk", "personal storage", "entertainment screen"],
        "price_per_night_usd": 450,
        "available": True,
    },
    {
        "id": "CRW-303",
        "name": "Metis Crew Cabin",
        "deck": 3,
        "type": "Crew Quarters",
        "capacity": 2,
        "amenities": ["bunk beds", "shared storage", "entertainment screen"],
        "price_per_night_usd": 600,
        "available": False,
    },
    # ── Conference & Meeting Rooms ─────────────────────────────────────────
    {
        "id": "CNF-401",
        "name": "Mission Briefing Room",
        "deck": 7,
        "type": "Conference Room",
        "capacity": 20,
        "amenities": ["holographic projector", "surround display wall", "catering station"],
        "price_per_night_usd": 2_000,
        "available": True,
    },
    {
        "id": "CNF-402",
        "name": "Deep Space Boardroom",
        "deck": 7,
        "type": "Conference Room",
        "capacity": 12,
        "amenities": ["AI meeting assistant", "secure comms uplink", "catering station"],
        "price_per_night_usd": 1_800,
        "available": True,
    },
    # ── VIP Suites ────────────────────────────────────────────────────────
    {
        "id": "VIP-501",
        "name": "Jupiter Grand Presidential Suite",
        "deck": 11,
        "type": "VIP Suite",
        "capacity": 4,
        "amenities": [
            "private observation dome",
            "2 king beds",
            "jacuzzi pod",
            "personal chef service",
            "dedicated AI butler",
            "priority boarding",
        ],
        "price_per_night_usd": 12_500,
        "available": True,
    },
    {
        "id": "VIP-502",
        "name": "Great Red Spot Executive Suite",
        "deck": 11,
        "type": "VIP Suite",
        "capacity": 2,
        "amenities": [
            "private observation dome",
            "king bed",
            "jacuzzi pod",
            "personal chef service",
            "dedicated AI butler",
        ],
        "price_per_night_usd": 9_800,
        "available": False,
    },
    # ── Wellness & Recreation ──────────────────────────────────────────────
    {
        "id": "REC-601",
        "name": "Zero-G Fitness Center",
        "deck": 4,
        "type": "Recreation",
        "capacity": 15,
        "amenities": ["magnetic treadmills", "resistance gym", "yoga studio", "trainer AI"],
        "price_per_night_usd": 0,
        "available": True,
    },
    {
        "id": "REC-602",
        "name": "Cosmic Spa & Wellness Retreat",
        "deck": 4,
        "type": "Recreation",
        "capacity": 6,
        "amenities": ["floatation pods", "aromatherapy bay", "holistic AI therapist"],
        "price_per_night_usd": 800,
        "available": True,
    },
]

# ---------------------------------------------------------------------------
# Pre-seeded bookings (static demo data)
# ---------------------------------------------------------------------------
DEMO_BOOKINGS = [
    {
        "booking_id": "BKG-0001",
        "passenger_name": "Dr. Elena Vasquez",
        "room_id": "OBS-103",
        "check_in": "2026-09-01",
        "check_out": "2027-03-15",
        "nights": 195,
        "total_usd": 195 * 5_800,
        "status": "CONFIRMED",
    },
    {
        "booking_id": "BKG-0002",
        "passenger_name": "Capt. Marcus Webb",
        "room_id": "CRW-303",
        "check_in": "2026-09-01",
        "check_out": "2027-03-15",
        "nights": 195,
        "total_usd": 195 * 600,
        "status": "CONFIRMED",
    },
    {
        "booking_id": "BKG-0003",
        "passenger_name": "Ambassador Yuki Tanaka",
        "room_id": "VIP-502",
        "check_in": "2026-09-01",
        "check_out": "2027-03-15",
        "nights": 195,
        "total_usd": 195 * 9_800,
        "status": "CONFIRMED",
    },
]

# ---------------------------------------------------------------------------
# Mission timeline (key milestones)
# ---------------------------------------------------------------------------
MISSION_TIMELINE = [
    {"day": 0,   "event": "Departure from Earth Orbital Station Alpha"},
    {"day": 14,  "event": "Moon flyby — Luna gravitational slingshot"},
    {"day": 30,  "event": "Mars closest approach — optional surface excursion"},
    {"day": 90,  "event": "Asteroid Belt transit begins"},
    {"day": 120, "event": "Asteroid Belt transit ends"},
    {"day": 150, "event": "Jupiter system entry — Io volcanic observation window"},
    {"day": 165, "event": "Europa close flyby — ocean plume observation"},
    {"day": 180, "event": "Ganymede Station rendezvous & resupply"},
    {"day": 195, "event": "Jupiter orbital insertion — arrival celebration!"},
]
