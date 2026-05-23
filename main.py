class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        # Зберігаємо дані викладача
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects

        # Тут будуть предмети, які призначені викладачу
        self.assigned_subjects = set()


def create_schedule(subjects, teachers):
    # Копіюємо предмети, які ще потрібно покрити
    uncovered_subjects = set(subjects)

    # Список викладачів у готовому розкладі
    schedule = []

    # Копіюємо список доступних викладачів
    available_teachers = teachers.copy()

    while uncovered_subjects:
        best_teacher = None
        best_subjects = set()

        for teacher in available_teachers:
            # Знаходимо предмети, які цей викладач може покрити зараз
            subjects_to_cover = teacher.can_teach_subjects & uncovered_subjects

            if not subjects_to_cover:
                continue

            # Обираємо викладача з найбільшою кількістю предметів
            if best_teacher is None:
                best_teacher = teacher
                best_subjects = subjects_to_cover
            elif len(subjects_to_cover) > len(best_subjects):
                best_teacher = teacher
                best_subjects = subjects_to_cover
            elif len(subjects_to_cover) == len(best_subjects) and teacher.age < best_teacher.age:
                best_teacher = teacher
                best_subjects = subjects_to_cover

        # Якщо немає викладача для непокритих предметів
        if best_teacher is None:
            return None

        # Призначаємо предмети викладачу
        best_teacher.assigned_subjects = best_subjects

        # Додаємо викладача до розкладу
        schedule.append(best_teacher)

        # Видаляємо покриті предмети
        uncovered_subjects -= best_subjects

        # Викладача більше не розглядаємо
        available_teachers.remove(best_teacher)

    return schedule


if __name__ == '__main__':
    # Множина предметів
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}

    # Створення списку викладачів
    teachers = [
        Teacher(
            'Олександр',
            'Іваненко',
            45,
            'o.ivanenko@example.com',
            {'Математика', 'Фізика'}
        ),
        Teacher(
            'Марія',
            'Петренко',
            38,
            'm.petrenko@example.com',
            {'Хімія'}
        ),
        Teacher(
            'Сергій',
            'Коваленко',
            50,
            's.kovalenko@example.com',
            {'Інформатика', 'Математика'}
        ),
        Teacher(
            'Наталія',
            'Шевченко',
            29,
            'n.shevchenko@example.com',
            {'Біологія', 'Хімія'}
        ),
        Teacher(
            'Дмитро',
            'Бондаренко',
            35,
            'd.bondarenko@example.com',
            {'Фізика', 'Інформатика'}
        ),
        Teacher(
            'Олена',
            'Гриценко',
            42,
            'o.grytsenko@example.com',
            {'Біологія'}
        )
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")

        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")