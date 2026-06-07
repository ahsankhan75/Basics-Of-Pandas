OK_FORMAT = "ok"


test = {
    "name": "q16",
    "points": 5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool(subset_check.shape == (3, 3))
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(round(subset_check.loc["Planet-102-Alpha", "trade_volume"], 2) == 26.33)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(subset_check.loc["Planet-101-Gamma", "Ruling Faction"] == "Trade Federation")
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