class user:
    count= 0
    def __init__(self,login,name,password,grade):
        self.name = name
        self.login = login
        self.password = password
        self.grade = grade
        user.count += 1
    def show_info(self):
        print(f"Имя: {self.name} Логин: {self.login}")
    
class superuser(user):
    count = 0
    def __init__(self,login,name,password,grade):
        self.name = name
        self.login = login
        self.password = password
        self.grade = grade
    def show_info(self):
        print(f"Имя: {self.name} Логин: {self.login}")
        superuser.count += 1
user1=user(
    name = "Nate Higgerson",
    login ="Hate_N",
    password= "59020",
    grade= 2)
user2=user(
    name="Nikita piskov",
    login="Nikpis",
    password="12345",
    grade= 3)
user3=user(
    name="Glorpon kim",
    login="Glorpk",
    password="56785",
    grade=4)
user4=superuser(
    name="Clownpierce",
    login="admin",
    password="adminthebest",
    grade=10)
user1.show_info()
user4.show_info()
users = user.count
admins = superuser.count
print(f'Всего обычных пользователей: {users}')
print(f'Всего супер-пользователей: {admins}')
print(user1.grade < user2.grade)
print(user4.grade > user3.grade)
print(user1.grade == user3.grade)
user3.name = 'Ringo Star'
user1.password = 'Pa$$w0rd'
print(user3.name)
print('*' * len(user2.password))
print(user2.login)
try:
    print(user1.level)
except AttributeError:
    print("Невозможно изменить логин")
try:
    print(user1.level)
except AttributeError:
    print("Неизвестное свойство level")
try:
    print(user4.level)
except AttributeError:
    print("Неизвестное свойство level")