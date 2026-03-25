# 1. Create a decorator that logsfunction input and output


def logger(func):
    def wrapper(*args):
        print("Input:", args)
        result = func(*args)
        print("Output:", result)
        return result
    return wrapper


@logger
def add(a, b):
    return a + b


add(2, 3)

print()
# 2. Create a generator that yields numbers divisible by 2 up to N


def even_numbers(n):
    for i in range(n + 1):
        if i % 2 == 0:
            yield i


for number in even_numbers(10):
    print(number)

print()
# 3. Use map() to converta list of strings to upperscase

words = ["hello", "world", "python"]

upper_words = list(map(str.upper, words))
print(upper_words)
