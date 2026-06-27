Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #indexing
>>> a="vijayawada"
>>> a[2]
'j'
>>> a[1]+a[2]+a[3]+a[4]+a[5]
'ijaya'
>>> a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'vijaya'
>>> a="i am in class"
>>> a[8]+a[9]+a[10]+a[11]+a[12]
'class'
>>> a[5]+a[6]
'in'
>>> a[1]
' '
>>> a="I am learning python course"
>>> a[5]+a[6]+a[7]+a[8]+a[9]
'learn'
>>> a[14]+a[15]+a[16]+a[17]+a[18]+a[19]
'python'
>>> a[21]+a[22]+a[23]+a[24]+a[25]+a[26]+a[27]
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    a[21]+a[22]+a[23]+a[24]+a[25]+a[26]+a[27]
IndexError: string index out of range
>>> a[21]+a[22]+a[23]+a[24]+a[25]+a[26]
'course'
>>> a='Time is Very precious'
>>> a[0]+a[1]+a[2]+a[3]
'Time'
>>> a[8]+a[9]+a[10]+a[11]
'Very'
>>> a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]
'recious'
>>> a[13]+a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]
'precious'
>>> 
>>> a='Simple is better than complex
SyntaxError: unterminated string literal (detected at line 1)
>>> 
... a='Simple is better than complex'
>>> a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'complex'
>>> a[-12]+a[-11]+a[-10]+a[-9]
'than'
a[-19]+a[-18]+a[-17]+a[-16]+a[-15]+a[-14]
'better'
b='I love Python'
b[-11]+b[-10]+b[-9]+b[-8]
'love'
b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'Python'
