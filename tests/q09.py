OK_FORMAT = "ok"


test = {
    "name": "q9",
    "points": 5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool(len(safe_havens) == 7)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> set(safe_havens) == { "Planet-116-Prime", "Planet-126-Beta", "Planet-247-Alpha", "Planet-252-Alpha", "Planet-256-Alpha", "Planet-264-Beta", "Planet-273-Alpha"}
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
            ],
            "scored": True,
            "setup": "",
            "teardown": "",
            "type": "doctest"
        }
    ]
}