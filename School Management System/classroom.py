class ClassRoom:
    def __init__(self, name):
        self.name = name
        self.students = [] #list of student object
        self.subject = [] #list of subject object

    def add_students(self, student): #rahim, eight e vorti hobe
        roll_no = f"{self.name} - {len(self.students) + 1}" #eight - 2

        student.id = roll_no
        self.students.append(student)

    def add_subject(self, subject) :
        self.subject.append(subject)
    
    def take_semester_final_exam(self) :
        for subject in self.subject:
            subject.exam(self.students)
        for student in self.students:
            student.calculate_final_grade()