Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a="codegnan"
len(a)
8
b='python course'
len(b)
13
b=''
len(b)
0
c=" "
len(c)
1
a="python"
a.upper()
'PYTHON'
a="CourSe"
a.lower()
'course'
a='twinkle twinkle little star'
a.count('star')
1
a.count('twinkle')
2
a.count('t')
5
a.count(" ")
3
a.count('y')
0
a.count('k')
2
#find a str
a='course'
a[1]
'o'
a.find('c')
0
a.find('s')
4
b='codegnan'
a.find('n')
-1
b.find('n')
5
#escape sequences....2 types
#\n, \t
a='name\nmobile\tmail\ncity
SyntaxError: unterminated string literal (detected at line 1)
a='name\nmobile\tmail\ncity'
print(a)
name
mobile	mail
city
a='name: tejaswi\nmobile: 1234567890\tmail: teja@123\ncity: mangalagiri'
print(a)
name: tejaswi
mobile: 1234567890	mail: teja@123
city: mangalagiri
a='course'
a.replace(0, 'd')
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    a.replace(0, 'd')
TypeError: replace() argument 1 must be str, not int
a='wait until you succeed'
a.replace('wait', 'work')
'work until you succeed'
a='wait wait until you succeed'
a.replace('wait', 'work')
'work work until you succeed'
a.replace('wait', 'work', 1)
'work wait until you succeed'
a='hello'
a.upper()
'HELLO'
a.lower()
'hello'
a.capitalize()
'Hello'
a="i am in class"
a.title()
'I Am In Class'
a.capitalize()
'I am in class'
a='course'
a.isupper()
False
a.islower()
True
a.startswith('c')
True
a.endswith('e')
True
a.isalpha()
True
a.isdigit()
False
c=4567
c.isdigit()
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    c.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
c='7654'
c.isdigit()
True
c.isalnum()
True
c='teja@'
c.isalnum()
False
#strip
a="     tejaswi     "
a.strip()
'tejaswi'
a.lstrip()
'tejaswi     '
a.rstrip()
'     tejaswi'
a='python java c c++'
a.split()
['python', 'java', 'c', 'c++']
a='i am learning python'
a.split()
['i', 'am', 'learning', 'python']
a='hello'
a.split()
['hello']
a='python', 'java', 'c', 'c++'
"".join(a)
'pythonjavacc++'
" ".join(a)
'python java c c++'
"k".join(a)
'pythonkjavakckc++'
"is ".join(a)
'pythonis javais cis c++'
a='python'
b='course'
print(a+b)
pythoncourse
print(a+" "+b)
python course
c=a+b
c.title()
'Pythoncourse'
print(a+" "+b).title()
python course
Traceback (most recent call last):
  File "<pyshell#84>", line 1, in <module>
    print(a+" "+b).title()
AttributeError: 'NoneType' object has no attribute 'title'
fname='tejaswi'
lname='sangapu'
print(fname+" "+lname)
tejaswi sangapu
print((fname+" "+lname).title())
Tejaswi Sangapu
#formatting
a=3
b=4
print('The sum is: ', a+b)
The sum is:  7
name='Tejaswi'
print("My name is: ",name)
My name is:  Tejaswi
#format method
a='motu'
b='patlu'
print("hello {}{}".format(a,b))
hello motupatlu
print("hello {} {}".format(a,b))
hello motu patlu
print("hello {} hello {}".format(a,b))
hello motu hello patlu
#fstring
a='sita'
b='ram'
print(f"hello {a}{b}")
hello sitaram
print(f"hello {a} {b}")
hello sita ram
print(f"hello {a}hello {b}")
hello sitahello ram
print(f"hello {a} hello {b}")
hello sita hello ram
#list[]
a=[3, 5.6, 'python', 3+4j, True]
a
[3, 5.6, 'python', (3+4j), True]
type(a)
<class 'list'>
c=[9]
type(c)
<class 'list'>
a.append(8)
a
[3, 5.6, 'python', (3+4j), True, 8]
a.append([2, "Tejj"])
a
[3, 5.6, 'python', (3+4j), True, 8, [2, 'Tejj']]
a.insert(0, 4)
a
[4, 3, 5.6, 'python', (3+4j), True, 8, [2, 'Tejj']]
a.insert(3, 'java'))
SyntaxError: unmatched ')'
a
[4, 3, 5.6, 'python', (3+4j), True, 8, [2, 'Tejj']]
a.insert(3, 'java')
a
[4, 3, 5.6, 'java', 'python', (3+4j), True, 8, [2, 'Tejj']]
a.extend([10, 4.6])
a
[4, 3, 5.6, 'java', 'python', (3+4j), True, 8, [2, 'Tejj'], 10, 4.6]
a=['apple', 'mango', 'banana']
a.index('mango')
1
a.copy()
['apple', 'mango', 'banana']
b=a.copy()
b
['apple', 'mango', 'banana']
a.clear()
a
[]
>>> b=[]
>>> b.append("c")
>>> b
['c']
>>> b.extend(['hi', 'hello'])
>>> b
['c', 'hi', 'hello']
>>> #pop
>>> a=['hi', 'hlo', 'how', 'are', 'you']
>>> a.pop()
'you'
>>> a
['hi', 'hlo', 'how', 'are']
>>> a.pop(2)
'how'
>>> a
['hi', 'hlo', 'are']
>>> a=['java', 'c', 'ml', 'ai', 'ds']
>>> a.sort()
>>> a
['ai', 'c', 'ds', 'java', 'ml']
>>> b=[2, 10, 7, 1]
>>> b.sort()
>>> b
[1, 2, 7, 10]
>>> a=['white', 'black', 'red']
>>> a.reverse()
>>> a
['red', 'black', 'white']
>>> a=[1, 2, 3, 4]
>>> a.reverse()
a
>>> 
>>> a
[4, 3, 2, 1]
>>> a=['red', 'html', 'css']
>>> a.remove('red')
>>> a
['html', 'css']
>>> a=['mango', 'apple', 'kiwi']
>>> len(a)
3
>>> b='mango'
>>> len(b)
5
>>> a.count('mango')
1
