"""Algoritma pencarian rute: Greedy/Dijkstra dan Divide and Conquer."""
import heapq
from collections import deque
from graph_utils import bangun_adj, jalur

def dijkstra(nodes, edges, mulai, tujuan):
    """Mencari rute terpendek menggunakan algoritma Dijkstra."""
    adj = bangun_adj(nodes, edges)
    jarak = {mulai: 0}
    parent = {}
    priority_queue = [(0, mulai)]

    while priority_queue:
        biaya, u = heapq.heappop(priority_queue)

        if u == tujuan:
            return biaya, jalur(parent, tujuan), 0

        if biaya > jarak[u]:
            continue

        for v, cost in adj[u]:
            biaya_baru = biaya + cost
            if biaya_baru < jarak.get(v, float("inf")):
                jarak[v] = biaya_baru
                parent[v] = u
                heapq.heappush(priority_queue, (biaya_baru, v))

    return None, [], 0

def dnc(nodes, edges, mulai, tujuan, daun=8):
    """Pencarian rute menggunakan pendekatan Divide and Conquer."""
    adj = bangun_adj(nodes, edges)
    urut = sorted(nodes, key=nodes.get)
    posisi = {node_id: i for i, node_id in enumerate(urut)}
    INF = float("inf")

    jarak = {node_id: INF for node_id in nodes}
    jarak[mulai] = 0
    parent = {}
    kedalaman_maks = [0]

    def sebarkan(awal, lo, hi):
        """Memperbaiki jarak pada bagian urutan [lo, hi)."""
        antrean = deque(awal)
        dalam_antrean = set(antrean)

        while antrean:
            u = antrean.popleft()
            dalam_antrean.discard(u)

            for v, cost in adj[u]:
                if lo <= posisi[v] < hi and jarak[u] + cost < jarak[v]:
                    jarak[v] = jarak[u] + cost
                    parent[v] = u
                    if v not in dalam_antrean:
                        antrean.append(v)
                        dalam_antrean.add(v)

    def selesaikan(lo, hi, kedalaman):
        kedalaman_maks[0] = max(kedalaman_maks[0], kedalaman)

        if hi - lo <= daun:
            simpul_terjangkau = [
                u for u in urut[lo:hi] if jarak[u] < INF
            ]
            sebarkan(simpul_terjangkau, lo, hi)
            return

        tengah = (lo + hi) // 2
        selesaikan(lo, tengah, kedalaman + 1)
        selesaikan(tengah, hi, kedalaman + 1)

        batas = [
            u for u in urut[lo:hi]
            if jarak[u] < INF
            and any(
                lo <= posisi[v] < hi
                and (posisi[v] < tengah) != (posisi[u] < tengah)
                for v, _ in adj[u]
            )
        ]
        sebarkan(batas, lo, hi)

    selesaikan(0, len(urut), 1)

    if jarak[tujuan] == INF:
        return None, [], kedalaman_maks[0]

    return jarak[tujuan], jalur(parent, tujuan), kedalaman_maks[0]
