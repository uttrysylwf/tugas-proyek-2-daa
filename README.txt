PROYEK 2 DAA - VERSI FILE TERPISAH

STRUKTUR FOLDER
Proyek_DAA_Terpisah/
|
|-- main.py
|-- data.py
|-- graph_utils.py
|-- routing.py
|-- allocation.py
|-- benchmark.py
|-- README.txt
|
|-- dataset/
    |-- disaster_routing_nodes_L5_5000.csv
    |-- disaster_routing_edges_L5_50000.csv
    |-- disaster_allocation_items_S5_2000.csv

FUNGSI SETIAP FILE
1. main.py
   Program utama untuk menjalankan seluruh pengujian algoritma.

2. data.py
   Membaca ketiga dataset CSV dan membentuk subgraf untuk pengujian.

3. graph_utils.py
   Berisi fungsi bantuan graf: adjacency list dan penyusunan jalur.

4. routing.py
   Berisi algoritma Dijkstra (Greedy) dan Divide and Conquer (D&C).

5. allocation.py
   Berisi algoritma Dynamic Programming (DP), Backtracking,
   serta class Habis untuk penanda batas waktu.

6. benchmark.py
   Mengukur waktu eksekusi dan penggunaan memori.

TIGA DATASET
- disaster_routing_nodes_L5_5000.csv
  Data simpul/node untuk jaringan rute.
- disaster_routing_edges_L5_50000.csv
  Data sisi/edge dan cost untuk jaringan rute.
- disaster_allocation_items_S5_2000.csv
  Data barang untuk persoalan pemilihan muatan.

CARA MENJALANKAN
1. Ekstrak file ZIP.
2. Buka folder Proyek_DAA_Terpisah di VS Code.
3. Pastikan Python sudah terpasang.
4. Buka Terminal di VS Code.
5. Jalankan perintah:

   python main.py

CATATAN
Semua file Python dan folder dataset harus tetap berada pada susunan
folder seperti di atas. Tidak perlu mengubah nama file CSV.
