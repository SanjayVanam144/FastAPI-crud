def individual_todo(todo):
    return {
        "id" : str(todo["_id"]),
        "title" : todo["title"],
        "description" : todo["description"],
        "status" : todo["completed"]
    }

def all_todos(todos):
    return [individual_todo(todo) for todo in todos]