# Courier Parcel Tracking System



A Data Structures semester project that models a real courier operation:
parcel booking and tracking, delivery prioritisation, route finding between
hubs, rider assignment and customer records — each feature backed by the
data structure it is meant to demonstrate.

**Stack:** React + Vite (frontend) · FastAPI + SQLite (backend)

## Author

Sawaira Zia · BSAIM-A-25-23
BS Artificial Intelligence, Semester 3, Section A
University of Layyah · Supervisor: Muhammad Arshad
GitHub: https://github.com/Sawaira7173

## Features

- **Dashboard** — live counts of parcels, hubs, riders and customers
- **Parcels** — book a parcel, track it by ID, status timeline
- **Delivery Priority Queue** — urgent parcels are delivered first
- **Route Finder** — shortest route between hubs, with BFS/DFS views
- **Hubs & Riders** — network locations and rider assignment
- **Customers** — records kept in alphabetical order
- **DSA Lab** — the data structures behind each module, explained

## Data Structures Used

| Structure | Where it is used |
| --- | --- |
| Array / List | Parcel and hub listings |
| Linked List | Parcel status timeline |
| Stack | Undo / recent activity |
| Queue | Pending deliveries |
| Binary Heap (Priority Queue) | Urgent-first delivery order |
| Hash Table | Tracking-ID lookup |
| Binary Search Tree | Customers in A-Z order (in-order traversal) |
| Graph + Dijkstra / BFS / DFS | Route finding between hubs |
| Merge Sort + Binary Search | Sorting and searching parcels |

## Project Structure

```text
Courier-Parcel-Tracking/
|-- frontend/          React + Vite web app
|   |-- public/        Static assets
|   `-- src/           Pages, styles and images
|-- backend/           FastAPI + SQLite API
|   |-- routes/        API endpoints
|   |-- tests/         Unit tests
|   |-- database.py    SQLite setup and seed data
|   |-- dsa_engine.py  Data-structure implementations
|   `-- main.py        API entry point
|-- docs/              Architecture and DSA notes
|-- screenshots/       Project screenshots
|-- requirements.txt   Python dependencies
|-- run.bat            Windows one-click run
|-- run.sh             macOS / Linux run script
|-- install.bat        Windows dependency installer
`-- stop.bat           Windows stop script
```

## Setup and Run

### Windows

1. Extract the ZIP first (right-click, **Extract All**). Never run from
   inside the ZIP.
2. Open the extracted `Courier-Parcel-Tracking` folder and double-click
   `run.bat`.
3. On the first run, keep the internet on — Python, Node.js and all project
   packages install automatically.
4. The website opens in Chrome at http://localhost:5173
5. Later runs open the website directly, with no installation.
6. To stop, run `stop.bat`.

### macOS

Prerequisites: Python 3.10+ and Node.js LTS.

```bash
cd Courier-Parcel-Tracking
chmod +x run.sh
./run.sh
```

Then open http://localhost:5173

### Linux

Prerequisites: Python 3.10+ and Node.js LTS.

```bash
cd Courier-Parcel-Tracking
chmod +x run.sh
./run.sh
```

Then open http://localhost:5173

> The backend API runs at http://127.0.0.1:8000 and its interactive docs at
> http://127.0.0.1:8000/docs — that address is the API only, not the website.

## Tests

```bash
cd backend
python -m unittest discover tests
```

## Documentation

- [Architecture](docs/architecture.md)
- [Data Structures Explained](docs/dsa-explanation.md)

![Courier Parcel Tracking System](screenshots/courier-hero.png)
