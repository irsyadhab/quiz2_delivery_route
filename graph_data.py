graph = {

    # =========================
    # MAIN CENTER
    # =========================
    "Warehouse": {
        "Station": 7,
        "Mall": 4,
        "Cafe": 3,
        "Office": 2
    },

    # =========================
    # LEFT SIDE
    # =========================
    "Airport": {
        "Station": 5
    },

    "Station": {
        "Airport": 5,
        "Warehouse": 7
    },

    # =========================
    # TOP SIDE
    # =========================
    "Hotel": {
        "Cafe": 5
    },

    "Cafe": {
        "Hotel": 5,
        "Restaurant": 6,
        "Warehouse": 3
    },

    "Restaurant": {
        "Cafe": 6
    },

    # =========================
    # RIGHT SIDE
    # =========================
    "Mall": {
        "Warehouse": 4,
        "School": 3
    },

    "School": {
        "Mall": 3,
        "Apartment": 4
    },

    "Apartment": {
        "School": 4,
        "Park": 2
    },

    "Park": {
        "Apartment": 2
    },

    # =========================
    # BOTTOM SIDE
    # =========================
    "Office": {
        "Warehouse": 2,
        "Hospital": 6,
        "Library": 4
    },

    "Hospital": {
        "Office": 6,
        "Supermarket": 3
    },

    "Library": {
        "Office": 4,
        "Supermarket": 2,
        "University": 3
    },

    "Supermarket": {
        "Hospital": 3,
        "Library": 2
    },

    "University": {
        "Library": 3
    }
}