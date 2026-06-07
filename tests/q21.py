OK_FORMAT = "ok"

test = {
    "name": "q21",
    "points": 5,
    "suites": [
        {
        "cases": [
            {
            "code": r"""
            >>> bool(faction_system_analysis.shape == (4,12))
            True
            """,
            "hidden": False,
            "locked": False
            },

            {
            "code": r"""
            >>> bool(all(col in str(faction_system_analysis.columns) for col in ["crime_rate", "livability_score", "tech_level"]))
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