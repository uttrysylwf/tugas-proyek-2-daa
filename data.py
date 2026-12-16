"""Fungsi untuk membaca dan menyiapkan tiga dataset CSV."""
import csv
from collections import deque
from pathlib import Path

FOLDER_DATASET = Path(__file__).parent / "dataset"

def baca(nama_file):
    """Membaca satu file CSV dan mengembalikan daftar dictionary."""
    lokasi = FOLDER_DATASET / nama_file
    with open(lokasi, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def muat():
    """Memuat dataset node, edge, dan item."""
    nodes = {
        int(row["node_id"]): float(row["x"])
        for row in baca("disaster_routing_nodes_L5_5000.csv")
    }

    edges = [
        (int(row["u"]), int(row["v"]), int(row["cost"]))
        for row in baca("disaster_routing_edges_L5_50000.csv")
    ]

    items = [
        (
            int(row["item_id"]),
            int(row["weight_kg"]),
            int(row["urgency_value"]),
            int(row["mandatory_partner_id"]),
            int(row["forbidden_partner_id"]),
        )
        for row in baca("disaster_allocation_items_S5_2000.csv")
    ]

    return nodes, edges, items

def subgraf(nodes, edges, n):
    """Mengambil n simpul pertama yang ditemukan melalui BFS dari node 0."""
    adj = {}
    for u, v, _ in edges:
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)

    urut = [0]
    dilihat = {0}
    antrean = deque([0])

    while antrean and len(urut) < n:
        u = antrean.popleft()
        for v in adj.get(u, []):
            if v not in dilihat and len(urut) < n:
                dilihat.add(v)
                urut.append(v)
                antrean.append(v)

    return (
        {i: nodes[i] for i in urut},
        [edge for edge in edges if edge[0] in dilihat and edge[1] in dilihat],
        urut[-1],
    )
