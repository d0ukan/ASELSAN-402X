<p align="center"><img src="Hardware-Library/logos/DOU-02-Logo.svg" alt="DOU" width="160"></p>

# ASELSAN 402X GPS Modülü · AselGate APRS iGate

**Türkçe** · [English](README.en.md)

<p align="center"><img src="images/board-front.png" alt="ASELSAN 4021 telsizi için GPS ve APRS iGate kartı, 3D görünüm" width="800"></p>

**Kod:** `ASELGATE_4021` · **Sürüm:** R05 · **Tasarım:** TA2DOU - Dogu

## Bu kart ne yapar?

**ASELSAN 4021** VHF telsizin DB15 soketine takılan bir ek karttır. İki işi var:

- **Telsize konum verir:** GPS'ten aldığı konumu telsize gönderir.
- **Telsizi internete bağlar:** Telsizden gelen veriyi Wi-Fi üzerinden APRS ağına (APRS-IS) aktarır. Buna iGate denir.

Kart beslemesini telsizden alır, ayrı adaptör gerekmez.

> **Durum:** R05 tasarımı ve üretim dosyaları hazır. Kart henüz üretilip denenmedi. ESP32 yazılımı bu repoda yok.
>
> **R03 sürümünü üretmeyin.** GPS modülü soketinin (J4) bacak sırası ters.

## Hangi telsizlerle çalışır?

| Telsiz | Durum |
| :--- | :--- |
| ASELSAN 4021 | Kart bu model için tasarlandı |
| ASELSAN 4025 | Bakım kılavuzu ve soket tablosu 4021 ile ortak, henüz denenmedi |
| Diğer 402X modelleri | Takmadan önce soket bacaklarını aşağıdaki tabloyla karşılaştırın |

*Bu bağımsız bir amatör telsiz projesidir. ASELSAN ile bağlantısı veya ASELSAN'ın onayı yoktur. ASELSAN markası sahibine aittir.*

## Görseller

Bunlar R05'in bilgisayar çizimleridir, gerçek kart fotoğrafı değildir.

| Üst | Alt |
| :---: | :---: |
| <img src="images/board-top.png" alt="Kartın üst yüzü" width="420"> | <img src="images/board-bottom.png" alt="Kartın alt yüzü" width="420"> |

<p align="center"><img src="images/board-usb-side.png" alt="Kartın USB-C tarafından görünüşü" width="640"></p>

<details>
<summary><b>Şema sayfaları</b> (açmak için tıklayın)</summary>

Şemanın tamamı: [PDF](Manufacturing/R05/ASELGATE_4021-R05_SCH.pdf)

**Besleme**
<img src="images/schematic-power.png" alt="Besleme sayfası">

**RS232 ve modül soketleri**
<img src="images/schematic-rs232-modules.png" alt="RS232 ve modül sayfası">

**ESP32**
<img src="images/schematic-esp32.png" alt="ESP32 sayfası">

**GPS**
<img src="images/schematic-gnss.png" alt="GPS sayfası">

</details>

## Nasıl çalışır?

```mermaid
flowchart LR
    T["Telsiz<br/>DB15 soketi"] -->|"13,2 V besleme"| B["Koruma ve<br/>3,3 V regülatör"]
    B --> E["ESP32-C3"]
    G["GPS"] -->|"konum"| E
    E <-->|"veri"| R["RS232 çevirici"]
    R <--> T
    E -->|"Wi-Fi"| A["APRS-IS<br/>(internet)"]
```

## Telsiz bağlantısı (DB15)

Karttaki konnektör erkek, telsizdeki dişidir. Uzatma kablosu kullanacaksanız **15 bacaklı, 2 sıralı, düz (1:1)** kablo alın. VGA kablosu uymaz.

| Bacak | Telsizdeki sinyal | Kartta ne işe yarar? |
| :---: | :--- | :--- |
| 1 | Toprak | GND |
| 2 | 13,2 V çıkış (en fazla 1 A) | Kartın beslemesi |
| 7 | RS232 veri çıkışı | Telsizden ESP32'ye |
| 15 | RS232 veri girişi | GPS konumu telsize |

Diğer bacaklar boştur.

## Kartın özellikleri

| Özellik | Değer |
| :--- | :--- |
| Boyut | 84,75 × 57,10 mm, 2 katman, 1,6 mm |
| Besleme | Telsizden 11–15 V; kendini sıfırlayan sigorta, ters bağlantı ve ani gerilim koruması |
| İşlemci | ESP32-C3-MINI-1 (Wi-Fi), USB-C ile programlanır |
| GPS | ATGM336H, harici aktif anten (u.FL) |
| Ek bağlantı | İkinci RS232 çıkışı (J5: TX, RX, GND) |
| Işıklar | PWR (besleme), GPS (konum verisi), RADIO (telsiz verisi) |

## Hazır modül kullanmak isterseniz

ESP32 ve GPS kartın üstünde takılı gelir. İsterseniz bunların yerine soketlere hazır modül takabilirsiniz. **Modülü takmadan önce** şu parçaları sökün:

| Takılacak modül | Sökülecek parçalar |
| :--- | :--- |
| ESP32-C3 SuperMini (J2/J3) | R25, R26, R27, R28, R29, R30, R31 |
| GY-NEO6MV2 GPS (J4) | FB1, R32, R33 |

Modülün bacak sırası karttaki yazılarla aynı olmalıdır.

## Üretim ve ilk çalıştırma

1. Üretim dosyaları [`Manufacturing/R05`](Manufacturing/R05) klasöründe: Gerber, BOM (malzeme listesi) ve PnP (parça konumları).
2. Dizgiyi firma yapacaksa siparişten önce yerleşim önizlemesinde parçaların yönünü kontrol edin.
3. GPS anteni, anten kablosu ve hazır modüller ayrıca alınır.
4. Kartı takmadan önce telsiz soketinin 1, 2, 7 ve 15 numaralı bacaklarını ölçerek doğrulayın.
5. İlk çalıştırmada, modül takmadan önce 3,3 V hattını ölçün.

> **Dikkat:** SuperMini modül takılıyken ve telsiz açıkken modülün USB'sini takmayın. Önce telsizi kapatın. Kartın kendi USB-C girişinde bu sorun yoktur.

## Klasörler

| Klasör / dosya | İçinde ne var? |
| :--- | :--- |
| [`Manufacturing/`](Manufacturing) | Üretim dosyaları, güncel olan `R05` |
| [`Hardware/`](Hardware) | KiCad 10 projesi: şema ve kart |
| [`Hardware-Library/`](Hardware-Library) | Logolar, şablonlar, parça kataloğu |
| [`Project-README.md`](Project-README.md) | Ayrıntılı istekler ve kararlar (İngilizce) |
| [`REVISION-HISTORY.md`](REVISION-HISTORY.md) | Sürümlerde neler değişti (İngilizce) |

Daha fazla teknik ayrıntı için [İngilizce sayfaya](README.en.md) bakın.

## Lisans

Copyright TA2DOU - Dogu 2026. Lisans: **CERN-OHL-S v2** ([LICENSE](LICENSE)).

Tasarımı kullanabilir, değiştirebilir, üretebilir ve paylaşabilirsiniz. Şartlar: telif ve lisans notlarını koruyun, dağıttığınız değiştirilmiş tasarımın dosyalarını da aynı lisansla paylaşın. Tasarım garantisiz sunulur. Bağlayıcı olan lisansın kendi metnidir.

SPDX-License-Identifier: CERN-OHL-S-2.0
