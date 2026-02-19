class Currency:
    def __init__(self, code: str):
        self._code = code

    @property
    def code(self):
        return self._code