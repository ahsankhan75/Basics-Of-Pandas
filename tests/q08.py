OK_FORMAT = "ok"


test = {
    "name": "q8",
    "points": 5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> 'system_counts' in globals()
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(system_counts["Milky Way"] == 46)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(system_counts.sum() == 200)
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