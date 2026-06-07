OK_FORMAT = "ok"


test = {
    "name": "q6",
    "points": 0,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool("Milky W." not in df["star_system"].values)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool("Milky Way" in df["star_system"].values)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
              {
                    "code": r"""
                    >>> bool("Androm." not in df["star_system"].values)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool("Andromeda" in df["star_system"].values)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool("Triangulum" not in df["star_system"].values)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool("Triangulum Galaxy" in df["star_system"].values)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool("Centauri" not in df["star_system"].values)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool("Alpha Centauri" in df["star_system"].values)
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