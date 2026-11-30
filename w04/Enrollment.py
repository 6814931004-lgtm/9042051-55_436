class Enrollment:
    """การลงทะเบียนของนักศึกษา 1 คน ใน 1 ภาคเรียน: Enrollment -> Student, Course[]"""

    def __init__(self, student, semester, year):
        self._student = student
        self._semester = semester
        self._year = year
        self._courses = []

    def __str__(self):
        return (f"Enrollment : {self.student} ภาคเรียน {self.semester}/{self.year} "
                f"({len(self._courses)} วิชา, {self.totalUnits()} หน่วยกิต)")

    @property
    def student(self):
        return self._student

    @student.setter
    def student(self, value):
        self._student = value

    @property
    def semester(self):
        return self._semester

    @semester.setter
    def semester(self, value):
        self._semester = value

    @property
    def year(self):
        return self._year

    @year.setter
    def year(self, value):
        self._year = value

    @property
    def courses(self):
        return list(self._courses)

    def addCourse(self, course):
        if course not in self._courses:
            self._courses.append(course)

    def removeCourse(self, course):
        if course in self._courses:
            self._courses.remove(course)

    def totalUnits(self):
        return sum(c.subject.subUnit for c in self._courses)

    def showEnrollment(self):
        s = self.student
        print("=" * 110)
        print(f"รหัสนักศึกษา : {s.sid}    ชื่อ-สกุล : {s.fullname}")
        if s.program is not None:
            print(f"หลักสูตร : {s.program.programName}", end="")
            if s.program.faculty is not None:
                print(f"    คณะ : {s.program.faculty.facultyName}", end="")
            print()
        print(f"ภาคเรียนที่ {self.semester} ปีการศึกษา {self.year}")
        print("-" * 110)
        print(f"{'No.':<4}{'รหัสวิชา':<13}{'ชื่อวิชา':<56}{'Sec':<5}{'หน่วยกิต':<10}{'ห้อง/อาคาร':<14}อาจารย์")
        print("-" * 110)
        for i, c in enumerate(self._courses, 1):
            room = c.room
            place = room.roomCode if room.building is None else f"{room.roomCode}/{room.building.buildingCode}"
            print(f"{i:<4}{c.subject.subCode:<13}{c.subject.subName:<56}{c.section:<5}"
                  f"{c.subject.subUnit:<10}{place:<14}{c.lecturer.fullname}")
        print("-" * 110)
        print(f"รวม {len(self._courses)} วิชา  {self.totalUnits()} หน่วยกิต")
        print("=" * 110)
