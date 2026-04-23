MEMORY_DB = {}

def get_memory(user_id):
    return MEMORY_DB.get(user_id, [])

def save_memory(user_id, data):
    MEMORY_DB.setdefault(user_id, []).append(data)
