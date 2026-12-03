import tempfile, pathlib, sqlite3
from core import run
with tempfile.TemporaryDirectory() as d:
    p=str(pathlib.Path(d)/"test.db")
    result=run("database timeout",p)
    assert result["category"]=="database"
    assert result["status"]=="pending human review"
    with sqlite3.connect(p) as db: assert db.execute("SELECT count(*) FROM incidents").fetchone()[0]==1
