#создадмим перечень учебных дисциплин пользователь должен ввести какоето количснвто учебных дисциплин далее по каждой дисциплине
# он должен иметь возможность соттвествно добавить
# тему занятия ну и сотвественно это все должно выводить в итоговыый файk


disciplines = []

def log_file(filename):
    def decorator(func):
        def wrapper(*args):
            res = func(*args)
            with open(filename, 'a', encoding='utf-8') as f:
                f.write(f"{args[0]} - {args[1]}\n")
            return res
        return wrapper
    return decorator

@log_file("disciplines.log")
def add_topic(subject, topic):
    subject[1].append(topic)

n = int(input("Сколько дисциплин хотите добавить? "))
for i in range(n):
    name = input(f"Дисциплина {i+1}: ")
    disciplines.append([name, []])

while True:
    print("\nдисциплины:")
    for i in range(len(disciplines)):
        print(f"  {i+1}. {disciplines[i][0]}")

    choice = input("выбери номер дисциплины (или 'выход'): ")
    if choice == "выход":
        break

    subject = disciplines[int(choice) - 1]
    print(f"\n{subject[0]}")
    while True:
        topic = input("тема или стоп: ")
        if topic == "стоп":
            break
        add_topic(subject, topic)

with open("result.txt", "w", encoding="utf-8") as f:
    for subject in disciplines:
        f.write(f"{subject[0]}:\n")
        for topic in subject[1]:
            f.write(f"  {topic}\n")





