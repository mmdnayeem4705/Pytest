users = {}


def add_user(username, password):
    users[username] = password


def remove_user(username):
    users.pop(username, None)