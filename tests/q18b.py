OK_FORMAT = "ok"


test = {
    "name": "q18b",
    "points": 5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> 'crime_level' in merged_df.columns
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(merged_df["crime_level"].size == 200)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool('crime_level_stats' in globals())
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> set(merged_df["crime_level"]) == {"Low", "Moderate", "High"}
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(crime_level_stats.shape == (12,2))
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

