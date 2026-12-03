import sqlite3, uuid
from llm import generate

def run(question, db_path="incidents.db"):
    state={"id":str(uuid.uuid4()),"incident":question,"category":"database" if "database" in question.lower() else "application"}
    state["evidence"]={"database":"Synthetic metric: connection pool exhausted","application":"Synthetic metric: elevated HTTP 500 rate"}[state["category"]]
    state["resolution"]=generate("Suggest diagnostic steps for "+question,state["evidence"])
    state["status"]="pending human review"
    with sqlite3.connect(db_path) as db:
        db.execute("CREATE TABLE IF NOT EXISTS incidents (id TEXT PRIMARY KEY, category TEXT, status TEXT)")
        db.execute("INSERT INTO incidents VALUES (?,?,?)",(state["id"],state["category"],state["status"]))
    return state
