#  محمدمهیار سلطانی || برنامه سازی پیشرفته تایم 13:15 


# چاپ ساده در پایتون - اولین برنامه Hello World
print("Hello, World!")



# نمونه اجرای مستقیم در محیط مفسر پایتون
print("Hello, World!")
Hello, World!



# استفاده از تورفتگی برای تعریف بلوک‌های کد
if 5 > 2:
    print("Five is greater than two!")



# مثال از خطای تورفتگی (IndentationError)
if 5 > 2:
print("Five is greater than two!")



# تعریف متغیرها در پایتون
x = 5
y = "Hello, World!"



# نمونه‌ای از کامنت در پایتون
# This is a comment.
print("Hello, World!")



# قرار دادن کامنت در انتهای خط
print("Hello, World!")  # This is a comment



# استفاده از چند خط کامنت
# This is a comment
# written in
# more than just one line
print("Hello, World!")



# استفاده از رشته چندخطی به عنوان کامنت
"""
This is a comment
written in
more than just one line
"""
print("Hello, World!")



# تعریف و چاپ متغیرها
x = 5
y = "John"
print(x)
print(y)



# تغییر نوع متغیرها در حین اجرا
x = 4      # x از نوع int است
x = "Sally"  # حالا x از نوع str است
print(x)



# ریخته‌گری (Casting) برای تعیین نوع متغیر
x = str(3)   # '3'
y = int(3)   # 3
z = float(3) # 3.0

print(x)
print(y)
print(z)



# بررسی نوع داده با تابع type()
x = 5
y = "John"
print(type(x))
print(type(y))



# رشته با نقل قول تکی یا دوتایی
x = "John"
x = 'John'



# حساسیت پایتون به حروف کوچک و بزرگ در نام متغیرها
a = 4
A = "Sally"  # A متغیر متفاوتی از a است
print(a)
print(A)



# نام‌گذاری قانونی و غیرقانونی متغیرها
myvar = "John"
my_var = "John"
_my_var = "John"
myVar = "John"
MYVAR = "John"
myvar2 = "John"

# نام‌های غیرقانونی
# 2myvar = "John"
# my-var = "John"
# my var = "John"



# شیوه‌های مختلف نام‌گذاری چندکلمه‌ای
myVariableName = "John"   # Camel Case
MyVariableName = "John"   # Pascal Case
my_variable_name = "John" # Snake Case



# انتساب چند مقدار به چند متغیر در یک خط
x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)



# انتساب یک مقدار به چند متغیر
x = y = z = "Orange"
print(x)
print(y)
print(z)



# باز کردن (unpacking) مقادیر یک مجموعه
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z)



# چاپ چند متغیر با استفاده از print
x = "Python"
y = "is"
z = "awesome"
print(x, y, z)



# ترکیب رشته‌ها با عملگر +
x = "Python "
y = "is "
z = "awesome"
print(x + y + z)



# جمع عددی با عملگر +
x = 5
y = 10
print(x + y)



# خطای ترکیب عدد و رشته
x = 5
y = "John"
# print(x + y)  # TypeError



# ترکیب عدد و رشته با استفاده از کاما در print
x = 5
y = "John"
print(x, y)



# متغیر سراسری و استفاده در تابع
x = "awesome"

def myfunc():
    print("Python is " + x)

myfunc()



# متغیر محلی با همان نام متغیر سراسری
x = "awesome"

def myfunc():
    x = "fantastic"
    print("Python is " + x)

myfunc()
print("Python is " + x)



# تغییر مقدار متغیر سراسری با استفاده از global
x = "awesome"

def myfunc():
    global x
    x = "fantastic"

myfunc()
print("Python is " + x)


#   بررسی نوع داده‌ی یک متغیر
x = 5
print(type(x))  # نوع داده متغیر x را چاپ می‌کند (int)



#   تعیین نوع داده‌های مختلف در پایتون
x = "Hello World"
print(x)
print(type(x))  # رشته (str)

x = 20
print(x)
print(type(x))  # عدد صحیح (int)

x = ["apple", "banana", "cherry"]
print(x)
print(type(x))  # لیست (list)

x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))  # مجموعه غیرقابل‌تغییر (frozenset)



#   ایجاد انواع داده با استفاده از سازنده‌ها (Constructors)
x = str("Hello World")
print(x)
print(type(x))  # رشته (string)

x = int(20)
print(x)
print(type(x))  # عدد صحیح (int)

x = list(("apple", "banana", "cherry"))
print(x)
print(type(x))  # لیست (list)

x = bool(5)
print(x)
print(type(x))  # مقدار بولی (True)



#   انواع داده عددی در پایتون
x = 1      # int
y = 2.8    # float
z = 1j     # complex

print(type(x))
print(type(y))
print(type(z))



#   تبدیل نوع داده‌ها (Casting)
x = float(1)
y = int(2.8)
z = complex(1)

print(x)  # 1.0
print(y)  # 2
print(z)  # (1+0j)

print(type(x))
print(type(y))
print(type(z))



#   انواع روش نوشتن رشته در پایتون
print("Hello")
print('Hello')
print("It's alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')



#   رشته چندخطی (Multiline String)
a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt."""
print(a)



#   رشته‌ها به عنوان آرایه از کاراکترها
a = "Hello, World!"
print(a[1])  # چاپ دومین کاراکتر ('e')



#   پیمایش در رشته و اندازه‌گیری طول آن
for x in "banana":
    print(x)

a = "Hello, World!"
print(len(a))  # طول رشته را چاپ می‌کند

txt = "The best things in life are free!"
print("free" in txt)  # بررسی وجود زیررشته



#   برش رشته (Slicing)
b = "Hello, World!"
print(b[2:5])     # llo
print(b[:5])      # Hello
print(b[2:])      # llo, World!
print(b[-5:-2])   # orl



#   متدهای تغییر رشته
a = " Hello, World! "
print(a.upper())          # تبدیل به حروف بزرگ
print(a.lower())          # تبدیل به حروف کوچک
print(a.strip())          # حذف فاصله‌های ابتدا و انتها
print(a.replace("H", "J"))# جایگزینی کاراکتر
print(a.split(","))       # جدا کردن رشته با کاما



#   الحاق رشته‌ها (String Concatenation)
a = "Hello"
b = "World"
c = a + " " + b
print(c)  # Hello World



#   قالب‌بندی رشته با f-string
age = 36
txt = f"My name is John, I am {age}"
print(txt)

price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)



#   کاراکترهای فرار (Escape Characters)
txt = 'It\'s alright.'
print(txt)

txt = "This will insert one \\ (backslash)."
print(txt)

txt = "Hello\nWorld!"
print(txt)  # سطر جدید

txt = "Hello\tWorld!"
print(txt)  # فاصله تب



#   مقادیر بولی (Boolean Values)
print(10 > 9)
print(10 == 9)
print(10 < 9)

a = 200
b = 33
if b > a:
    print("b is greater than a")
else:
    print("b is not greater than a")

x = 200
print(isinstance(x, int))  # بررسی نوع داده



#   عملگرهای ریاضی در پایتون
x = 5
y = 3
print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x // y)  # تقسیم صحیح
print(x ** y)  # توان



#   عملگرهای مقایسه‌ای
x = 5
y = 3
print(x == y)
print(x != y)
print(x >= y)



#   عملگرهای منطقی
x = 5
print(x > 3 and x < 10)
print(x > 3 or x < 4)
print(not(x > 3 and x < 10))



#   عملگرهای هویت (Identity Operators)
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z)      # True چون به یک مکان اشاره دارد
print(x is y)      # False چون دو شیء مجزا هستند
print(x == y)      # True چون محتوا یکی است



#   عملگرهای عضویت (Membership Operators)
x = ["apple", "banana"]
print("banana" in x)
print("pineapple" not in x)



#   عملگرهای بیتی (Bitwise Operators)
print(6 & 3)  # AND بیتی (نتیجه 2)
print(6 | 3)  # OR بیتی  (نتیجه 7)