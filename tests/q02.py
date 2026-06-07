OK_FORMAT = 'ok'

test = {
    "name": "q2",
    "points": 2.5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool(isinstance(summary_stats, pd.DataFrame))
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(summary_stats.shape == (8,6)) 
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(round(summary_stats.loc['mean', 'Livability Score'], 6) == 5.077100) # Rounding to be safe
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