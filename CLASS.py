class PersegiPanjang:
    def __init__(self, Panjang, Lebar):
        self.Panjang = Panjang
        self.Lebar = Lebar

    def keliling(self):
        return 2 * (self.Panjang + self.Lebar)
    
    def luas(self):
        return self.Panjang * self.Lebar
    
    def __str__(self):
        return f"Persegi Panjang, Panjang {self.Panjang} cm, dan Lebar {self.Lebar} cm"
    
try:
    Panjang_input =  int(input("Masukkan panjang (cm):"))
    Lebar_input = int(input("Masukkan Lebar (cm):"))

    pp = PersegiPanjang(Panjang_input, Lebar_input)
    print("Keliling:", pp.keliling(), "cm")
    print("Luas:", pp.luas(), "cm^2")

except ValueError:
    print("input harus berupa angka.")