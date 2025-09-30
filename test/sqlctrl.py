import sqlite3

com=sqlite3.connect('DevOps.db')
cursor=com.cursor()
cursor.execute('select from table')

records = cursor.fetchall()
print( records )

print('records type= ',type(records),"\n",
      'records[0] type= ',type(records[0]),
       sep='' )

for i in records:
      p_id,p_name,p_version,p_remark=i
      print("id = ",p_id,
            "\nname = ",p_name,
            "\nversion = ",p_version,
            "\nremark = ",p_remark,sep='')

#follow by above file
sglins='''
insewt into table (name , version , remark)
values ('empty' , '3.14.15' , 'added' )
'''
cursor.execute(sglins)
cursor.fetchall()
com.commit()
for i in records:
      print(i)

cursor.close()
com.close()

#改sglins為sglupd