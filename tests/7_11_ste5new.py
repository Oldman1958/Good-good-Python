""" 
Подвиг 3.
На вход программы подается строка, которую необходимо прочитать. 
Затем, используя функцию map(), 
заменить в этой строке символы латинского алфавита 'b', 'i', 't', 'B', 'I', 'T' на символ '#', 
а остальные символы оставить неизменными. Вывести на экран преобразованную строку.

Например, для входной строки:

"Python is the best language!"
                  
должен формироваться следующий вывод на экран:

Py#hon #s #he #es# language!
"""


def transform_string(s: str) -> str:
    target = set('bitBIT')

    def replace_char(ch: str) -> str:
        return '#' if ch in target else ch

    return ''.join(map(replace_char, s))


# Чтение строки и вывод результата
input_str = input()
print(transform_string(input_str))
