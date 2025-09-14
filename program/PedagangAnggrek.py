# Saya Muhammad Daffa Rizmawan Harahap mengerjakan Quiz 1 dalam mata kuliah DPBO untuk keberkahanNya maka saya tidak melakukan kecurangan seperti yang telah dispesifikasikan. Aamiin.

from Individu import Individu

class PedagangAnggrek(Individu):
    # konstruktor
    def __init__(self, noKTP, nama, alamat, tahunAwalDagang, jenis, listAnggrek):
        super().__init__(noKTP, nama, alamat)
        self.tahunAwalDagang = tahunAwalDagang
        self.jenis = jenis
        self.listAnggrek = listAnggrek
    
    def __str__(self):
        # menggunakan join() untuk menggabungkan representasi string
        anggrek_info = "\n  ".join(str(anggrek) for anggrek in self.listAnggrek)
        return f"NIK: {self.noKTP}\nNama: {self.nama}\nAlamat: {self.alamat}\nTahun Berdiri: {self.tahunAwalDagang}\nJenis: {self.jenis}\nAnggrek Dijual:\n  {anggrek_info}"

    # getter dan setter untuk tahunAwalDagang
    def setTahunAwalDagang(self, tahunAwalDagang):
        self.tahunAwalDagang = tahunAwalDagang
    
    def getTahunAwalDagang(self):
        return self.tahunAwalDagang
    
    # getter dan setter untuk jenis
    def setJenis(self, jenis):
        self.jenis = jenis
    
    def getJenis(self):
        return self.jenis
    
    # getter dan setter untuk listAnggrek
    def setListAnggrek(self, listAnggrek):
        self.listAnggrek = listAnggrek
    
    def getListAnggrek(self):
        return self.listAnggrek