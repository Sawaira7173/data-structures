import sys, os, unittest, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__),'..'))
import database
database.DB=os.path.join(tempfile.mkdtemp(),"test.db")
database.init_db()
from routes.api import dashboard, parcels, track, priority_queue, route, customers
class TestAPI(unittest.TestCase):
    def test_dashboard(self): self.assertEqual(dashboard()["hubs"],6)
    def test_parcels_seeded(self): self.assertEqual(len(parcels()),12)
    def test_track(self):
        p=track("CPT-784512"); self.assertEqual(p["status"],"Out for Delivery"); self.assertTrue(p["timeline"])
    def test_priority_next_urgent(self): self.assertEqual(priority_queue()["next"]["priority"],"Urgent")
    def test_route(self): self.assertEqual(route("Layyah","Karachi")["distance_km"],945)
    def test_customers_sorted(self):
        names=[c["name"] for c in customers()]; self.assertEqual(names,sorted(names))
if __name__=="__main__": unittest.main()
