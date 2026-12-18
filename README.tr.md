<div align="center">

# Claude Code Atlas

**Bu proje hangi plugin, skill ve MCP sunucularını kurmalı, hangilerini atlamalı?**

Claude Code eklentileri için kanıta dayalı bir katalog. Her girişin bir kararı, maliyeti ve kaynağı var. Yanında bir karar çerçevesi, sık yapılan projeler için başlangıç setleri ve bunların hepsini senin yerine uygulayan bir plugin geliyor.

[English](README.md)

</div>

---

## Neden var?

Binlerce skill ve MCP sunucusu var ve listelerin çoğu bunları yıldız sayısına göre sıralıyor. Oysa yıldız ilgiyi ölçer, projeye uygunluğu ölçmez. Yanlış araçları kurmanın bedeli her turda ödenir: bağlamı dolduran araç tanımları, her çağrıda çalışan hook'lar, aynı iş için çakışan iki kural seti, sana sormadan değiştirilen dosyalar.

Atlas daha dar bir soruya cevap veriyor: **önündeki proje için hangi araç maliyetine değer?**

- **Her girişin bir kararı var:** `core`, `recommended`, `situational`, `cherry-pick`, `avoid`. Kararı tetikleyen koşul da yazılı.
- **Her maliyet görünür:** bağlam maliyeti, neye yazdığı, ücretli olup olmadığı, kendi bilgisayarını ya da GPU gerektirip gerektirmediği.
- **Her iddianın kaynağı var:** repo, üreticinin dokümanları ve varsa bağımsız testler.
- **Çakışmalar açıkça yazılı:** bir projede tek tasarım sistemi, tek video motoru, tek metodoloji paketi.

## Hızlı başlangıç

### Claude seçsin (önerilen)

```text
/plugin marketplace add NeGitNeGel/claude-code-atlas
/plugin install stack-atlas@claude-code-atlas
/stack-atlas:bootstrap
```

`bootstrap` önce projeni okur ve en yakın başlangıç setinden yola çıkar. Katalogdan daha yeni bir araç var mı diye internette arar ve her adayı puanlar. Ardından her aracın maliyetini gösteren bir plan sunar, yalnızca senin onayladıklarını kurar ve kararları `ATLAS.md` dosyasına kaydeder. Sonradan `/stack-atlas:audit` neyin kaldırılması gerektiğini bulur.

### Ya da kendin seç

- [Başlangıç setleri](docs/starter-kits.md): web uygulaması, tanıtım sayfası, mobil (Expo), Godot, Unity, Unreal ve tarayıcı oyunu, kısa video, tanıtım videosu, Shopify mağazası, veri analizi, otomasyon, mevcut kod tabanı.
- [Kategoriler](README.md#or-browse-by-category): 21 kategori, 116 araç.

## Kanıtlar ne diyor?

- **Token tasarrufu vaat eden araçlar çoğu zaman söz verdiklerinden az kazandırıyor.** Bağımsız bir test RTK'yı düşük eforda **%7,6 daha pahalı** buldu. Ponytail maliyeti **%10,3** azalttı, iddia %20'ydi. Caveman yazıyı kısaltıyor ama her turda girdiye yaklaşık 1–1,5 bin token ekliyor.
- **Tasarım skill'leri birbiriyle çakışıyor.** Impeccable, Hallmark, taste-skill ve unslop-anything aynı işi farklı kurallarla yapıyor. Birini kur.
- **Üreticiler artık kendi araçlarını çıkarıyor.** Epic (Unreal), Shopify, Expo, GreenSock, HeyGen, Remotion ve ElevenLabs resmi entegrasyonlar sunuyor. Topluluk kopyaları yerine bunları tercih et.
- **Şablonlar eklenti değildir.** Claude Code Game Studios ve godogen sıfırdan proje kurar. Mevcut bir projeye eklemek onu bozar.
- **Bazı popüler araçlar senin çalıştığın yerde çalışmaz.** Ponytail bulut oturumlarında çalışmıyor. TRELLIS.2 24 GB'lık NVIDIA ekran kartı istiyor. Oyun motoru MCP'leri editörün senin bilgisayarında açık olmasını gerektiriyor.

## Kararlar nasıl veriliyor?

Her araç önce dört kapıdan geçer: uygunluk, meşruiyet, kaynağın okunabilirliği ve tekrar olmaması. Sonra altı ölçütte 0–2 arası puan alır: **fayda, bağlam maliyeti, dosya etkisi, bozma riski, güven, gereksinimler**.

- 10–12 puan: kurulur.
- 7–9 puan: projenin ana işini yapıyorsa kurulur.
- 4–6 puan: önce sana sorulur.
- 0–3 puan: kurulmaz.

Ücretli, ayarlara veya hook'lara yazan ya da senin bilgisayarını gerektiren her araç için önce mutlaka sorulur. Ayrıntılar: [docs/decision-framework.md](docs/decision-framework.md) (İngilizce).

## Katkı

Kanıtla desteklenmiş düzeltmeler en değerli katkıdır. Bkz. [CONTRIBUTING.md](CONTRIBUTING.md).

İlk katkın mı? Adım adım anlatılmış küçük işler için [good first issue](https://github.com/NeGitNeGel/claude-code-atlas/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) listesine bak.

## Uyarı

Bağımsız bir projedir; Anthropic ya da listelenen üreticilerle bağlantısı yoktur. Bir güvenlik denetimi değildir: kurduğun aracı önce oku. Yıldız sayıları tarihli anlık değerlerdir.

## Lisans

[MIT](LICENSE)
