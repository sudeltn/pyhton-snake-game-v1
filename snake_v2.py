import pygame
import random
import sys

# Pygame'i başlat
pygame.init()

# Sabitler
PENCERE_GENISLIK = 1500
PENCERE_YUKSEKLIK = 600
HUCRE_BOYUTU = 30
assert PENCERE_GENISLIK % HUCRE_BOYUTU == 0 and PENCERE_YUKSEKLIK % HUCRE_BOYUTU == 0, "Pencere boyutları hücre boyutuna tam bölünmeli."

# Renkler (R, G, B)
SIYAH = (0, 0, 0)
BEYAZ = (255, 255, 255)
YESIL = (50, 200, 50)        # Daha canlı yeşil
KOYU_YESIL = (0, 150, 0)      # Gölge efekti için
MAVI = (0, 100, 255)          # Baş için mavi
KIRMIZI = (255, 50, 50)       # Parlak kırmızı yem
GOZ_RENGI = (255, 255, 255)   # Göz beyazı
GOZ_BEBEGI = (0, 0, 0)        # Göz bebeği siyah

# Yönler
YUKARI = (0, -1)
ASAGI = (0, 1)
SOL = (-1, 0)
SAG = (1, 0)

class Yilan:
    def __init__(self):
        # Başlangıç uzunluğu: 5 segment (kafa + 4 gövde)
        baslangic_uzunlugu = 5
        bas_x = PENCERE_GENISLIK // 2
        bas_y = PENCERE_YUKSEKLIK // 2
        
        # Segmentleri oluştur: en sağdaki kafa (i=0), sola doğru gövde
        self.positions = [(bas_x - i * HUCRE_BOYUTU, bas_y) for i in range(baslangic_uzunlugu)]
        
        self.direction = SAG
        self.uzama_bekliyor = False


    def hareket_et(self):
        bas_x, bas_y = self.positions[0]
        yon_x, yon_y = self.direction
        yeni_bas = (bas_x + yon_x * HUCRE_BOYUTU, bas_y + yon_y * HUCRE_BOYUTU)
        self.positions.insert(0, yeni_bas)
        if not self.uzama_bekliyor:
            self.positions.pop()
        else:
            self.uzama_bekliyor = False

    def uzat(self):
        self.uzama_bekliyor = True

    def kendine_çarptı_mı(self):
        return self.positions[0] in self.positions[1:]

    def ciz(self, yuzey):
        for i, pos in enumerate(self.positions):
            # Vücut segmentleri yuvarlak köşeli dikdörtgenler
            if i == 0:
                # Baş farklı renk ve gözler
                renk = MAVI
                dikdortgen = pygame.Rect(pos[0], pos[1], HUCRE_BOYUTU, HUCRE_BOYUTU)
                pygame.draw.rect(yuzey, renk, dikdortgen, border_radius=5)
                # Gözler (başın üst kısmında iki küçük daire)
                goz1_merkez = (pos[0] + HUCRE_BOYUTU//4, pos[1] + HUCRE_BOYUTU//4)
                goz2_merkez = (pos[0] + 3*HUCRE_BOYUTU//4, pos[1] + HUCRE_BOYUTU//4)
                pygame.draw.circle(yuzey, GOZ_RENGI, goz1_merkez, HUCRE_BOYUTU//6)
                pygame.draw.circle(yuzey, GOZ_RENGI, goz2_merkez, HUCRE_BOYUTU//6)
                pygame.draw.circle(yuzey, GOZ_BEBEGI, goz1_merkez, HUCRE_BOYUTU//12)
                pygame.draw.circle(yuzey, GOZ_BEBEGI, goz2_merkez, HUCRE_BOYUTU//12)
            else:
                # Gövde segmentleri hafif ton farkı ile
                renk = YESIL if i % 2 == 0 else KOYU_YESIL
                dikdortgen = pygame.Rect(pos[0], pos[1], HUCRE_BOYUTU, HUCRE_BOYUTU)
                pygame.draw.rect(yuzey, renk, dikdortgen, border_radius=5)
            # Kenar çizgisi (daha belirgin olması için)
            pygame.draw.rect(yuzey, SIYAH, dikdortgen, 1, border_radius=5)

class Yem:
    def __init__(self):
        self.position = (0, 0)
        self.rastgele_konum()

    def rastgele_konum(self):
        max_x = PENCERE_GENISLIK // HUCRE_BOYUTU - 1
        max_y = PENCERE_YUKSEKLIK // HUCRE_BOYUTU - 1
        x = random.randint(0, max_x) * HUCRE_BOYUTU
        y = random.randint(0, max_y) * HUCRE_BOYUTU
        self.position = (x, y)

    def ciz(self, yuzey):
        dikdortgen = pygame.Rect(self.position[0], self.position[1], HUCRE_BOYUTU, HUCRE_BOYUTU)
        pygame.draw.rect(yuzey, KIRMIZI, dikdortgen, border_radius=8)
        pygame.draw.rect(yuzey, SIYAH, dikdortgen, 1, border_radius=8)

def oyun_sonu_ekrani(yuzey, skor):
    font = pygame.font.Font(None, 48)
    text = font.render(f"Oyun Bitti! Skor: {skor}", True, BEYAZ)
    text_rect = text.get_rect(center=(PENCERE_GENISLIK//2, PENCERE_YUKSEKLIK//2 - 30))
    yuzey.blit(text, text_rect)

    font_kucuk = pygame.font.Font(None, 36)
    yeniden_text = font_kucuk.render("R ile yeniden başlat, Q ile çık", True, BEYAZ)
    yeniden_rect = yeniden_text.get_rect(center=(PENCERE_GENISLIK//2, PENCERE_YUKSEKLIK//2 + 20))
    yuzey.blit(yeniden_text, yeniden_rect)

    pygame.display.flip()

    bekliyor = True
    while bekliyor:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    bekliyor = False
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

def main():
    saat = pygame.time.Clock()
    ekran = pygame.display.set_mode((PENCERE_GENISLIK, PENCERE_YUKSEKLIK))
    pygame.display.set_caption("Yılan Oyunu - Gerçekçi Yılan")

    while True:
        yilan = Yilan()
        yem = Yem()
        skor = 0
        calisiyor = True
        oyun_bitti = False

        while calisiyor:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP and yilan.direction != ASAGI:
                        yilan.direction = YUKARI
                    elif event.key == pygame.K_DOWN and yilan.direction != YUKARI:
                        yilan.direction = ASAGI
                    elif event.key == pygame.K_LEFT and yilan.direction != SAG:
                        yilan.direction = SOL
                    elif event.key == pygame.K_RIGHT and yilan.direction != SOL:
                        yilan.direction = SAG

            yilan.hareket_et()

            bas_x, bas_y = yilan.positions[0]
            if (bas_x < 0 or bas_x >= PENCERE_GENISLIK or
                bas_y < 0 or bas_y >= PENCERE_YUKSEKLIK):
                oyun_bitti = True
                calisiyor = False

            if yilan.kendine_çarptı_mı():
                oyun_bitti = True
                calisiyor = False

            if yilan.positions[0] == yem.position:
                yilan.uzat()
                skor += 1
                yem.rastgele_konum()
                while yem.position in yilan.positions:
                    yem.rastgele_konum()

            # Çizimler (arka plan çizgileri kaldırıldı)
            ekran.fill(SIYAH)
            yilan.ciz(ekran)
            yem.ciz(ekran)

            font = pygame.font.Font(None, 24)
            skor_text = font.render(f"Skor: {skor}", True, BEYAZ)
            ekran.blit(skor_text, (10, 10))

            pygame.display.flip()
            saat.tick(8)

        if oyun_bitti:
            oyun_sonu_ekrani(ekran, skor)

if __name__ == "__main__":
    main()