"""Fungsi bantuan untuk algoritma pencarian rute."""

def bangun_adj(nodes, edges):
    """Membuat adjacency list dari daftar node dan edge."""
    adj = {node_id: [] for node_id in nodes}
    for u, v, cost in edges:
        adj[u].append((v, cost))
        adj[v].append((u, cost))
    return adj

def jalur(parent, tujuan):
    """Menyusun kembali jalur dari dictionary parent."""
    hasil = [tujuan]
    while hasil[-1] in parent:
        hasil.append(parent[hasil[-1]])
    return hasil[::-1]
