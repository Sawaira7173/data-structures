"""Data Structures used by Courier Parcel Tracking System.
Array, Linked List, Stack, Queue, Binary Heap (Priority Queue),
Hash Table, Binary Search Tree, Graph (BFS/DFS/Dijkstra),
Sorting and Searching - each used in a real module.
"""
import heapq
from collections import deque

# ---------- Linked List (parcel status timeline) ----------
class Node:
    def __init__(self, data): self.data, self.next = data, None
class LinkedList:
    def __init__(self): self.head = None
    def append(self, data):
        n = Node(data)
        if not self.head: self.head = n; return
        cur = self.head
        while cur.next: cur = cur.next
        cur.next = n
    def to_list(self):
        out, cur = [], self.head
        while cur: out.append(cur.data); cur = cur.next
        return out

# ---------- Stack (undo last status) ----------
class Stack:
    def __init__(self): self.items = []
    def push(self, x): self.items.append(x)
    def pop(self): return self.items.pop() if self.items else None
    def peek(self): return self.items[-1] if self.items else None

# ---------- Queue (hub processing FIFO) ----------
class Queue:
    def __init__(self): self.items = deque()
    def enqueue(self, x): self.items.append(x)
    def dequeue(self): return self.items.popleft() if self.items else None
    def to_list(self): return list(self.items)

# ---------- Binary Heap Priority Queue (urgent delivery first) ----------
PRIORITY = {"Urgent": 0, "Express": 1, "Standard": 2}
class PriorityQueue:
    def __init__(self): self.heap = []; self.counter = 0
    def push(self, parcel):
        heapq.heappush(self.heap, (PRIORITY.get(parcel.get("priority","Standard"),2), self.counter, parcel)); self.counter += 1
    def pop(self): return heapq.heappop(self.heap)[2] if self.heap else None
    def peek(self): return self.heap[0][2] if self.heap else None
    def sorted_list(self): return [p for _,_,p in sorted(self.heap)]
    def heap_array(self): return [p for _,_,p in self.heap]

# ---------- Hash Table (tracking ID -> parcel, O(1) lookup) ----------
class HashTable:
    def __init__(self, size=64): self.size=size; self.buckets=[[] for _ in range(size)]
    def _hash(self, key): return sum(ord(c)*(i+1) for i,c in enumerate(str(key))) % self.size
    def put(self, key, value):
        b=self.buckets[self._hash(key)]
        for i,(k,_) in enumerate(b):
            if k==key: b[i]=(key,value); return
        b.append((key,value))
    def get(self, key):
        for k,v in self.buckets[self._hash(key)]:
            if k==key: return v
        return None

# ---------- BST (customers by name) ----------
class BSTNode:
    def __init__(self,key,value): self.key,self.value,self.left,self.right=key,value,None,None
class BST:
    def __init__(self): self.root=None
    def insert(self,key,value): self.root=self._ins(self.root,key,value)
    def _ins(self,n,key,value):
        if not n: return BSTNode(key,value)
        if key<n.key: n.left=self._ins(n.left,key,value)
        elif key>n.key: n.right=self._ins(n.right,key,value)
        else: n.value=value
        return n
    def inorder(self):
        out=[]
        def walk(n):
            if n: walk(n.left); out.append(n.value); walk(n.right)
        walk(self.root); return out
    def search(self,key):
        n=self.root
        while n:
            if key==n.key: return n.value
            n=n.left if key<n.key else n.right
        return None

# ---------- Graph + Dijkstra / BFS / DFS (route finder) ----------
class Graph:
    def __init__(self): self.adj={}
    def add_edge(self,a,b,km):
        self.adj.setdefault(a,[]).append((b,km)); self.adj.setdefault(b,[]).append((a,km))
    def dijkstra(self,start,goal):
        if start not in self.adj or goal not in self.adj: return None
        dist={start:0}; prev={}; pq=[(0,start)]; seen=set()
        while pq:
            d,u=heapq.heappop(pq)
            if u in seen: continue
            seen.add(u)
            if u==goal: break
            for v,w in self.adj.get(u,[]):
                nd=d+w
                if nd<dist.get(v,float('inf')):
                    dist[v]=nd; prev[v]=u; heapq.heappush(pq,(nd,v))
        if goal not in dist: return None
        path=[goal]
        while path[-1]!=start: path.append(prev[path[-1]])
        return {"path":list(reversed(path)),"distance_km":dist[goal],"eta_hours":round(dist[goal]/70,1)}
    def bfs(self,start):
        seen={start}; q=deque([start]); order=[]
        while q:
            u=q.popleft(); order.append(u)
            for v,_ in self.adj.get(u,[]):
                if v not in seen: seen.add(v); q.append(v)
        return order
    def dfs(self,start):
        seen=set(); order=[]
        def walk(u):
            seen.add(u); order.append(u)
            for v,_ in self.adj.get(u,[]):
                if v not in seen: walk(v)
        walk(start); return order

ROUTES=[("Lahore","Faisalabad",185),("Faisalabad","Layyah",215),("Lahore","Multan",340),
("Multan","Layyah",165),("Multan","Karachi",780),("Lahore","Islamabad",375),
("Islamabad","Faisalabad",310),("Karachi","Multan",780),("Layyah","Multan",165),
("Islamabad","Lahore",375),("Faisalabad","Multan",290)]
def build_graph():
    g=Graph(); seen=set()
    for a,b,km in ROUTES:
        if (b,a) in seen: continue
        seen.add((a,b)); g.add_edge(a,b,km)
    return g

# ---------- Sorting / Searching ----------
def merge_sort(items,key):
    if len(items)<=1: return items
    mid=len(items)//2; left=merge_sort(items[:mid],key); right=merge_sort(items[mid:],key)
    out=[]; i=j=0
    while i<len(left) and j<len(right):
        if key(left[i])<=key(right[j]): out.append(left[i]); i+=1
        else: out.append(right[j]); j+=1
    return out+left[i:]+right[j:]
def binary_search(sorted_items,target,key):
    lo,hi=0,len(sorted_items)-1
    while lo<=hi:
        mid=(lo+hi)//2; v=key(sorted_items[mid])
        if v==target: return sorted_items[mid]
        if v<target: lo=mid+1
        else: hi=mid-1
    return None
