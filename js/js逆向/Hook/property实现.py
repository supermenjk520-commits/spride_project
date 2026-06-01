class User:
    def __init__(self):
        self._age = '12'  # 使用下划线前缀表示这是一个私有属性

    @property
    def age(self):
        print("age被访问了...")
        return self._age

    @age.setter
    def age(self, value):
        print("age被设置了...")
        self._age = value


# 创建实例并测试
user = User()

# 测试getter
print(user.age)

# 测试setter
user.age = 18
print(user.age)