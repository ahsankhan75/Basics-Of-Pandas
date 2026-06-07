OK_FORMAT = 'ok'

test = {
    "name": "q3",
    "points": 0,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool(set(df.columns) == {'planet_name', 'star_system', 'livability_score', 'tech_level', 'resource_index', 'atmosphere_quality', 'trade_volume', 'crime_rate'})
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