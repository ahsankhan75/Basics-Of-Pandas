OK_FORMAT = "ok"


test = {
    "name": "q17",
    "points": 5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool(system_stats.shape == (4, 3))
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(set(system_stats.columns) == {"count", "mean_livability", "mean_trade"})
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(system_stats.index[0] == "Milky Way")
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(round(system_stats.loc["Milky Way", "mean_trade"], 5) == 55.33587)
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