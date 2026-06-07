OK_FORMAT = "ok"

test = {
    "name": "q5",
    "points": 5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool(null_per_col['tech_level'] == 10)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(null_per_col['atmosphere_quality'] == 10)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(null_per_col['star_system'] == 0)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    
                    "code": r"""
                    >>> bool(null_per_col.sum() == 20)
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