OK_FORMAT = "ok"


test = {
    "name": "q14",
    "points": 5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool("Planet-219-Alpha" in rebel_bases and "Planet-235-Prime" in rebel_bases)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(len(rebel_bases)==20)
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