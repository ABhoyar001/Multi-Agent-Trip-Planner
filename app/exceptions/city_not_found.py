class CityNotFoundException(Exception):
    """
    Raised when a city does not exist.
    """

    def __init__(self, city: str):
        super().__init__(f"City '{city}' does not exist.")
