class Program:
    def __init__(self, programName, faculty=None):
        self._programName = programName
        self._faculty = faculty          # Program -> Faculty

    def __str__(self):
        if self._faculty is not None:
            return f"Program : {self.programName} ({self._faculty.facultyName})"
        return f"Program : {self.programName}"

    @property
    def programName(self):
        return self._programName

    @programName.setter
    def programName(self, value):
        self._programName = value

    @property
    def faculty(self):
        return self._faculty

    @faculty.setter
    def faculty(self, value):
        self._faculty = value
