''' use seen = {} and .get():

Count the letters in "banana". Your table should come out as {'b': 1, 'a': 3, 'n': 2}.
Using that table, print only the letters that appear once. The answer should be b.'''
n=input()
seen={}
for i in n:
    seen[i]=seen.get(i,0)+1
for i,v in seen.items():
    if v==1:
        print(i)