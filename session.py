
current_user = None


def start_session(username):
    global current_user
    current_user = username


def get_current_user():
    return current_user


def end_session():
    global current_user
    current_user = None


def is_logged_in():
    return current_user is not None