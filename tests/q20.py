OK_FORMAT = "ok"


test = {
    "name": "q20",
    "points": 5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool(pivot_trade.shape == (4, 3))
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(round(pivot_trade.loc["Alpha Centauri", ("mean", "trade_volume")], 4) == 56.210000)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(set(pivot_trade.index) == {"Alpha Centauri", "Andromeda", "Milky Way", "Triangulum Galaxy"})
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