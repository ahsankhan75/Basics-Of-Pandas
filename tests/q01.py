OK_FORMAT = "ok"

test = {
    "name": "q1",
    "points": 2.5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool('df' in globals())
                    True
                    >>> isinstance(df, pd.DataFrame)
                    True
                    >>> bool(df.shape == (200, 8))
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
