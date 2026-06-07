OK_FORMAT = "ok"


test = {
    "name": "q18c",
    "points": 5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool("habitable_systems_df" in globals())
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(habitable_systems_df.shape in [(94,11), (46,11)])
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