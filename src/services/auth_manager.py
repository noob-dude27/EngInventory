class auth_manager:
    def __init__(self):
        pass

    def verify_password(self, given, correct):
        # Temporary
        if given == correct:
            return True
        else:
            return False

    def hash_password(self, password):
        # Temporary
        return password