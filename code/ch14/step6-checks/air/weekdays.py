import datetime
for d in ['1841-04-12','1841-11-25','1841-12-13']:
    print(d, datetime.date.fromisoformat(d).strftime('%A'))
print('PASS')
