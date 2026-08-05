class InvalidTripRequestException(Exception):
    """
    Raised when a trip request is invalid.
    """

    def __init__(self, message: str):
        super().__init__(message)
