class RouteNotFoundException(Exception):
    """
    Raised when no route exists.
    """

    def __init__(self, source: str, destination: str):
        super().__init__(f"No route exists between '{source}' and '{destination}'.")
