from enum import Enum, auto

class status_codes(Enum):
    SUCCESS = auto()

    # Authentication
    INVALID_CREDENTIALS = auto()
    USER_NOT_FOUND = auto()

    # Registration
    USER_ALREADY_EXISTS = auto()
    PASSWORD_MISMATCH = auto()
    INVALID_INPUT = auto()

    # Database
    DATABASE_ERROR = auto()

    # General
    UNKNOWN_ERROR = auto()