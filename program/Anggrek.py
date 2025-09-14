# Saya Muhammad Daffa Rizmawan Harahap mengerjakan Quiz 1 dalam mata kuliah DPBO untuk keberkahanNya maka saya tidak melakukan kecurangan seperti yang telah dispesifikasikan. Aamiin.

class Anggrek:
    # konstruktor dengan parameter
    def __init__(self, idAnggrek, nama, status, warnaUtama, warnaSekunder, asal, genus , jenisBentuk = "Standar"):
        self.idAnggrek = idAnggrek
        self.nama = nama
        self.status = status
        self.warnaUtama = warnaUtama
        self.warnaSekunder = warnaSekunder
        self.asal = asal
        self.jenisBentuk = jenisBentuk
        self.genus = genus
    
    
    def __str__(self):
        return f"ID: {self.idAnggrek} | {self.nama} ({self.genus}) - Warna: {self.warnaUtama}/{self.warnaSekunder}, Asal: {self.asal}, Bentuk: {self.jenisBentuk}, Status: {self.status}"
    
    # getter dan setter untuk idAnggrek
    def setIdAnggrek(self, idAnggrek):
        self.idAnggrek = idAnggrek
    
    def getIdAnggrek(self):
        return self.idAnggrek
    
    # getter dan setter untuk nama
    def setNama(self, nama):
        self.nama = nama
    
    def getNama(self):
        return self.nama
    
    # getter dan setter untuk status
    def setStatus(self, status):
        self.status = status
    
    def getStatus(self):
        return self.status

    # getter dan setter untuk warnaUtama
    def setWarnaUtama(self, warnaUtama):
        self.warnaUtama = warnaUtama
    
    def getWarnaUtama(self):
        return self.warnaUtama

    # getter dan setter untuk warnaSekunder
    def setWarnaSekunder(self, warnaSekunder):
        self.warnaSekunder = warnaSekunder
    
    def getWarnaSekunder(self):
        return self.warnaSekunder
    
    # getter dan setter untuk asal
    def setAsal(self, asal):
        self.asal = asal
    
    def getAsal(self):
        return self.asal
    
    # getter dan setter untuk jenisBentuk
    def setJenisBentuk(self, jenisBentuk):
        self.jenisBentuk = jenisBentuk
    
    def getJenisBentuk(self):
        return self.jenisBentuk

    # getter dan setter untuk genus
    def setGenus(self, genus):
        self.genus = genus
    
    def getGenus(self):
        return self.genus