# Python 异常处理

# try-except
try:
    result = 10 / 0
except ZeroDivisionError:
    print("不能除以零!")

# 多个异常
try:
    value = int("abc")
except ValueError:
    print("值错误!")
except TypeError:
    print("类型错误!")

# 捕获所有异常
try:
    risky()
except Exception as e:
    print(f"错误: {e}")

# finally
try:
    file = open("test.txt", "r")
    content = file.read()
finally:
    file.close()

# raise
def divide(a, b):
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b

# 自定义异常
class MyError(Exception):
    def __init__(self, message):
        self.message = message

raise MyError("自定义错误")
