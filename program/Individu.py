# Saya Muhammad Daffa Rizmawan Harahap mengerjakan Quiz 1 dalam mata kuliah DPBO untuk keberkahanNya maka saya tidak melakukan kecurangan seperti yang telah dispesifikasikan. Aamiin.

class Individu:
    # konstruktor dengan parameter
    def __init__(self, noKTP, nama, alamat):
        self.noKTP = noKTP
        self.nama = nama
        self.alamat = alamat
    
    def __str__(self):
        return f"NIK: {self.noKTP}\nNama: {self.nama}\nAlamat: {self.alamat}"
    
    # getter dan setter untuk noKTP
    def setNoKTP(self, noKTP):
        self.noKTP = noKTP
    
    def getNoKTP(self):
        return self.noKTP
    
    # getter dan setter untuk nama
    def setNama(self, nama):
        self.nama = nama
    
    def getNama(self):
        return self.nama
    
    # getter dan setter untuk alamat
    def setAlamat(self, alamat):
        self.alamat = alamat
    
    def getAlamat(self):
        return self.alamat