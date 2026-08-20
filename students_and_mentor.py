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
            and 1 <= grade <= 10
        ):
            if course in lecturer.grades:
                lecturer.grades[course].append(grade)
            else:
                lecturer.grades[course] = [grade]
        else:
            return "Ошибка"

    def average_grade(self):
        all_grades = [
            grade
            for grades in self.grades.values()
            for grade in grades
        ]
        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за домашние задания: "
            f"{self.average_grade():.1f}\n"
            f"Курсы в процессе изучения: "
            f"{', '.join(self.courses_in_progress)}\n"
            f"Завершенные курсы: "
            f"{', '.join(self.finished_courses)}"
        )

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() == other.average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        all_grades = [
            grade
            for grades in self.grades.values()
            for grade in grades
        ]
        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за лекции: "
            f"{self.average_grade():.1f}"
        )

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() == other.average_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (
            isinstance(student, Student)
            and course in self.courses_attached
            and course in student.courses_in_progress
            and 1 <= grade <= 10
        ):
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            return "Ошибка"

    def __str__(self):
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}"
        )


def average_student_grade(students, course):
    grades = []

    for student in students:
        if course in student.grades:
            grades.extend(student.grades[course])

    if not grades:
        return 0

    return sum(grades) / len(grades)


def average_lecturer_grade(lecturers, course):
    grades = []

    for lecturer in lecturers:
        if course in lecturer.grades:
            grades.extend(lecturer.grades[course])

    if not grades:
        return 0

    return sum(grades) / len(grades)


# ------------------------------------------------------------
# Задание № 4. Полевые испытания
# Создаём по два экземпляра каждого класса.
# ------------------------------------------------------------

student_1 = Student("Ольга", "Алёхина", "Ж")
student_2 = Student("Иван", "Иванов", "М")

student_1.courses_in_progress += ["Python", "Git"]
student_2.courses_in_progress += ["Python", "Git"]

student_1.finished_courses += ["Введение в программирование"]
student_2.finished_courses += ["Основы программирования"]


lecturer_1 = Lecturer("Пётр", "Петров")
lecturer_2 = Lecturer("Анна", "Смирнова")

lecturer_1.courses_attached += ["Python"]
lecturer_2.courses_attached += ["Python"]


reviewer_1 = Reviewer("Сергей", "Сергеев")
reviewer_2 = Reviewer("Мария", "Соколова")

reviewer_1.courses_attached += ["Python", "Git"]
reviewer_2.courses_attached += ["Python", "Git"]


# ------------------------------------------------------------
# Проверяем успешное выставление оценок студентам.
# ------------------------------------------------------------

reviewer_1.rate_hw(student_1, "Python", 10)
reviewer_1.rate_hw(student_1, "Python", 9)
reviewer_2.rate_hw(student_1, "Python", 8)

reviewer_1.rate_hw(student_2, "Python", 7)
reviewer_2.rate_hw(student_2, "Python", 9)
reviewer_2.rate_hw(student_2, "Python", 10)


# ------------------------------------------------------------
# Проверяем успешное выставление оценок лекторам.
# ------------------------------------------------------------

student_1.rate_lecture(lecturer_1, "Python", 10)
student_2.rate_lecture(lecturer_1, "Python", 9)

student_1.rate_lecture(lecturer_2, "Python", 8)
student_2.rate_lecture(lecturer_2, "Python", 9)


# ------------------------------------------------------------
# Проверяем случаи, когда выставить оценку нельзя.
# ------------------------------------------------------------

print("Проверка отказов:")

# Отказ по роли.
# Reviewer не является Lecturer, поэтому студент
# не может поставить ему оценку за лекцию.
role_error = student_1.rate_lecture(
    reviewer_1,
    "Python",
    10
)
print("Отказ по роли:", role_error)

# Отказ по курсу.
# Студент изучает Git, но lecturer_1 закреплён
# только за курсом Python.
course_error = student_1.rate_lecture(
    lecturer_1,
    "Git",
    10
)
print("Отказ по курсу:", course_error)


# ------------------------------------------------------------
# Проверяем __str__.
# ------------------------------------------------------------

print("\nИнформация о студентах:")
print(student_1)
print()
print(student_2)

print("\nИнформация о лекторах:")
print(lecturer_1)
print()
print(lecturer_2)

print("\nИнформация о проверяющих:")
print(reviewer_1)
print()
print(reviewer_2)


# ------------------------------------------------------------
# Проверяем сравнение студентов.
# ------------------------------------------------------------

print("\nСравнение студентов:")
print("student_1 > student_2:", student_1 > student_2)
print("student_1 < student_2:", student_1 < student_2)
print("student_1 == student_2:", student_1 == student_2)


# ------------------------------------------------------------
# Проверяем сравнение лекторов.
# ------------------------------------------------------------

print("\nСравнение лекторов:")
print("lecturer_1 > lecturer_2:", lecturer_1 > lecturer_2)
print("lecturer_1 < lecturer_2:", lecturer_1 < lecturer_2)
print("lecturer_1 == lecturer_2:", lecturer_1 == lecturer_2)


# ------------------------------------------------------------
# Проверяем функции подсчёта средних оценок.
# ------------------------------------------------------------

students = [student_1, student_2]
lecturers = [lecturer_1, lecturer_2]

print(
    "\nСредняя оценка студентов по Python:",
    average_student_grade(students, "Python")
)

print(
    "Средняя оценка лекторов по Python:",
    average_lecturer_grade(lecturers, "Python")
)