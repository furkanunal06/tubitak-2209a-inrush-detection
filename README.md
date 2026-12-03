# STM32 Tabanlı Trafo Inrush Akımının 2. Harmonik Analizi ile Tespiti

Bu depo, TÜBİTAK 2209-A projesi kapsamındaki simülasyon kodlarını, STM32 gömülü yazılım dosyalarını ve literatür notlarını barındırmaktadır.

## Araştırma sorusu ve başarı ölçütü

## Araştırma Sorusu
Klasik silisli sac çekirdekli ve akım trafosu (CT) doymasına girmeyen laboratuvar ölçekli tek fazlı bir transformatörde oluşan demeraj (inrush) ve kısa devre arıza akımları, düşük maliyetli STM32 mikrodenetleyicisi üzerinde çalışan 2. harmonik ($I_2/I_1$) tabanlı FFT algoritması ile bir şebeke çevrimi (20 ms) içinde hangi doğruluk oranıyla ayırt edilebilir?

## Başarı Hedefi ve Kapsam
- **Hedef:** Bağımsız 200 sinyallik test kümesinde en az **%90 doğruluk** (kaçırılan arıza / Yanlış Negatif ve gereksiz açma / Yanlış Pozitif oranları 2×2 karmaşıklık matrisi ile ayrı raporlanacaktır).
- **Kapsam Sınırı:** Klasik silisli sac çekirdekli laboratuvar ölçekli tek fazlı transformatör (modern düşük kayıplı çekirdekler ve CT doyması kapsam dışıdır).
