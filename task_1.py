class Mentor:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, first_name, last_name):
        super().__init__(first_name, last_name)
        self.grades = {}

    def get_average_grade(self):
        total = 0
        count = 0
        for grades in self.grades.values():
            total += sum(grades)
            count += len(grades)
        return total / count if count > 0 else 0

    def __str__(self):
        return f'Имя: {self.first_name}\nФамилия: {self.last_name}\nСредняя оценка за лекции: {self.get_average_grade():.1f}'
        def __lt__(self, other):
            if not isinstance(other, Lecturer):
                print('Это не лектор!')
                return
        return self.get_average_grade() < other.get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            print('Это не лектор!')
            return
        return self.get_average_grade() == other.get_average_grade()
    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            print('Это не лектор!')
            return
        return self.get_average_grade() > other.get_average_grade()

class Reviewer(Mentor):
    def __init__(self, first_name, last_name):
        super().__init__(first_name, last_name)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f'Имя: {self.first_name}\nФамилия: {self.last_name}'

class Student:
    def __init__(self, first_name, last_name, gender):
        self.first_name = first_name
        self.last_name = last_name
        self.gender = gender
        self.courses_in_progress = []
        self.finished_courses = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course].append(grade)
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def get_average_grade(self):
        total = 0
        count = 0
        for grades in self.grades.values():
            total += sum(grades)
            count += len(grades)
        return total / count if count > 0 else 0

    def __str__(self):
        return (f'Имя: {self.first_name}\n'
                f'Фамилия: {self.last_name}\n'
                f'Средняя оценка за домашние задания: {self.get_average_grade():.1f}\n'
                f'Курсы в процессе изучения: {", ".join(self.courses_in_progress)}\n'
                f'Завершенные курсы: {", ".join(self.finished_courses)}')
    def __lt__(self, other):
        if not isinstance(other, Student):
            print('Это не студент!')
            return
        return self.get_average_grade() < other.get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            print('Это не студент!')
            return
        return self.get_average_grade() == other.get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            print('Это не студент!')
            return
        return self.get_average_grade() == other.get_average_grade()
    def __gt__(self, other):
        if not isinstance(other, Student):
            print('Это не студент!')
            return
        return self.get_average_grade() > other.get_average_grade()

# Проверка

# Создаем объекты
lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Сергей', 'Сергеев')
reviewer = Reviewer('Пётр', 'Петров')
student1 = Student('Алёхина', 'Ольга', 'Ж')
student2 = Student('Иван', 'Петров', 'М')

# Привязываем курсы
student1.courses_in_progress += ['Python', 'Git']
student1.finished_courses += ['Введение в программирование']
student2.courses_in_progress += ['Python']

lecturer1.courses_attached += ['Python', 'Git']
lecturer2.courses_attached += ['Python']

reviewer.courses_attached += ['Python', 'Git']

# Выставляем оценки лекторам
student1.rate_lecture(lecturer1, 'Python', 9)
student1.rate_lecture(lecturer1, 'Git', 10)
student1.rate_lecture(lecturer2, 'Python', 8)

# Выставляем оценки студентам
reviewer.rate_hw(student1, 'Python', 8)
reviewer.rate_hw(student1, 'Git', 10)
reviewer.rate_hw(student2, 'Python', 7)

# Печатаем всех
print(reviewer)
print()
print(lecturer1)
print()
print(student1)
print()

# Сравниваем
print(lecturer1 > lecturer2)   # True  (9.5 против 8.0)
print(lecturer1 == lecturer2)  # False
print(student1 < student2)     # False (9.0 против 7.0)

# lecturer = Lecturer('Иван', 'Иванов')
# reviewer = Reviewer('Пётр', 'Петров')
# student = Student('Алёхина', 'Ольга', 'Ж')

# student.courses_in_progress += ['Python', 'Java']
# lecturer.courses_attached += ['Python', 'C++']
# reviewer.courses_attached += ['Python', 'C++']
# reviewer = Reviewer('Пётр', 'Петров')

# Создаем еще одного лектора и студента для сравнения
# lecturer2 = Lecturer('Сергей', 'Сергеев')
# student2 = Student('Иван', 'Иванов', 'М')

# Выставляем им оценки, чтобы было что сравнивать
# student.rate_lecture(lecturer, 'Python', 10)
# student.rate_lecture(lecturer2, 'Python', 8)

# reviewer.rate_hw(student, 'Python', 10)
# reviewer.rate_hw(student2, 'Python', 7)

# Сравниваем
# print(lecturer > lecturer2)  # True (у Иванова 10, у Сергеева 8)
# print(student < student2)    # False (у Алёхиной 10, у Иванова 7)
# print(lecturer == lecturer2) # False

# print(lecturer)
# print(reviewer)

# print(lecturer.grades)
# print(student.grades)

# print(isinstance(lecturer, Mentor))  # True
# print(isinstance(reviewer, Mentor))  # True
# print(lecturer.courses_attached)     # []
# print(reviewer.courses_attached)     # []

# print(student.rate_lecture(lecturer, 'Python', 7))   # None
# print(student.rate_lecture(lecturer, 'Java', 8))     # Ошибка
# print(student.rate_lecture(lecturer, 'С++', 8))      # Ошибка
# print(student.rate_lecture(reviewer, 'Python', 6))   # Ошибка

# print(lecturer.grades)  # {'Python': [7]}
