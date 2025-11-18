from datetime import datetime

def count_time_working_decorator(func):
    time_of_working_start = datetime.now()
    print(f'Время начала работы функции: ' + (str(time_of_working_start)))
    func()
    time_of_working_end = datetime.now()
    print(f'Время окончания работы функции: {0}' + (str(time_of_working_end)))
    print(f'Общее время работы функции: {0}' + (str(time_of_working_end - time_of_working_start)))

@count_time_working_decorator
def show_some_text():
    for i in range(10):
        print('00000000000000' + str(i))