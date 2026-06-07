OK_FORMAT = "ok"


test = {
    "name": "q13b",
    "points": 2.5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool(merged_df.shape[0] == 200)
                    True
                    """,
                    "hidden": False,
                    "locked": False
                },
                {
                    "code": r"""
                    >>> bool(set(merged_df.columns) == {'star_system','livability_score','tech_level','resource_index','atmosphere_quality','trade_volume','crime_rate','development_index','Ruling Faction','Federation ID'})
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