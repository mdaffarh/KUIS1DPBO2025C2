# Saya Muhammad Daffa Rizmawan Harahap mengerjakan Quiz 1 dalam mata kuliah DPBO untuk keberkahanNya maka saya tidak melakukan kecurangan seperti yang telah dispesifikasikan. Aamiin.

class AnggrekImpor:
    # konstruktor dengan parameter
    def __init__(self, negaraAsal, tanggalPengiriman, kondisi, listAnggrekImpor):
        self.negaraAsal = negaraAsal
        self.tanggalPengiriman = tanggalPengiriman
        self.kondisi = kondisi
        self.listAnggrekImpor = listAnggrekImpor
        
    # string representation untuk memudahkan print
    def __str__(self):
        # menggunakan join untuk menggabungkan string
        anggrek_info = "\n  ".join(str(anggrek) for anggrek in self.listAnggrekImpor)
        return f"Negara: {self.negaraAsal}, Pengiriman: {self.tanggalPengiriman}, Kondisi: {self.kondisi}\n  Anggrek:\n  {anggrek_info}"
        
    # getter dan setter untuk negaraAsal
    def setNegaraAsal(self, negaraAsal):
        self.negaraAsal = negaraAsal
    
    def getNegaraAsal(self):
        return self.negaraAsal
    
    # getter dan setter untuk tanggalPengiriman
    def setTanggalPengiriman(self, tanggalPengiriman):
        self.tanggalPengiriman = tanggalPengiriman
    
    def getTanggalPengiriman(self):
        return self.tanggalPengiriman
    
    # getter dan setter untuk kondisi
    def setKondisi(self, kondisi):
        self.kondisi = kondisi
    
    def getKondisi(self):
        return self.kondisi
    
    # getter dan setter untuk listAnggrekImpor
    def setListAnggrekImpor(self, listAnggrekImpor):
        self.listAnggrekImpor = listAnggrekImpor
    
    def getListAnggrekImpor(self):
        return self.listAnggrekImpor