import { useEffect, useState } from 'react'
import { LayoutDashboard, Package, ListOrdered, Route, Warehouse, Bike, Users, FlaskConical, Info, Sun, Moon, Search, Plus, Truck, MapPin, CheckCircle2, Clock, Banknote } from 'lucide-react'
import hero from './assets/images/courier-hero.png'
import profile from './assets/images/profile-sawaira.webp'
import logo from './assets/images/logo.svg'

const CITIES=['Lahore','Karachi','Islamabad','Faisalabad','Multan','Layyah']
const STAGES=['Booked','At Hub','In Transit','Out for Delivery','Delivered']
const api=async(url,opts)=>{const r=await fetch(url,opts);if(!r.ok)throw new Error((await r.json().catch(()=>({}))).detail||'Request failed');return r.json()}
const post=(url,body)=>api(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)})

export default function App(){
 const [page,setPage]=useState('Dashboard');const [dark,setDark]=useState(false)
 const [dash,setDash]=useState(null);const [parcels,setParcels]=useState([]);const [hubs,setHubs]=useState([])
 const [riders,setRiders]=useState([]);const [customers,setCustomers]=useState([]);const [pq,setPq]=useState(null)
 const [trackId,setTrackId]=useState('CPT-784512');const [tracked,setTracked]=useState(null);const [msg,setMsg]=useState('')
 const [from,setFrom]=useState('Layyah');const [to,setTo]=useState('Karachi');const [route,setRoute]=useState(null)
 const [form,setForm]=useState({sender:'',receiver:'',from_city:'Lahore',to_city:'Karachi',weight:1,priority:'Standard',cod:0})
 const load=async()=>{try{setDash(await api('/api/dashboard'));setParcels(await api('/api/parcels'));setHubs(await api('/api/hubs'));setRiders(await api('/api/riders'));setCustomers(await api('/api/customers'));setPq(await api('/api/priority-queue'))}catch(e){setMsg('Backend se connect nahi ho raha. run.bat se dono windows chal rahi hain?')}}
 useEffect(()=>{load()},[])
 const track=async(id=trackId)=>{try{setTracked(await api(`/api/parcels/${id}/track`));setMsg('')}catch(e){setTracked(null);setMsg(e.message)}}
 const book=async(e)=>{e.preventDefault();const p=await post('/api/parcels',form);setMsg(`Parcel booked! Tracking ID: ${p.id}`);setTracked(p);setTrackId(p.id);load()}
 const advance=async(p)=>{const next=STAGES[Math.min(STAGES.indexOf(p.status)+1,4)];await api(`/api/parcels/${p.id}/status`,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({status:next,location:p.to_city})});load();if(tracked?.id===p.id)track(p.id)}
 const dispatch=async()=>{try{const r=await post('/api/priority-queue/dispatch',{});setMsg(`Dispatched ${r.dispatched} (${r.priority}) with rider ${r.rider}`);load()}catch(e){setMsg(e.message)}}
 const findRoute=async()=>{setRoute(await api(`/api/route?from_city=${from}&to_city=${to}`))}
 const nav=[['Dashboard',LayoutDashboard],['Parcels',Package],['Priority Queue',ListOrdered],['Route Finder',Route],['Hubs',Warehouse],['Riders',Bike],['Customers',Users],['DSA Lab',FlaskConical],['About',Info]]
 return <div className={dark?'app dark':'app'}>
  <header><div className="brand"><img src={logo} alt="logo"/><div><b>Courier Parcel</b><span>Tracking System</span></div></div>
   <nav>{nav.map(([n,Icon])=><button key={n} className={page===n?'active':''} onClick={()=>setPage(n)}><Icon size={17}/>{n}</button>)}</nav>
   <button className="iconbtn" onClick={()=>setDark(!dark)}>{dark?<Sun/>:<Moon/>}</button></header>
  <main>
   {msg&&<div className="notice">{msg}</div>}
   {page==='Dashboard'&&<><section className="hero"><img src={hero} alt="Courier hub"/><div className="heroText"><h1>Track every parcel,<br/>every step of the way.</h1><p>Data Structures semester project — heap priority delivery, Dijkstra routes and hash-table tracking.</p>
    <div className="trackbar"><Search/><input value={trackId} onChange={e=>setTrackId(e.target.value)} placeholder="Tracking ID e.g. CPT-784512"/><button onClick={()=>track()}>Track</button></div></div></section>
    {tracked&&<ParcelDetail p={tracked}/>}
    <section className="stats">{[['Total Parcels',dash?.total],['In Transit',dash?.in_transit],['At Hub',dash?.at_hub],['Delivered',dash?.delivered],['COD Pending','Rs. '+(dash?.cod_total??0).toLocaleString()],['Hubs',dash?.hubs],['Riders',dash?.riders],['Customers',dash?.customers]].map(([k,v])=><div className="stat" key={k}><span>{k}</span><b>{v??'—'}</b></div>)}</section>
    <h2>Recent Parcels</h2><ParcelTable parcels={dash?.recent||[]} advance={advance} track={(id)=>{setTrackId(id);track(id)}}/></>}
   {page==='Parcels'&&<><h1>Parcels</h1><form className="card form" onSubmit={book}><h3><Plus size={18}/> Book a Parcel</h3>
    <input required placeholder="Sender name" value={form.sender} onChange={e=>setForm({...form,sender:e.target.value})}/>
    <input required placeholder="Receiver name" value={form.receiver} onChange={e=>setForm({...form,receiver:e.target.value})}/>
    <select value={form.from_city} onChange={e=>setForm({...form,from_city:e.target.value})}>{CITIES.map(c=><option key={c}>{c}</option>)}</select>
    <select value={form.to_city} onChange={e=>setForm({...form,to_city:e.target.value})}>{CITIES.map(c=><option key={c}>{c}</option>)}</select>
    <input type="number" step="0.1" min="0.1" placeholder="Weight kg" value={form.weight} onChange={e=>setForm({...form,weight:+e.target.value})}/>
    <select value={form.priority} onChange={e=>setForm({...form,priority:e.target.value})}><option>Standard</option><option>Express</option><option>Urgent</option></select>
    <input type="number" min="0" placeholder="COD Rs." value={form.cod} onChange={e=>setForm({...form,cod:+e.target.value})}/>
    <button className="primary">Book Parcel</button></form>
    <div className="trackbar card"><Search/><input value={trackId} onChange={e=>setTrackId(e.target.value)} placeholder="Tracking ID"/><button onClick={()=>track()}>Track</button></div>
    {tracked&&<ParcelDetail p={tracked}/>}
    <ParcelTable parcels={parcels} advance={advance} track={(id)=>{setTrackId(id);track(id)}}/></>}
   {page==='Priority Queue'&&<><h1>Delivery Priority Queue</h1><p className="sub">Binary heap — Urgent parcels dispatch first, then Express, then Standard. Root of the heap is always the next delivery.</p>
    <button className="primary" onClick={dispatch}><Truck size={17}/> Dispatch Next Parcel</button>
    <div className="heap">{pq?.heap?.map((p,i)=><div key={p.id} className={i===0?'heapnode root':'heapnode'}><span>#{i}</span><b>{p.id}</b><em className={'pill '+p.priority}>{p.priority}</em><small>{p.from_city} → {p.to_city}</small></div>)}</div>
    <h2>Dispatch Order</h2><ParcelTable parcels={pq?.order||[]} advance={advance} track={(id)=>{setTrackId(id);track(id);setPage('Parcels')}}/></>}
   {page==='Route Finder'&&<><h1>Route Finder</h1><p className="sub">Graph of courier hubs + Dijkstra shortest path.</p>
    <div className="card form"><select value={from} onChange={e=>setFrom(e.target.value)}>{CITIES.map(c=><option key={c}>{c}</option>)}</select>
    <select value={to} onChange={e=>setTo(e.target.value)}>{CITIES.map(c=><option key={c}>{c}</option>)}</select>
    <button className="primary" onClick={findRoute}>Find Shortest Route</button></div>
    {route&&<div className="card"><div className="routepath">{route.path.map((c,i)=><span key={i}><MapPin size={16}/>{c}{i<route.path.length-1&&<i>→</i>}</span>)}</div>
    <p><b>{route.distance_km} km</b> · approx <b>{route.eta_hours} hours</b></p>
    <p className="sub">BFS order: {route.bfs?.join(' → ')}</p><p className="sub">DFS order: {route.dfs?.join(' → ')}</p></div>}</>}
   {page==='Hubs'&&<SimpleList title="Courier Hubs" items={hubs} render={h=><><b>{h.name}</b><span>{h.city} · capacity {h.capacity} parcels/day</span></>}/>}
   {page==='Riders'&&<SimpleList title="Riders" items={riders} render={r=><><b>{r.name}</b><span>{r.city} · {r.vehicle} · {r.deliveries} deliveries</span><em className="pill">{r.status}</em></>}/>}
   {page==='Customers'&&<><p className="sub">Stored in a Binary Search Tree — shown in alphabetical (in-order) sequence.</p><SimpleList title="Customers" items={customers} render={c=><><b>{c.name}</b><span>{c.city} · {c.phone} · {c.parcels} parcels</span></>}/></>}
   {page==='DSA Lab'&&<DsaLab/>}
   {page==='About'&&<section className="card about"><img className="logoBig" src={logo} alt="logo"/><h1>Courier Parcel Tracking System</h1>
    <img className="profile" src={profile} alt="Sawaira Zia"/><h2>Sawaira Zia</h2>
    <p>BSAIM-A-25-23</p><p>Artificial Intelligence · Semester 3rd, Section A</p><p>University of Layyah</p>
    <p>Supervisor: Muhammad Arshad</p>
    <p><a href="https://github.com/Sawaira7173" target="_blank">GitHub: Sawaira7173</a></p>
  </main><footer>Courier Parcel Tracking System · Data Structures Project · University of Layyah</footer></div>
}
function ParcelDetail({p}){const idx=STAGES.indexOf(p.status);return <section className="card"><h3>{p.id} <em className={'pill '+p.priority}>{p.priority}</em></h3>
 <p>{p.sender} ({p.from_city}) → {p.receiver} ({p.to_city}) · {p.weight} kg{p.cod?` · COD Rs. ${p.cod.toLocaleString()}`:''}{p.rider?` · Rider: ${p.rider}`:''}</p>
 <div className="progress">{STAGES.map((s,i)=><div key={s} className={i<=idx?'done':''}>{i<=idx?<CheckCircle2 size={18}/>:<Clock size={18}/>}<span>{s}</span></div>)}</div>
 <ul className="timeline">{p.timeline?.map(e=><li key={e.id}><b>{e.status}</b> — {e.location} <small>{e.time}</small></li>)}</ul>
 {p.route&&<p className="sub">Route: {p.route.path.join(' → ')} · {p.route.distance_km} km · ~{p.route.eta_hours} hrs</p>}</section>}
function ParcelTable({parcels,advance,track}){return <div className="tablewrap"><table><thead><tr><th>Tracking ID</th><th>Sender → Receiver</th><th>Route</th><th>Priority</th><th>Status</th><th>COD</th><th></th></tr></thead>
 <tbody>{parcels.map(p=><tr key={p.id}><td><button className="link" onClick={()=>track(p.id)}>{p.id}</button></td><td>{p.sender} → {p.receiver}</td><td>{p.from_city} → {p.to_city}</td>
 <td><em className={'pill '+p.priority}>{p.priority}</em></td><td>{p.status}</td><td>{p.cod?'Rs. '+p.cod.toLocaleString():'—'}</td>
 <td>{p.status!=='Delivered'&&<button onClick={()=>advance(p)}>Move →</button>}</td></tr>)}</tbody></table></div>}
function SimpleList({title,items,render}){return <><h1>{title}</h1><div className="grid">{items.map((it,i)=><div className="card item" key={it.id||i}>{render(it)}</div>)}</div></>}
function DsaLab(){
 const [heap,setHeap]=useState([5,12,8,20,15]);const [out,setOut]=useState('')
 const extract=()=>{if(!heap.length)return;const h=[...heap];const min=h[0];const last=h.pop();if(h.length){h[0]=last;let i=0;while(true){let l=2*i+1,r=l+1,s=i;if(l<h.length&&h[l]<h[s])s=l;if(r<h.length&&h[r]<h[s])s=r;if(s===i)break;[h[i],h[s]]=[h[s],h[i]];i=s}}setHeap(h);setOut(`Extract-min removed ${min}. New root: ${h[0]??'empty'}`)}
 const concepts=[
 ['Array','Parcel list and dashboard stats stored in arrays. O(1) index access.'],
 ['Linked List','Each parcel timeline is a linked list of status events, appended in order.'],
 ['Stack','Undo history of status changes — last change pops first (LIFO).'],
 ['Queue','Hub processing is FIFO: first parcel in, first parcel processed.'],
 ['Binary Heap / Priority Queue','Urgent → Express → Standard dispatch. Extract-min is O(log n).'],
 ['Hash Table','Tracking ID lookup CPT-xxxxxx in O(1) average time.'],
 ['Binary Search Tree','Customers kept sorted by name; in-order traversal gives A–Z list.'],
 ['Graph + Dijkstra','Hubs are vertices, roads are weighted edges; shortest route in km.'],
 ['BFS / DFS','Breadth-first and depth-first hub traversal shown in Route Finder.'],
 ['Merge Sort + Binary Search','Parcels sorted by ID with merge sort, searched with binary search O(log n).']]
 return <><h1>DSA Lab</h1><p className="sub">Every concept below is actually used in this project — not just theory.</p>
 <div className="card"><h3>Try it: Heap Extract-Min</h3><div className="heap">{heap.map((v,i)=><div key={i} className={i===0?'heapnode root':'heapnode'}><span>#{i}</span><b>{v}</b></div>)}</div>
 <button className="primary" onClick={extract}>Extract Min</button> <button onClick={()=>{setHeap([5,12,8,20,15]);setOut('')}}>Reset</button>{out&&<p>{out}</p>}</div>
 <div className="grid">{concepts.map(([t,d])=><div className="card item" key={t}><b>{t}</b><span>{d}</span></div>)}</div></>
}
