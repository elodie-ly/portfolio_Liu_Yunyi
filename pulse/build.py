"""Python 3, standard library only. Run in this directory."""
import sqlite3,random,csv,json,pathlib
rng=random.Random(27)
rows=[]
for i,c in enumerate('长沙 株洲 湘潭 衡阳 邵阳 岳阳 常德 张家界 益阳 郴州 永州 怀化 娄底 湘西'.split()):
    start=[462000,150000,93000,215000,133000,201000,182000,57000,109000,155000,137000,99000,94000,68000][i]
    for m in range(1,25):
        lost=round(start*(rng.uniform(.009,.016)+(.019 if i==5 and m==24 else .012 if i==3 and m==21 else 0)))
        adds=round(start*rng.uniform(.016,.026))
        arpu=(56-i*.69+m*.21+rng.uniform(-.65,.65))*(.89 if i==5 and m==24 else .94 if i==2 and m==22 else 1)
        rows.append([f'{2024+(m-1)//12}-{(m-1)%12+1:02}',c,start,adds,lost,round(arpu*(start+(adds-lost)/2))])
        start+=adds-lost
raw=rows+[rows[0],rows[1],['2025-12',' ',0,0,0,None]]
db=sqlite3.connect(':memory:')
db.execute('create table raw(month,city,opening,adds,lost,revenue)')
db.executemany('insert into raw values(?,?,?,?,?,?)',raw)
db.execute('''create table clean as select distinct month,trim(city) city,opening,adds,lost,revenue
 from raw where trim(city)<>'' and opening>0 and adds>=0 and lost between 0 and opening and revenue>=0''')
db.execute('create unique index key1 on clean(month,city)')
data=db.execute('select * from clean order by month,city').fetchall()
assert len(data)==336
for name,records in [('raw',raw),('clean',data)]:
    with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
        csv.writer(f).writerows([['month','city','opening','adds','lost','revenue'],*records])
print(db.execute("""select month,sum(revenue),sum(opening+adds-lost),round(100.0*sum(lost)/sum(opening),3) from clean group by month order by month desc limit 2""").fetchall())
page=pathlib.Path('index.html')
before,rest=page.read_text(encoding='utf8').split('const data=',1)
after=rest.split(', cities=',1)[1]
page.write_text(before+'const data='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+', cities='+after,encoding='utf8')
