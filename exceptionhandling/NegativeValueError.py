class NegativeValueError(Exception):
    def __init__(self, value):
        self.value=value

    def __str__(self):
        return f"Negative Value encoutered : {self.value} is negative"
