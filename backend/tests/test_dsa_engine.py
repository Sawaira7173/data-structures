import sys, os, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__),'..'))
from dsa_engine import *
class TestDSA(unittest.TestCase):
    def test_heap_priority(self):
        pq=PriorityQueue()
        pq.push({"id":"A","priority":"Standard"}); pq.push({"id":"B","priority":"Urgent"}); pq.push({"id":"C","priority":"Express"})
        self.assertEqual([pq.pop()["id"] for _ in range(3)],["B","C","A"])
    def test_hash(self):
        h=HashTable(); h.put("CPT-1",{"id":"CPT-1"}); self.assertEqual(h.get("CPT-1")["id"],"CPT-1"); self.assertIsNone(h.get("X"))
    def test_linked_list(self):
        ll=LinkedList(); ll.append("Booked"); ll.append("Delivered"); self.assertEqual(ll.to_list(),["Booked","Delivered"])
    def test_stack_queue(self):
        s=Stack(); s.push(1); s.push(2); self.assertEqual(s.pop(),2)
        q=Queue(); q.enqueue(1); q.enqueue(2); self.assertEqual(q.dequeue(),1)
    def test_bst(self):
        b=BST(); b.insert("zainab",1); b.insert("ayesha",2); self.assertEqual(b.inorder(),[2,1]); self.assertEqual(b.search("ayesha"),2)
    def test_dijkstra(self):
        r=build_graph().dijkstra("Layyah","Karachi"); self.assertEqual(r["distance_km"],945); self.assertEqual(r["path"][0],"Layyah"); self.assertEqual(r["path"][-1],"Karachi")
    def test_bfs_dfs(self):
        g=build_graph(); self.assertIn("Karachi",g.bfs("Lahore")); self.assertIn("Karachi",g.dfs("Lahore"))
    def test_sort_search(self):
        items=merge_sort([{"id":"C"},{"id":"A"},{"id":"B"}],lambda x:x["id"])
        self.assertEqual([x["id"] for x in items],["A","B","C"])
        self.assertEqual(binary_search(items,"B",lambda x:x["id"])["id"],"B")
if __name__=="__main__": unittest.main()
