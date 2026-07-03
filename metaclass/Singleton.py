class SingletonMeta(type):
    _instances = {}
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__( *args, **kwargs)
        return cls._instances[cls]

class DataBaseConnection(metaclass = SingletonMeta):
    def connect(self):
        print("Подключение к базе данных...")

obj1 = DataBaseConnection()
obj2 = DataBaseConnection()
print(obj1 is obj2)


str1 = int(input())
stol1 = int(input())
str2 = int(input())
stol2 = int(input())

if abs(str1 - str2)<=1 and abs(stol1-stol2)<=1:
    print("YES")
else:
    print("NO")
