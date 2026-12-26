import sqlite3, os, random
DB=os.path.join(os.path.dirname(__file__),"courier.db")
def conn():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
def init_db():
    c=conn(); cur=c.cursor()
    cur.executescript("""
    CREATE TABLE IF NOT EXISTS hubs(id INTEGER PRIMARY KEY,name TEXT,city TEXT,capacity INTEGER);
    CREATE TABLE IF NOT EXISTS riders(id INTEGER PRIMARY KEY,name TEXT,city TEXT,vehicle TEXT,status TEXT,deliveries INTEGER);
    CREATE TABLE IF NOT EXISTS customers(id INTEGER PRIMARY KEY,name TEXT,city TEXT,phone TEXT,parcels INTEGER);
    CREATE TABLE IF NOT EXISTS parcels(id TEXT PRIMARY KEY,sender TEXT,receiver TEXT,from_city TEXT,to_city TEXT,weight REAL,priority TEXT,status TEXT,cod INTEGER,rider TEXT,created TEXT);
    CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY AUTOINCREMENT,parcel_id TEXT,status TEXT,location TEXT,time TEXT);
    """)
    if cur.execute("SELECT COUNT(*) FROM hubs").fetchone()[0]==0:
        hubs=[("Lahore Central Hub","Lahore",500),("Karachi Port Hub","Karachi",650),("Islamabad Hub","Islamabad",400),("Faisalabad Hub","Faisalabad",300),("Multan Hub","Multan",280),("Layyah Hub","Layyah",150)]
        cur.executemany("INSERT INTO hubs(name,city,capacity) VALUES(?,?,?)",hubs)
        riders=[("Bilal Ahmed","Lahore","Motorcycle","Available",142),("Usman Tariq","Karachi","Van","On Delivery",98),("Ali Raza","Islamabad","Motorcycle","Available",76),("Hassan Javed","Faisalabad","Motorcycle","Available",64),("Imran Sheikh","Multan","Van","On Delivery",121),("Kamran Aslam","Layyah","Motorcycle","Available",45),("Shahid Mehmood","Lahore","Van","Available",167)]
        cur.executemany("INSERT INTO riders(name,city,vehicle,status,deliveries) VALUES(?,?,?,?,?)",riders)
        customers=[("Ayesha Khan","Lahore","0300-1234567",12),("Fatima Noor","Karachi","0321-7654321",8),("Ahmed Raza","Islamabad","0333-5551234",15),("Maryam Tariq","Faisalabad","0345-9998877",5),("Zainab Ali","Multan","0301-2223344",9),("Omar Farooq","Layyah","0302-6667788",4),("Hira Shahid","Lahore","0322-1112233",18),("Usama Iqbal","Karachi","0331-4445566",7)]
        cur.executemany("INSERT INTO customers(name,city,phone,parcels) VALUES(?,?,?,?)",customers)
        parcels=[
        ("CPT-784512","Ayesha Khan","Fatima Noor","Lahore","Karachi",2.5,"Urgent","Out for Delivery",4500,"Usman Tariq"),
        ("CPT-784523","Ahmed Raza","Omar Farooq","Islamabad","Layyah",1.2,"Express","In Transit",0,""),
        ("CPT-784534","Hira Shahid","Zainab Ali","Lahore","Multan",0.8,"Standard","At Hub",2300,""),
        ("CPT-784545","Usama Iqbal","Ayesha Khan","Karachi","Lahore",5.0,"Urgent","Booked",8900,""),
        ("CPT-784556","Maryam Tariq","Ahmed Raza","Faisalabad","Islamabad",1.5,"Express","In Transit",0,""),
        ("CPT-784567","Zainab Ali","Hira Shahid","Multan","Lahore",0.5,"Standard","Delivered",1200,"Shahid Mehmood"),
        ("CPT-784578","Omar Farooq","Maryam Tariq","Layyah","Faisalabad",3.0,"Standard","At Hub",3400,""),
        ("CPT-784589","Fatima Noor","Usama Iqbal","Karachi","Karachi",0.9,"Express","Out for Delivery",0,"Usman Tariq"),
        ("CPT-784590","Ahmed Raza","Ayesha Khan","Islamabad","Lahore",2.0,"Urgent","In Transit",5600,""),
        ("CPT-784601","Ayesha Khan","Omar Farooq","Lahore","Layyah",1.1,"Standard","Booked",1800,""),
        ("CPT-784612","Hira Shahid","Fatima Noor","Lahore","Karachi",4.2,"Express","At Hub",7200,""),
        ("CPT-784623","Zainab Ali","Ahmed Raza","Multan","Islamabad",0.7,"Standard","Delivered",0,"Ali Raza")]
        stages=["Booked","At Hub","In Transit","Out for Delivery","Delivered"]
        for pid,s,r,fc,tc,w,pr,st,cod,rider in parcels:
            cur.execute("INSERT INTO parcels VALUES(?,?,?,?,?,?,?,?,?,?,datetime('now'))",(pid,s,r,fc,tc,w,pr,st,cod,rider))
            upto=stages.index(st)+1
            locs=[fc,fc+" Hub","On route to "+tc,tc,tc]
            for i in range(upto):
                cur.execute("INSERT INTO events(parcel_id,status,location,time) VALUES(?,?,?,datetime('now',?))",(pid,stages[i],locs[i],f"-{upto-i} hours"))
    c.commit(); c.close()
def rows(sql,args=()):
    c=conn(); r=[dict(x) for x in c.execute(sql,args).fetchall()]; c.close(); return r
def execute(sql,args=()):
    c=conn(); cur=c.execute(sql,args); c.commit(); lid=cur.lastrowid; c.close(); return lid
