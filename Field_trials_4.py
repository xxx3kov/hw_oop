class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if (
            isinstance(lecturer, Lecturer)
            and course in lecturer.courses_attached
            and course in self.courses_in_progress
        ):
            lecturer.grades.setdefault(course, []).append(grade)
        else:
            return "Ошибка"

    def average_grade(self):
        grades = [grade for course in self.grades.values() for grade in course]
        return sum(grades) / len(grades) if grades else 0

    def __str__(self):
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за домашенее задание: {self.average_grade():.2f}\n"
            f"Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n"
            f"Завершенные курсы: {', '.join(self.finished_courses)}"
        )

    def __lt__(self, other):  # для оператора <
        return self.average_grade() < other.average_grade()

    def __le__(self, other):  # для оператора <=
        return self.average_grade() <= other.average_grade()

    def __gt__(self, other):  # для оператора >
        return self.average_grade() > other.average_grade()

    def __ge__(self, other):  # для оператора >=
        return self.average_grade() >= other.average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}\n"

    def __lt__(self, other):  # для оператора <
        return self.average_grade() < other.average_grade()

    def __le__(self, other):  # для оператора <=
        return self.average_grade() <= other.average_grade()

    def __gt__(self, other):  # для оператора >
        return self.average_grade() > other.average_grade()

    def __ge__(self, other):  # для оператора >=
        return self.average_grade() >= other.average_grade()


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        grades = [grade for course in self.grades.values() for grade in course]
        return sum(grades) / len(grades) if grades else 0

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {self.average_grade():.2f}"


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (
            isinstance(student, Student)
            and course in self.courses_attached
            and course in student.courses_in_progress
        ):
            student.grades.setdefault(course, []).append(grade)
        else:
            return "Ошибка"

def average_grade_students(students, course):
        grades_course = []
        for student in students:
            if course in student.grades:
                for grade in student.grades[course]:
                    grades_course.append(grade)
        return sum(grades_course) / len(grades_course) if grades_course else 0
                
def average_grade_lectors(lectors, course):
        grades_course = []
        for lector in lectors:
            if course in lector.grades:
                for grade in lector.grades[course]:
                    grades_course.append(grade)
        return sum(grades_course) / len(grades_course) if grades_course else 0


student1 = Student("Алексей", "Кудрявцев", "м")
student1.courses_in_progress += ["Python"]
student1.finished_courses += ["Git"]

student2 = Student("Дарья", "Игнатьева", "ж")
student2.courses_in_progress += ["Python"]
student2.finished_courses += ["Git"]

lecturer1 = Lecturer("Ефим", "Растегаев")
lecturer1.courses_attached += ["Python"]

lecturer2 = Lecturer("Полина", "Поторочина")
lecturer2.courses_attached += ["Python"]

reviewer1 = Reviewer("Никита", "Фефилов")
reviewer1.courses_attached += ["Python"]

reviewer2 = Reviewer("Надежда", "Баженова")
reviewer2.courses_attached += ["Python"]

reviewer1.rate_hw(student1, "Python", 9)
reviewer1.rate_hw(student2, "Python", 6)
reviewer2.rate_hw(student1, "Python", 10)
reviewer2.rate_hw(student2, "Python", 7)
reviewer2.rate_hw(student2, "Python", 9)

student1.rate_lecture(lecturer1, "Python", 8)
student2.rate_lecture(lecturer1, "Python", 8)
student2.rate_lecture(lecturer2, "Python", 3)

print(student1)
print(student2)
print()
print(lecturer1)
print(lecturer2)
print()
print(reviewer1)
print()

print(f'Сравнение студентов: {student1 < student2}')
print(f'Сравнение студентов: {student1 <= student2}')
print(f'Сравнение студентов: {student1 > student2}')
print(f'Сравнение студентов: {student1 >= student2}')
print(f'Сравнение лекторов: {lecturer1 < lecturer2}')
print(f'Сравнение лекторов: {lecturer1 > lecturer2}')

print(f'Средняя оценка студентов по курсу Python: {average_grade_students([student1, student2], "Python"):.2f}')
print(f'Средняя оценка лекторов по курсу Python: {average_grade_lectors([lecturer1, lecturer2], "Python"):.2f}')
