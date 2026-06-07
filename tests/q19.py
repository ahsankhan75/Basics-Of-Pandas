OK_FORMAT = "ok"


test = {
    "name": "q19",
    "points": 5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool(top3_tech.shape == (12, 2))
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool("Planet-271-Alpha" in top3_tech.index and "Planet-264-Beta" in top3_tech.index)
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