h=int(input())
m=int(input())
s=int(input())
c=input().strip().lower()
if h >= 1 and c=='pm' and h <= 11:
    print(f"{h+12:02d}:{m:02d}:{s:02d}")
elif h==12 and c=='pm':
    print(f"{h:02d}:{m:02d}:{s:02d}")
else:
    if h <= 11 and c=='am':
        print(f"{h:02d}:{m:02d}:{s:02d}")
    elif h-12 and c=='am':
        print(f"0:{m:02d}:{s:02d}")