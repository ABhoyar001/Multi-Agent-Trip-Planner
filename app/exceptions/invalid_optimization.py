class InvalidOptimizationException(Exception):
    """
    Raised when an invalid optimization strategy is provided.
    """

    def __init__(self, optimization: str):
        super().__init__(
            f"Invalid optimization '{optimization}'. "
            "Allowed values are: distance, cost, time."
        )
