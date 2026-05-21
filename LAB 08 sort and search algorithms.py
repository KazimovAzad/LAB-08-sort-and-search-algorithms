#1
##a = [int(x) for x in input().split()]
##x = int(input())
##s = 0
##for i in range(len(a)):
##    if a[i] == x:
##        print(f'a[{i}]={x}', sep = ',')
##    else:
##        s += 1
##if s == len(a):
##    print('tapilmadi')

#2
##def cem(a):
##    s = 0
##    while a > 0:
##        s += a % 10
##        a //= 10
##    return s
##a = [int(x) for x in input().split()]
##listt = []
##for i in range(len(a)):
##    listt += [cem(a[i])]
##for i in range(len(listt)):
##    minn = i
##    for j in range(i + 1, len(listt)):
##        if listt[j] > listt[minn]:
##            minn = j
##    listt[i], listt[minn] = list[minn], listt[i]
##    a[i], a[minn] = a[minn], a[i]
##print(a)

#3
##def bubble(a):
##    for i in range(len(a)):
##        for j in range(len(a) - 1 - i):
##            if a[j] > a[j + 1]:
##                a[j], a[j + 1] = a[j + 1], a[j]
##    return a
##a = [x for x in input().split()]
##for i in range(len(a)):
##    a[i] = a[i][2:]
##print(bubble(a))

#4
##def selection(a):
##    for i in range(len(a)):
##        minn = i
##        for j in range(i + 1, len(a)):
##            if a[j][4:] < a[minn][4:]:
##                minn = j
##        a[i], a[minn] = a[minn], a[i]
##    return a
##a = [x for x in input().split()]
##print(selection(a))

#5
##import random
##def bubble_azal(a):
##    n = 0
##    for i in a:
##        n += 1
##    for i in range(n - 1):
##        for j in range(n - i - 1):
##            if a[j] < a[j + 1]:
##                a[j], a[j + 1] = a[j + 1], a[j]
##    return a
##def bubble_art(a):
##    n = 0
##    for i in a:
##        n += 1
##    for i in range(n // 2 - 1):
##        for j in range(n // 2, n - i - 1):
##            if a[j] > a[j + 1]:
##                a[j], a[j + 1] = a[j + 1], a[j]
##    return a
##def bubble_art2(a):
##    n = 0
##    for i in a:
##        n += 1
##    for i in range(n // 2, n - 1):
##        for j in range(n // 2, n - i - 1):
##            if a[j] > a[j + 1]:
##                a[j], a[j + 1] = a[j + 1], a[j]
##    return a
##
##a = [random.randint(-100, 100) for x in range(10)]
##a = bubble_azal(a)
##print(a)
##a = bubble_art(a)
##a = bubble_art2(a)
##print(a)

#6
##import random
##def quicks_art(a):
##    if len(a) <= 1:
##        return a
##    p = a[len(a) // 2]
##    l = [x for x in a if x < p]
##    m = [x for x in a if x == p]
##    r = [x for x in a if x > p]
##    return quicks_art(l) + m + quicks_art(r)
##def quicks_azal(a):
##    if len(a) <= 1:
##        return a
##    p = a[len(a) // 2]
##    l = [x for x in a if x > p]
##    m = [x for x in a if x == p]
##    r = [x for x in a if x < p]
##    return quicks_azal(l) + m + quicks_azal(r)
##
##a = [random.randint(-100, 100) for x in range(10)]
##listt = []
##t = 0
##for i in range(len(a)):
##    if a[i] >= 1:
##        listt = [a[i]] + listt
##        t += 1
##    else:
##        listt = listt + [a[i]]
##son = quicks_art(listt[:t]) + quicks_art(listt[t:10])
##print(son)

#7
##import random
##def bubble_sort(a):
##    s = 0
##    n = 0
##    for i in a:
##        n += 1
##    for i in range(n - 1):
##        for j in range(n - i - 1):
##            if a[j] > a[j + 1]:
##                a[j], a[j + 1] = a[j + 1], a[j]
##                s += 1
##    return s
##def selection(a):
##    s = 0
##    n = 0
##    for i in a:
##        n += 1
##    for i in range(n):
##        minn = i
##        for j in range(i + 1, n):
##            if a[j] < a[minn]:
##                minn = j
##        a[i], a[minn] = a[minn], a[i]
##        s += 1
##    return s
##a = [random.randint(1,1000) for x in range(1000)]
##print('bubble say:', bubble_sort(a))
##print('selection say:', selection(a))

#8
##def selection(a):
##    n = 0
##    for i in a:
##        n += 1
##    for i in range(n):
##        minn = i
##        for j in range(i + 1, n):
##            if a[minn] > a[j]:
##                minn = j
##        a[minn], a[i] = a[i], a[minn]
##    return a
##def binary(a,x):
##    l = 0
##    r = len(a) - 1
##    while l <= r:
##        m = (l + r) // 2
##        if x > a[m]:
##            l = m + 1
##        elif x < a[m]:
##            r = m - 1
##        else:
##            return 'var'
##    return 'yoxdu'
##a = [int(x) for x in input().split()]
##a = selection(a)
##x = int(input())
##s = 0
##for i in a:
##    if i == x:
##        s += 1
##print('cesidlemeden sonra:', a)
##print( 'x ededi', s ,'dene', binary(a,x))

#9(8 ile eyni)

#10
##import random
##def quicks(a):
##    if len(a) <= 1:
##        return a
##    p = a[len(a) // 2]
##    l = [x for x in a if x < p]
##    m = [x for x in a if x == p]
##    r = [x for x in a if x > p]
##    return quicks(l) + m + quicks(r)
##def binary(a, x):
##    l = 0
##    r = len(a) - 1
##    while l <= r:
##        m = (l + r) // 2
##        if x < a[m]:
##            r = m - 1
##        elif x > a[m]:
##            l = m + 1
##        else:
##            return 'tapildi'
##    if a[m] - x <= x - a[m - 2]:
##        print('tapilmadi')
##        return a[m]
##    else:
##        print('tapilmadi')
##        if m == 0:
##            return a[m]
##        elif m == 1:
##            return a[m - 1]
##        else:
##            a[m - 2]
##a = [random.randint(10,100) for x in range(10)]
##a = quicks(a)
##print(a)
##x = int(input())
##print(binary(a,x))
    
#11
##def selection(a, b):
##    n = 0
##    for i in a:
##        n += 1
##    for i in range(n):
##        minn = i
##        for j in range(i + 1, n):
##            if a[j] > a[minn]:
##                minn = j
##        a[i], a[minn] = a[minn], a[i]
##        b[i], b[minn] = b[minn], b[i]
##    return b
##def selection_az(a, b):
##    n = 0
##    for i in a:
##        n += 1
##    for i in range(n):
##        minn = i
##        for j in range(i + 1, n):
##            if a[j] < a[minn]:
##                minn = j
##        a[i], a[minn] = a[minn], a[i]
##        b[i], b[minn] = b[minn], b[i]
##    return b
##a = [int(x) for x in input().split()]
##list1 =[]
##list2 = []
##for i in range(len(a) // 2):
##    s = 0
##    while i > 0:
##        if i % 2 == 0:
##            s += 1
##        i //= 10
##    list1 += [s]
##for i in range(len(a) // 2, len(a)):
##    k = 0
##    while i > 0:
##        if i % 2 != 0:
##            k += 1
##        i //= 10
##    list2 += [k]
##a = selection(list1,a)
##a = selection_az(list2,a)
##print(a)

#12
##import random
##def summ(a):
##    s = 0
##    while a > 0:
##        s += a % 10
##        a //= 10
##    return s
##def countt(a):
##    s = 0
##    while a > 0:
##        k = a % 10
##        if k != 0:
##            s += 1
##        a //= 10
##    return s
##def selection(a):
##    n = len(a)
##    m = n // 2
##    for i in range(m):
##        minn = i
##        for j in range(i + 1, m):
##            if countt(a[j]) < countt(a[minn]):
##                minn = j
##        a[i], a[minn] = a[minn], a[i]
##    for i in range(m, n):
##        maxx = i
##        for j in range(i + 1, n):
##            if summ(a[j]) > summ(a[maxx]):
##                maxx = j
##        a[i], a[maxx] = a[maxx], a[i]
##    return a
##n = int(input())
##a = [random.randint(1, n) for i in range(10)]
##print(a)
##print(selection(a))





























