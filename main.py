"""Program utama Proyek 2 DAA."""
from data import muat, subgraf
from routing import dijkstra, dnc
from allocation import dp, backtracking
from benchmark import ukur

def main():
    nodes, edges, items = muat()

    print("=== PENGUJIAN ALGORITMA PENCARIAN RUTE ===")
    for nama, jumlah_node in [
        ("Kecil", 50),
        ("Sedang", 250),
        ("Besar", 1000),
        ("Ekstrim", 5000),
    ]:
        node_uji, edge_uji, tujuan = subgraf(nodes, edges, jumlah_node)

        for nama_algoritma, fungsi in [
            ("D&C", dnc),
            ("Greedy", dijkstra),
        ]:
            ms, mb, (cost, path, kedalaman) = ukur(
                fungsi, node_uji, edge_uji, 0, tujuan
            )
            print(
                f"{nama_algoritma:7s} {nama:8s} "
                f"V={len(node_uji)} E={len(edge_uji)} tujuan={tujuan} "
                f"{ms:.2f} ms {mb:.2f} MB "
                f"rekursi={kedalaman} cost={cost} langkah={len(path)-1}"
            )

    print("\\n=== PENGUJIAN ALGORITMA PEMILIHAN BARANG ===")
    for nama, jumlah_item, kapasitas in [
        ("Kecil", 15, 150),
        ("Sedang", 100, 1000),
        ("Besar", 500, 5000),
        ("Ekstrim", 2000, 20000),
    ]:
        item_uji = items[:jumlah_item]

        ms, mb, (nilai, dipilih, _) = ukur(
            dp, item_uji, kapasitas, ulang=3
        )
        print(
            f"DP      {nama:8s} N={jumlah_item} W={kapasitas} "
            f"{ms:.2f} ms {mb:.2f} MB nilai={nilai}"
        )

        ms, mb, (nilai, dipilih, kedalaman, tuntas) = ukur(
            backtracking, item_uji, kapasitas, ulang=3
        )
        print(
            f"BT      {nama:8s} N={jumlah_item} W={kapasitas} "
            f"{ms:.2f} ms {mb:.2f} MB "
            f"rekursi={kedalaman} nilai={nilai} tuntas={tuntas}"
        )

if __name__ == "__main__":
    main()
