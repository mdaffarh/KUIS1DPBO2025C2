# Saya Muhammad Daffa Rizmawan Harahap mengerjakan Quiz 1 dalam mata kuliah DPBO untuk keberkahanNya maka saya tidak melakukan kecurangan seperti yang telah dispesifikasikan. Aamiin.

# import class
from Individu import Individu
from Anggrek import Anggrek
from AnggrekLokal import AnggrekLokal
from AnggrekImpor import AnggrekImpor
from PedagangAnggrek import PedagangAnggrek
from ImportirAnggrek import ImportirAnggrek


# Anggrek
print("List Anggrek :")
# list untuk menyimpan object anggrek
listAnggrek = [];

# menambahkan 3 data anggrek sesuai genus yang ditentukan
listAnggrek.append(Anggrek(1, "Anggrek Cattleya Pink", "Spesies", "Merah", "Pink", "Lokal", "Cattleya"))
listAnggrek.append(Anggrek(2, "Anggrek Vanda Biru", "Hybrid", "Ungu", "Biru", "Lokal", "Vanda"))
listAnggrek.append(Anggrek(3, "Anggrek Dendrobium Kuning", "Hybrid", "Kuning", "Putih", "Impor", "Dendrobium", "Bulat"))


# print isi anggrek
for anggrek in listAnggrek:
    print(anggrek)

print("==================================================================================");
# Anggrek Lokal
print("List Anggrek Lokal:")
print("==================================================================================");
# list untuk menyimpan object anggrek lokal
listAnggrekLokal = [];

# menambahkan 2 data anggrek lokal
listAnggrekLokal.append(AnggrekLokal("Nursery Anggrek Kostrad", "Depok", "12/12/2024", "Pra-Dewasa", [listAnggrek[0]]))
listAnggrekLokal.append(AnggrekLokal("Nursery Anggrek Sukatani", "Bandung", "11/10/2024", "Dewasa", [listAnggrek[1]]))

# print isi list
for item in listAnggrekLokal:
    print(item)
    
    

print("==================================================================================");
# Anggrek Impor
print("List Anggrek Impor:")
print("==================================================================================");
# list untuk menyimpan object anggrek
listAnggrekImpor = [];

# menambahkan 2 data anggrek lokal
listAnggrekImpor.append(AnggrekImpor("Malaysia", "12/12/2024", "Pra-Dewasa", [listAnggrek[2]]))
listAnggrekImpor.append(AnggrekImpor("Singapura", "10/12/2024", "Pra-Dewasa", [listAnggrek[2]]))

# print isi list
for item in listAnggrekImpor:
    print(item)
    
print("==================================================================================");
# Individu
print("List Individu:")
print("==================================================================================");
# list untuk menyimpan object anggrek
listIndividu = [];

# menambahkan 2 data anggrek lokal
listIndividu.append(Individu("3201101001900001", "Susan Storm", "Depok"))
listIndividu.append(Individu("3201101001900002", "Tandy Bowen", "Bandung"))
listIndividu.append(Individu("3201101001900003", "Tyrone Johnson", "Bandung"))

# print isi list
for item in listIndividu:
    print(item)

print("==================================================================================");
# Pedagang Anggrek
print("List Pedagang Anggrek:")
print("==================================================================================");
# list untuk menyimpan object pedagang anggrek
listPedagangAnggrek = [];

# menambahkan 2 data pedagang anggrek lokal
listPedagangAnggrek.append(PedagangAnggrek(listIndividu[0].getNoKTP(), listIndividu[0].getNama(), listIndividu[0].getAlamat(), "2020", "Importir", [listAnggrekImpor[1]]))
listPedagangAnggrek.append(PedagangAnggrek(listIndividu[1].getNoKTP(), listIndividu[1].getNama(), listIndividu[1].getAlamat(), "2021", "Reseller",[listAnggrekLokal[0]]))

# print isi list
for item in listPedagangAnggrek:
    print(item)

print("==================================================================================");
# Importir Anggrek
print("List Importir Anggrek:")
print("==================================================================================");
# list untuk menyimpan object importir anggrek
listImportirAnggrek = [];

# menambahkan 2 data importir anggrek lokal
listImportirAnggrek.append(ImportirAnggrek(listIndividu[0].getNoKTP(), listIndividu[0].getNama(), listIndividu[0].getAlamat(), "2020", "2020/DPK/01", [listAnggrekImpor[1]]))
listImportirAnggrek.append(ImportirAnggrek(listIndividu[2].getNoKTP(), listIndividu[2].getNama(), listIndividu[2].getAlamat(), "2021", "2021/BDG/01",[listAnggrekImpor[0]]))

# print isi list
for item in listImportirAnggrek:
    print(item)
                