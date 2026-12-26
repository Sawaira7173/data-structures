from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import random
from database import rows, execute
from dsa_engine import PriorityQueue, HashTable, BST, build_graph, merge_sort, binary_search, LinkedList

router=APIRouter(prefix="/api")
graph=build_graph()

class ParcelIn(BaseModel):
    sender:str; receiver:str; from_city:str; to_city:str; weight:float=1.0; priority:str="Standard"; cod:int=0
class StatusIn(BaseModel): status:str; location:str=""
class NameIn(BaseModel): name:str; city:str=""; extra:str=""

@router.get("/dashboard")
def dashboard():
    p=rows("SELECT * FROM parcels")
    return {"total":len(p),"delivered":sum(1 for x in p if x["status"]=="Delivered"),
    "in_transit":sum(1 for x in p if x["status"] in("In Transit","Out for Delivery")),
    "at_hub":sum(1 for x in p if x["status"]=="At Hub"),"cod_total":sum(x["cod"] for x in p if x["status"]!="Delivered"),
    "hubs":len(rows("SELECT * FROM hubs")),"riders":len(rows("SELECT * FROM riders")),"customers":len(rows("SELECT * FROM customers")),
    "recent":merge_sort(p,lambda x:x["id"])[-5:][::-1]}
@router.get("/parcels")
def parcels(): return merge_sort(rows("SELECT * FROM parcels"),lambda x:x["id"])[::-1]
@router.post("/parcels")
def book(data:ParcelIn):
    pid=f"CPT-{random.randint(100000,999999)}"
    while rows("SELECT id FROM parcels WHERE id=?",(pid,)): pid=f"CPT-{random.randint(100000,999999)}"
    execute("INSERT INTO parcels VALUES(?,?,?,?,?,?,?,?,?,'',datetime('now'))",(pid,data.sender,data.receiver,data.from_city,data.to_city,data.weight,data.priority,"Booked",data.cod))
    execute("INSERT INTO events(parcel_id,status,location,time) VALUES(?,?,?,datetime('now'))",(pid,"Booked",data.from_city))
    return track(pid)
@router.get("/parcels/{pid}/track")
def track(pid:str):
    table=HashTable()
    for p in rows("SELECT * FROM parcels"): table.put(p["id"],p)
    parcel=table.get(pid.strip().upper())
    if not parcel: raise HTTPException(404,"Tracking ID not found")
    timeline=LinkedList()
    for e in rows("SELECT * FROM events WHERE parcel_id=? ORDER BY id",(parcel["id"],)): timeline.append(e)
    parcel["timeline"]=timeline.to_list()
    route=graph.dijkstra(parcel["from_city"],parcel["to_city"]) if parcel["from_city"]!=parcel["to_city"] else {"path":[parcel["from_city"]],"distance_km":0,"eta_hours":0}
    parcel["route"]=route
    return parcel
@router.patch("/parcels/{pid}/status")
def set_status(pid:str,data:StatusIn):
    if not rows("SELECT id FROM parcels WHERE id=?",(pid,)): raise HTTPException(404,"Parcel not found")
    execute("UPDATE parcels SET status=? WHERE id=?",(data.status,pid))
    execute("INSERT INTO events(parcel_id,status,location,time) VALUES(?,?,?,datetime('now'))",(pid,data.status,data.location or "Updated"))
    return track(pid)
@router.get("/priority-queue")
def priority_queue():
    pq=PriorityQueue()
    for p in rows("SELECT * FROM parcels WHERE status NOT IN ('Delivered','Out for Delivery')"): pq.push(p)
    return {"heap":pq.heap_array(),"order":pq.sorted_list(),"next":pq.peek()}
@router.post("/priority-queue/dispatch")
def dispatch():
    pq=PriorityQueue()
    for p in rows("SELECT * FROM parcels WHERE status NOT IN ('Delivered','Out for Delivery')"): pq.push(p)
    parcel=pq.pop()
    if not parcel: raise HTTPException(400,"Queue is empty")
    riders=rows("SELECT * FROM riders WHERE status='Available' ORDER BY deliveries ASC")
    rider=riders[0]["name"] if riders else "Unassigned"
    execute("UPDATE parcels SET status='Out for Delivery',rider=? WHERE id=?",(rider,parcel["id"]))
    execute("INSERT INTO events(parcel_id,status,location,time) VALUES(?,?,?,datetime('now'))",(parcel["id"],"Out for Delivery",parcel["to_city"]))
    if riders: execute("UPDATE riders SET status='On Delivery' WHERE id=?",(riders[0]["id"],))
    return {"dispatched":parcel["id"],"priority":parcel["priority"],"rider":rider}
@router.get("/route")
def route(from_city:str,to_city:str):
    if from_city==to_city: return {"path":[from_city],"distance_km":0,"eta_hours":0}
    r=graph.dijkstra(from_city,to_city)
    if not r: raise HTTPException(404,"No route found")
    r["bfs"]=graph.bfs(from_city); r["dfs"]=graph.dfs(from_city); return r
@router.get("/hubs")
def hubs(): return rows("SELECT * FROM hubs")
@router.get("/riders")
def riders(): return merge_sort(rows("SELECT * FROM riders"),lambda x:-x["deliveries"])
@router.get("/customers")
def customers():
    bst=BST()
    for c in rows("SELECT * FROM customers"): bst.insert(c["name"].lower(),c)
    return bst.inorder()
@router.post("/customers")
def add_customer(data:NameIn):
    execute("INSERT INTO customers(name,city,phone,parcels) VALUES(?,?,?,0)",(data.name,data.city,data.extra)); return customers()
@router.post("/riders")
def add_rider(data:NameIn):
    execute("INSERT INTO riders(name,city,vehicle,status,deliveries) VALUES(?,?,?,'Available',0)",(data.name,data.city,data.extra or "Motorcycle")); return riders()
@router.post("/hubs")
def add_hub(data:NameIn):
    execute("INSERT INTO hubs(name,city,capacity) VALUES(?,?,300)",(data.name,data.city)); return hubs()
@router.get("/search")
def search(q:str):
    items=merge_sort(rows("SELECT * FROM parcels"),lambda x:x["id"])
    hit=binary_search(items,q.strip().upper(),lambda x:x["id"])
    return {"found":hit}
