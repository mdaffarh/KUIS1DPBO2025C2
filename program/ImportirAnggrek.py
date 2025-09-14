# Saya Muhammad Daffa Rizmawan Harahap mengerjakan Quiz 1 dalam mata kuliah DPBO untuk keberkahanNya maka saya tidak melakukan kecurangan seperti yang telah dispesifikasikan. Aamiin.

from Individu import Individu

class ImportirAnggrek(Individu):
    # konstruktor
    def __init__(self, noKTP, nama, alamat, tahunAwalImpor, noIjinImpor, listAnggrek):
        super().__init__(noKTP, nama, alamat)
        self.tahunAwalImpor = tahunAwalImpor
        self.noIjinImpor = noIjinImpor
        self.listAnggrek = listAnggrek
        
    def __str__(self):
        # menggunakan join() untuk menggabungkan representasi string
        anggrek_info = "\n  ".join(str(anggrek) for anggrek in self.listAnggrek)
        return f"NIK: {self.noKTP}\nNama: {self.nama}\nAlamat: {self.alamat}\nTahun Awal: {self.tahunAwalImpor}\nNo Izin: {self.noIjinImpor}\nAnggrek Diimpor:\n  {anggrek_info}"
        
    # getter dan setter untuk tahunAwalImpor
    def setTahunAwalImpor(self, tahunAwalImpor):
        self.tahunAwalImpor = tahunAwalImpor
    
    def getTahunAwalImpor(self):
        return self.tahunAwalImpor
    
    # getter dan setter untuk noIjinImpor
    def setNoIjinImpor(self, noIjinImpor):
        self.noIjinImpor = noIjinImpor
    
    def getNoIjinImpor(self):
        return self.noIjinImpor
    
    # getter dan setter untuk listAnggrek
    def setListAnggrek(self, listAnggrek):
        self.listAnggrek = listAnggrek
    
    def getListAnggrek(self):
        return self.listAnggrek