OK_FORMAT = "ok"


test = {
    "name": "q7",
    "points": 5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> 'unique_systems' in globals()
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> set(unique_systems) == {"Triangulum Galaxy","Alpha Centauri","Milky Way","Andromeda"}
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