import pygame
import random
import sys

# Pygame'i başlat
pygame.init()

# Sabitler
PENCERE_GENISLIK = 600
PENCERE_YUKSEKLIK = 600
HUCRE_BOYUTU = 20
# Pencere boyutunun hücre boyutuna tam bölündüğünden emin ol
assert PENCERE_GENISLIK % HUCRE_BOYUTU == 0 and PENCERE_YUKSEKLIK % HUCRE_BOYUTU == 0, "Pencere boyutları hücre boyutuna tam bölünmeli."

# Renkler (R, G, B)
SIYAH = (0, 0, 0)
BEYAZ = (255, 255, 255)
YESIL = (0, 255, 0)
KIRMIZI = (255, 0, 0)
MAVI = (0, 0, 255)
GRI = (128, 128, 128)

# Yönler
YUKARI = (0, -1)
ASAGI = (0, 1)
SOL = (-1, 0)
SAG = (1, 0)

class Yilan:
    def __init__(self):
        # Ortada 1 hücre ile başla (başlangıçta sadece kafa)
        self.positions = [(PENCERE_GENISLIK // 2, PENCERE_YUKSEKLIK // 2)]
        self.direction = SAG
        self.uzama_bekliyor = False

    def hareket_et(self):
        bas_x, bas_y = self.positions[0]
        yon_x, yon_y = self.direction
        yeni_bas = (bas_x + yon_x * HUCRE_BOYUTU, bas_y + yon_y * HUCRE_BOYUTU)

        # Yeni başı ekle
        self.positions.insert(0, yeni_bas)

        # Uzamıyorsak kuyruğu sil; uzuyorsak kuyruğu tut (büyüme)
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
            # Baş farklı renkte olsun
            renk = MAVI if i == 0 else YESIL
            dikdortgen = pygame.Rect(pos[0], pos[1], HUCRE_BOYUTU, HUCRE_BOYUTU)
            pygame.draw.rect(yuzey, renk, dikdortgen)
            pygame.draw.rect(yuzey, SIYAH, dikdortgen, 1)  # kenar çizgisi

class Yem:
    def __init__(self):
        self.position = (0, 0)
        self.rastgele_konum()

    def rastgele_konum(self):
        # Izgaraya uygun rastgele konum
        max_x = PENCERE_GENISLIK // HUCRE_BOYUTU - 1
        max_y = PENCERE_YUKSEKLIK // HUCRE_BOYUTU - 1
        x = random.randint(0, max_x) * HUCRE_BOYUTU
        y = random.randint(0, max_y) * HUCRE_BOYUTU
        self.position = (x, y)

    def ciz(self, yuzey):
        dikdortgen = pygame.Rect(self.position[0], self.position[1], HUCRE_BOYUTU, HUCRE_BOYUTU)
        pygame.draw.rect(yuzey, KIRMIZI, dikdortgen)
        pygame.draw.rect(yuzey, SIYAH, dikdortgen, 1)

def izgara_ciz(yuzey):
    """İsteğe bağlı: hücreleri gösteren çizgiler"""
    for x in range(0, PENCERE_GENISLIK, HUCRE_BOYUTU):
        pygame.draw.line(yuzey, GRI, (x, 0), (x, PENCERE_YUKSEKLIK))
    for y in range(0, PENCERE_YUKSEKLIK, HUCRE_BOYUTU):
        pygame.draw.line(yuzey, GRI, (0, y), (PENCERE_GENISLIK, y))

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

    # Oyuncunun tuş basmasını bekle
    bekliyor = True
    while bekliyor:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    bekliyor = False   # yeniden başlat
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

def main():
    saat = pygame.time.Clock()
    ekran = pygame.display.set_mode((PENCERE_GENISLIK, PENCERE_YUKSEKLIK))
    pygame.display.set_caption("Yılan Oyunu")

    while True:  # Dış döngü (yeniden başlatma için)
        yilan = Yilan()
        yem = Yem()
        skor = 0
        calisiyor = True
        oyun_bitti = False

        while calisiyor:
            # --- Olayları işle ---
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

            # --- Yılanı hareket ettir ---
            yilan.hareket_et()

            # --- Çarpışma kontrolleri ---
            # Duvar çarpışması
            bas_x, bas_y = yilan.positions[0]
            if (bas_x < 0 or bas_x >= PENCERE_GENISLIK or
                bas_y < 0 or bas_y >= PENCERE_YUKSEKLIK):
                oyun_bitti = True
                calisiyor = False

            # Kendine çarpma
            if yilan.kendine_çarptı_mı():
                oyun_bitti = True
                calisiyor = False

            # Yem yeme
            if yilan.positions[0] == yem.position:
                yilan.uzat()
                skor += 1
                yem.rastgele_konum()
                # Yemin yılanın üzerinde çıkmamasını sağla
                while yem.position in yilan.positions:
                    yem.rastgele_konum()

            # --- Çizimler ---
            ekran.fill(SIYAH)
            izgara_ciz(ekran)
            yilan.ciz(ekran)
            yem.ciz(ekran)

            # Skoru göster
            font = pygame.font.Font(None, 24)
            skor_text = font.render(f"Skor: {skor}", True, BEYAZ)
            ekran.blit(skor_text, (10, 10))

            pygame.display.flip()
            saat.tick(10)  # Hız (saniyedeki kare sayısı)

        if oyun_bitti:
            oyun_sonu_ekrani(ekran, skor)

if __name__ == "__main__":
    main()