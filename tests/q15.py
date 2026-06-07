OK_FORMAT = "ok"


test = {
    "name": "q15",
    "points": 5,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> bool(set(old_tech_worlds) == {'Planet-105-Gamma','Planet-113-Alpha','Planet-124-Alpha'})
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