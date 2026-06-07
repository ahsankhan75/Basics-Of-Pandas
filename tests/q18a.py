OK_FORMAT = "ok"


test = {
    "name": "q18a",
    "points": 5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool(rich_planet_counts["Alpha Centauri"] == 12)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(rich_planet_counts["Andromeda"] == 5)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(rich_planet_counts["Milky Way"] == 12)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(rich_planet_counts["Triangulum Galaxy"] == 10)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                }
                
            ],
            "scored": True,
            "setup": "",
            "teardown": "",
            "type": "doctest"
        }
    ]
}