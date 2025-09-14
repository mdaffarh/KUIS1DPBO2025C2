# Saya Muhammad Daffa Rizmawan Harahap mengerjakan Quiz 1 dalam mata kuliah DPBO untuk keberkahanNya maka saya tidak melakukan kecurangan seperti yang telah dispesifikasikan. Aamiin.

class AnggrekLokal:
    # konstruktor dengan parameter
    def __init__(self, namaNursery, kotaNursery, tanggalPanen, kondisi, listAnggrekLokal):
        self.namaNursery = namaNursery
        self.kotaNursery = kotaNursery
        self.tanggalPanen = tanggalPanen
        self.kondisi = kondisi
        self.listAnggrekLokal = listAnggrekLokal
    
    # string representation untuk memudahkan print
    def __str__(self):
        # menggunakan join untuk menggabungkan string
        anggrek_info = "\n  ".join(str(anggrek) for anggrek in self.listAnggrekLokal)
        return f"Nursery: {self.namaNursery}, Kota: {self.kotaNursery}, Panen: {self.tanggalPanen}, Kondisi: {self.kondisi}\n  Anggrek:\n  {anggrek_info}"
        
    # getter dan setter untuk namaNursery
    def setNamaNursery(self, namaNursery):
        self.namaNursery = namaNursery
    
    def getNamaNursery(self):
        return self.namaNursery
    
    # getter dan setter untuk kotaNursery
    def setKotaNursery(self, kotaNursery):
        self.kotaNursery = kotaNursery
    
    def getKotaNursery(self):
        return self.kotaNursery
    
    # getter dan setter untuk tanggalPanen
    def setTanggalPanen(self, tanggalPanen):
        self.tanggalPanen = tanggalPanen
    
    def getTanggalPanen(self):
        return self.tanggalPanen
    
    # getter dan setter untuk kondisi
    def setKondisi(self, kondisi):
        self.kondisi = kondisi
    
    def getKondisi(self):
        return self.kondisi
    
    # getter dan setter untuk listAnggrekLokalLokal
    def setListAnggrekLokal(self, listAnggrekLokal):
        self.listAnggrekLokal = listAnggrekLokal
    
    def getListAnggrekLokal(self):
        return self.listAnggrekLokal