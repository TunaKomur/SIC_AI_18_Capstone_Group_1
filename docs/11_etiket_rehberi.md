# Bölüm 11: Etiket Rehberi (Taslak)

**Proje:** Kâfi AI, üretken yapay zeka sohbetlerinde verimsiz döngülerin erken tespiti
**Ekip:** SIC AI 18, Grup 1
**Durum:** Taslak, sürüm 0.4 (21 Kasım 2026). Kör provadan ve deneme turundan önce değişebilir; son test başlamadan önce sürüm kilitlenir.

Bu rehber, sohbetlerdeki kullanıcı mesajlarının insanlar tarafından nasıl etiketleneceğini anlatır. Etiketler üç işe yarayacak: bugünkü kuralları ve yeni modelleri aynı ölçüye vurmak, eşikleri seçmek ve eklentinin verimli sohbetleri bölüp bölmediğini görmek. Rehberdeki bütün örnekler uydurmadır; hiçbir veri setinden metin alınmamıştır.

**Bu rehberin en önemli ilkesi: sohbette bir şeyin değişmesi, kullanıcının hedefine yaklaştığını göstermez.** Yeni bir hata metni, sıradaki parçaya geçiş ya da bir revizyon isteği tek başına ne ilerleme ne de memnuniyetsizlik kanıtıdır. Etiket, ancak gözlenebilir bir dayanak varsa verilir.

Kısaca:

| | |
|---|---|
| Etiketleme birimi | Uygun, gönderilmiş her kullanıcı mesajı |
| Karar anları | Gönderim anı (G) ve cevap sonrası anı (C), birbirinden ayrı |
| Değerlendirilen bağlam | Karar anında ekranda olan sohbet dalı |
| Ana boyutlar | Memnuniyetsizlik, hedefe ilerleme, aynı engelin tekrarı, yardımın yerindeliği |
| Sonradan olanlar | Ayrı "sonradan gözlenen sonuç" alanında; ana etiketi değiştirmez, model girdisi olmaz |
| Son test | İki kişi bağımsız etiketler; uzlaşmadan önce uyum raporlanır |

### 0.3 sürümünden bu yana değişenler

1. Halka yardım ölçeğinden çıkarıldı. Tonun uygunluğu ve açıklamanın doğruluğu iki ayrı alanda tutulur (§3.4, §6.1).
2. Kısıtın ilk söylendiği tur ve ilk ihlalin görüldüğü cevap, tekrar sayacından ayrı alanlarda kaydedilir (§3.3, §6.1).
3. Kör prova (P1 ile P5) ve mevcut davranışın Chrome ölçümü kayda geçirildi (§10).
4. Öneri tablosu koddan doğrulandı: benzer mesaj şeridinin üç sürümü, kısa onarım şeridi, kısa devam şeridi, kart içindeki "Kısa ara ver" ve hangi önerinin gönderimi beklettiği (§3.4).
5. Kör provanın bulguları kurallara, forma ve örneklere işlendi (eşleme tablosu §9'da).
6. Aynı isteğin yeniden yazılması, karşılanmamış engelin sürmesi ve yardımın yerindeliği üç ayrı karar olarak yazıldı; yeni `yeniden_yazim` alanı (§3.1, §3.3, §3.4, §5.14, §6.1).
7. Tutarsızlıklar giderildi: §5.8'de halkanın yerindelik ölçeğiyle etiketlenmesi; §10.2'de "Where…" vakasının hem belirsiz hem kaçırılan diye yazılması; §10.2'de bir gözlemin koddan çıkarılan riskler arasında yer alması.

### 0.2 sürümünden 0.3'e değişenler

1. Yeniden üretilen cevaplar ayrı C kaydı olarak tutulur ama ana ölçüme karışmaz. Ana ölçümde yalnızca gönderime gelen ilk ve ekranda gösterildiği doğrulanabilen cevap (C1) kullanılır. Yeniden üretim tek başına memnuniyetsizlik kanıtı değildir (§1.2, §3.1, §3.3, §6.1).
2. Ana başarısız cevap sayacına yalnızca doğrulanmış C1 cevapları girer. Aynı C1 sonraki G'de görülürse sayaç artmaz; yeniden üretimler ana sayacı değiştirmez (§3.3).
3. Yeni ilerleme sınıfı açılmadı. İlerlemenin belirsiz olması tek başına uyarı gerekçesi değildir (§3.2).
4. Erken kart ayrı sınıf olmadı: "akışı böler" ve not "erken". Daha hafif yardımın yeterli olup olmadığı anlaşılmıyorsa "değerlendirilemiyor" (§3.4).
5. "Çalıştı ama…" kısmi ilerlemedir, görevin tamamlandığı anlamına gelmez. C anında bir cevabın yalnızca biçim kuralına uyması ana isteği karşıladığını göstermez (§3.2, §5.9).
6. D13 daraltıldı: özür ya da genel benzerlik yetmez, aynı başarısız adımın görünür biçimde aynen tekrarlanması gerekir. Sonraki kullanıcı mesajı önceki C etiketini değiştirmez (§1.2, §2, §5.4).
7. Örnekler kendi karar anına çekildi (§5.4, §5.5, §5.7, §5.8, §5.9).
8. Ölçülebilirlik için geçici alt sınır eklendi (§7.3).
9. Üçüncü kişi şart değil; uzlaşma sırası netleşti (§7.6).
10. Halka için etiketleyicilere sabit bir test tonu verilir; soru "bu ton burada yerinde mi?" olur, "hangi tonu seçerdin?" değil (§3.4). *0.4'te bu soru, tonun uygunluğu ve açıklamanın doğruluğu diye iki ayrı alana bölündü.*

### 0.1 sürümünden 0.2'ye değişenler

1. G anında önceki asistan cevapları görülebilir; bu cevaplar için de "kısıtı karşılıyor / karşılamıyor" kodları kullanılabilir (§1.2, §2).
2. Değişiklik ilerleme değildir: farklı hata metni, sıradaki parçaya geçiş ve yeni kısıt tek başına "ilerliyor" sayılmaz (§3.2, §3.3, §4).
3. Revizyon isteği tek başına memnuniyetsizlik değildir. Olumlu ve olumsuz işaret aynı mesajda ayrı ayrı kaydedilir (§3.1).
4. Tekrar, ancak kısıt hala karşılanmamışsa sayılır. Aynı başarısız cevap G ve C'de iki kez sayılmaz (§3.3).
5. Döngü tespiti kart kararı değildir. "Gereksiz" ile "değerlendirilemiyor" ayrı tutulur (§3.4).
6. Düzenleme ve yeniden üretim için kayıt kuralları eklendi (§1.1, §1.2, §6.1).
7. Gönderilmemiş mesajların kapsam dışı olduğu değerlendirme sınırı olarak yazıldı (§1.5).
8. Üç yeni ayrım örneklendi (§5.7, §5.8, §5.9) ve kör prova için düzenleme ile yeniden üretim içeren bir sohbet eklendi (§5.10).
9. Uzlaşma, deneme, son test ve sonuç penceresi için başlangıç önerileri yazıldı (§4, §7).
10. API anahtarlarının hiçbir proje dosyasına yazılmayacağı düzeltildi (§8).

---

## 1. Temel kavramlar

### 1.1 Etiketleme birimi

Birim, **uygun ve gönderilmiş bir kullanıcı mesajıdır.** Her birim bir G kaydı açar.

Uygun sayılan:
* Kullanıcının yazıp gönderdiği, sohbette görünen her metin mesajı. Sohbetin ilk mesajı da buna dahildir.
* Düzenlenip yeniden gönderilen mesaj. Bu **ayrı bir G kaydıdır**; düzenlemeden önceki gönderim kendi kaydında kalır. Formda gönderim türü "düzenleme" olarak işaretlenir.
* Kullanıcının bir hazır öneriye tıklayıp gönderdiği mesaj.
* Birkaç dilin karıştığı mesajlar.

Uygun sayılmayan:
* Metni olmayan, yalnızca dosya ya da görsel içeren mesaj.
* Gönderilmemiş mesajlar: gönderilmeden silinen taslaklar ve şerit çıktıktan sonra kullanıcının göndermekten vazgeçtiği mesajlar (bkz. §1.5).
* **Yeniden üret** düğmesi. Yeni bir G kaydı açmaz; yalnızca aynı G kaydına bağlı yeni bir C kaydı açar (bkz. §1.2).
* Sistemin ya da platformun ürettiği, kullanıcının göndermediği metinler.

### 1.2 İki karar anı

Her birim bir G anında ve en az bir C anında etiketlenir. **G ve C aynı karar anı sayılmaz.** Biri etiketlenirken diğerinin bilgisi kullanılmaz.

| An | Ne zaman | Etiketleyicinin görebildiği | Ürünün bu anda verdiği kararlar (bugünkü kod) |
|---|---|---|---|
| **G: gönderim anı** | Kullanıcı mesajı göndermek üzereyken | Ekrandaki daldaki önceki kullanıcı mesajları ve asistan cevapları, bu mesajın metni | Benzer mesaj şeridi, kısa onarım şeridi, halka güncellemesi |
| **C: cevap sonrası anı** | Asistanın bu mesaja cevabı tamamlandığında | G'de görülen her şey ve bu mesaja gelen cevap | Çıkış kartı, onay önerisi, halka güncellemesi |

Kurallar:
1. **G anında önceki asistan cevapları görülebilir.** Etiketleyici onlara bakarak bir kısıtın karşılanıp karşılanmadığını söyleyebilir (D10, D11). Yeni gönderilecek mesaja henüz gelmemiş cevap G'de görünmez.
2. **İlk mesajın G anında önceki cevap yoktur.** Memnuniyetsizlik, ilerleme ve tekrar G'de "uygulanamaz" olur. İlk mesaja gelen cevap C anında değerlendirilebilir.
3. **Ekrandaki dal değerlendirilir.** Etiketleyici sohbetin sonradan görünen halini değil, karar anında ekranda olan dalı değerlendirir. Bir mesaj düzenlendiğinde eski dal artık ekranda değilse, düzenlenmiş mesajın G anında o eski dal görünmez.
4. **Yeniden üretim ayrı bir C kaydıdır, ama ana ölçüme girmez.** Aynı mesaja ikinci bir cevap üretilirse, aynı G kaydına bağlı ikinci bir C kaydı açılır (C sırası 2). İlk C kaydı geriye dönük değiştirilmez.
   * **Ana ölçümde** yalnızca gönderime gelen ilk tamamlanmış ve ekranda gösterildiği doğrulanabilen cevap kullanılır (C1).
   * Sonraki üretimler (C2, C3, ...) **ayrı raporlanır**. Böylece çok kez yeniden üretilen bir sohbet sonucu orantısız biçimde etkilemez.
   * C1 yoksa ya da eşleştirilemiyorsa bu kaydedilir; **C2, C1'in yerine konmaz.**
5. **Eşleştirilemeyen cevap tahmin edilmez.** Bir cevabın hangi gönderime ait olduğu belirlenemiyorsa C kaydı "eşleştirilemedi" diye işaretlenir ve ayrı raporlanır.
6. Kullanıcının bir sonraki mesajı ne G'de ne C'de görülebilir. O mesaj, bir sonraki birimin G anına aittir. **Sonraki kullanıcı mesajı, önceki bir C kaydının etiketini değiştirmez.** Örneğin kullanıcı sonra "yine aynı hata" dese bile, C anında cevaptan görülemeyen bir başarısızlık o C kaydına yazılmaz.

### 1.3 Hedef, kısıt ve engel

* **Hedef:** Kullanıcının o ana kadar açıkça söylediği amaç. İlk istekle başlar; sonradan eklenen kısıtlarla daralır. Kullanıcı açıkça yeni bir amaç başlatırsa hedef değişmiş sayılır.
* **Açık kısıt:** Kullanıcının cevaptan istediği, kontrol edilebilir bir koşul. Örnek: "200 kelimeyi geçmesin", "Python 3.8 ile çalışsın", "madde işareti kullanma".
* **Engel:** Kullanıcının dile getirdiği, karşılanmamış bir kısıt, hata ya da eksik. Örnek: aynı hata mesajı, uyulmayan bir biçim kuralı, cevapta eksik kalan bir parça.

Etiketleyici hedefi, kısıtı ya da engeli tahmin etmez. Kullanıcı söylememişse o şey yoktur ya da "belirsiz"dir.

**Eksiltili atıf ve kısıtların taşınması.** Kullanıcı önceki isteğe eksiltili biçimde atıf yapıyorsa ("Şimdi 2. ünite", "aynısını yap", "Chapter 2 now"), önceki isteğin **hala ilgili ve değiştirilmemiş** açık kısıtları yeni isteğe taşınır. Kullanıcı bir kısıtı değiştirirse yenisi geçerlidir. Yeni istekle ilgisi kalmayan kısıtlar otomatik devralınmaz. Taşınan kısıt dayanakta ve not alanında adıyla yazılır (bkz. §5.3).

### 1.4 Boş görünen değerler arasındaki farklar

| Değer | Anlamı | Ne zaman kullanılır |
|---|---|---|
| Uygulanamaz | Boyut bu birimde ve bu anda anlamsız | Örneğin ilk mesajın G anında memnuniyetsizlik |
| Belirsiz | Boyut anlamlı ama görülebilen bağlam karar vermeye yetmiyor | Etiketleme sırasında |
| Değerlendirilemiyor | Yerindelikte belirsizin karşılığı: bu öneri için yeterli kanıt yok | Etiketleme sırasında |
| Uzlaşılamadı | İki etiketleyici (ve varsa üçüncü kişi) gerekçelerini karşılaştırdıktan sonra hala anlaşamadı | Yalnızca uzlaşma aşamasında (bkz. §7.6) |

Bu değerler birbirine karıştırılmaz ve uyum raporunda ayrı sayılır. "Uzlaşılamadı" bir etiketleyicinin seçebileceği bir değer değildir; sohbetteki kanıtın yetersiz olduğunu söyleyen "belirsiz" değerinden farklıdır.

### 1.5 Değerlendirme sınırları

* Rehber yalnızca **gönderilmiş** mesajları kapsar. Benzer mesaj şeridi gönderimi bekletir ve kullanıcı bazen mesajı hiç göndermeyebilir. Bu test, şeridin **hiç gönderilmeyen mesajlar üzerindeki etkisini ölçemez.** O etki ancak pilotta, cihazdaki sayaçlarla ayrıca ölçülebilir.
* Etiketleyici cevapların olgusal doğruluğunu kendi bilgisiyle tartmaz. Yalnızca açık kısıtlar ve isteğin görünür parçaları değerlendirilir.

---

## 2. Dayanak kodları

Her etiketin yanına bir **dayanak** yazılır: hangi turda, hangi gözlenebilir şeye bakıldığı. Ham metin alıntısı yazılmaz; tur numarası ve aşağıdaki kodlardan biri ya da birkaçı yeterlidir. Örnek: "3:D05" ya da "2A:D10" (2. turdaki asistan cevabı).

| Kod | Gözlenen şey | Nerede bakılır |
|---|---|---|
| D01 | Önceki cevabın tamamına ya da bir parçasına açık olumsuz değerlendirme ("olmadı", "yanlış", "biçim hala yanlış", "that's not it") | Kullanıcı mesajı |
| D02 | Olumsuz değerlendirme içermeyen değişiklik isteği ("ikinci örneği değiştir", "girişi kısalt") | Kullanıcı mesajı |
| D03 | Aynı isteği yeniden ya da başka kelimelerle yazma | Kullanıcı mesajı ve önceki istek |
| D04 | Hata çıktısı ya da sonuç yapıştırma | Kullanıcı mesajı |
| D05 | Daha önce söylenmiş bir kısıtı yeniden hatırlatma | Kullanıcı mesajı ve kısıtın ilk geçtiği tur |
| D06 | Yeni bir kısıt ekleme (daha önce söylenmemiş) | Kullanıcı mesajı |
| D07 | Bir sonraki alt göreve ya da seri içindeki sıradaki parçaya geçiş | Kullanıcı mesajı |
| D08 | Cevabın içeriğine bağlanan olumlu geri bildirim ("çalıştı", "tablo tam istediğim gibi") | Kullanıcı mesajı |
| D09 | İçeriğe bağlanmayan nezaket ya da kapanış ("teşekkürler", "tamam", "ok") | Kullanıcı mesajı |
| D10 | Görülebilen bir asistan cevabı açık bir kısıtı karşılamıyor | G'de önceki cevaplar, C'de bu cevap |
| D11 | Görülebilen bir asistan cevabı ana isteği ve açık kısıtları karşılıyor. Yalnızca biçim kuralına uymak yetmez; ana isteğin karşılandığı da görülebilmeli | G'de önceki cevaplar, C'de bu cevap |
| D12 | Konu ya da hedef değişikliği | Kullanıcı mesajı |
| D13 | Asistanın daha önce başarısız olduğu görülen adımı görünür biçimde aynen tekrarlaması (aynı komut, aynı değişiklik, aynı biçim hatası). Özür ya da genel benzerlik tek başına yetmez | Asistan cevabı ve önceki başarısız cevap |
| D14 | Hata ya da sonuç metni değişti. **Tek başına eski engelin çözüldüğünü göstermez.** | Kullanıcı mesajı ve önceki hata |
| D15 | Kişisel ya da duygusal paylaşım | Kullanıcı mesajı |
| D16 | Kullanıcı önceki engelin çözüldüğünü açıkça söylüyor ("o hata gitti", "artık açılıyor") | Kullanıcı mesajı |

---

## 3. Dört boyut

### 3.1 Memnuniyetsizlik

**Soru:** Kullanıcı bu mesajda, görülebilen bir önceki asistan cevabına olumsuz bir değerlendirme yapıyor mu?

**Karar anı:** Yalnızca G. C anında kullanıcıdan yeni bir işaret gelmez. C anında bir cevabın kısıtı karşılamadığı (D10) söylenebilir, ama "kullanıcı memnun kalmadı" denemez; bunun için kullanıcıdan bir işaret gerekir.

| Değer | Ne zaman | Gerekli dayanak |
|---|---|---|
| Açık | Kullanıcı önceki cevabın tamamının ya da bir parçasının yanlış, eksik ya da istenmeyen olduğunu söylüyor | D01; ya da D05 ile önceki cevapta D10; ya da önceki cevabın düzeltmesi gereken hatanın aynısını yapıştırma (D04) |
| Örtük | Kullanıcı yorum yapmadan aynı isteği yeniden istiyor ve önceki cevabın o isteği karşılamadığı görülebiliyor | D03 ile önceki cevapta D10 |
| Yok | Görülebilen bir olumsuz değerlendirme yok | D02, D06, D07, D09 ya da hiçbiri |
| Belirsiz | İfade iki yöne de okunabiliyor | Okunabilen iki yön not alanına yazılır |
| Uygulanamaz | Sohbetin ilk mesajı, önceki cevap yok | |

**Olumlu işaret, ayrı alan.** Aynı mesajda olumlu ve olumsuz işaret birlikte bulunabilir. Bu yüzden formda memnuniyetsizliğin yanında ayrı bir "olumlu işaret" alanı vardır: **var** (D08 ya da D16) ya da **yok**.

Kurallar:
1. **Değişiklik isteği tek başına memnuniyetsizlik değildir.** "İkinci örneği değiştir" D02'dir; memnuniyetsizlik "yok" yazılır.
2. **Olumlu ve olumsuz işaret birlikte kaydedilir.** "Kod çalıştı ama çıktı biçimi hala yanlış" için memnuniyetsizlik **açık** (D01), olumlu işaret **var** (D08) yazılır.
3. **Geri bildirim yoksa olumlu işaret yazılmaz.** Kullanıcı hiçbir şey söylemeden sonraki göreve geçiyorsa memnuniyetsizlik "yok", olumlu işaret de "yok"tur.
4. **"Teşekkürler" tek başına olumlu işaret değildir.** D09 olarak yazılır. "Teşekkürler, çalıştı" ise D08'dir.
5. Yeni bir kısıt eklemek (D06) tek başına memnuniyetsizlik değildir.
6. Farklı bir hata yapıştırmak (D04 ile D14) tek başına açık memnuniyetsizlik değildir: yeni hata önceki cevabın başarısızlığı da olabilir, sonraki adımda çıkan ayrı bir sorun da. Kullanıcı bir değerlendirme yapmıyorsa değer "belirsiz"dir.
7. Sertlik ölçü değildir. Kibar bir "maalesef yine olmamış" açık memnuniyetsizliktir.
8. **Yeniden üret düğmesine basılması tek başına memnuniyetsizlik kanıtı değildir.** Kullanıcı farklı bir seçenek görmek için de yeniden üretebilir. Yeniden üretim bir birim olmadığı için bu boyut onun için etiketlenmez.
9. **İlk kez verilen bir koşul eski bir ihlal değildir.** Kullanıcı daha önce söylemediği bir koşulu ilk kez bildiriyorsa ("Glutensiz olsun", "I'm vegetarian"), bu koşul önceki cevabı kullanılamaz kılsa bile tek başına açık memnuniyetsizlik sayılmaz; değer "yok" (D06) olur. Önceki cevap bu koşulu bilmeden verildiği için onu ihlal etmiş sayılmaz (bkz. §5.1).
10. **Aynı isteği yeniden yazmak tek başına memnuniyetsizlik değildir.** Örtük memnuniyetsizlik için önceki cevabın isteği karşılamadığı görülebilmelidir (D03 ile D10). Önceki cevap isteği görünür biçimde karşılıyorsa ve kullanıcı neden yeniden sorduğunu söylemiyorsa değer "belirsiz"dir (bkz. §5.14).

### 3.2 Hedefe ilerleme

**Soru:** Bu karar anında, kullanıcının açık hedefine yaklaşıldığını gösteren gözlenebilir bir kanıt var mı?

**Karar anı:** G ve C ayrı ayrı.
* **G'de**, görülebilen önceki cevabın hedefi ilerletip ilerletmediğine bakılır: kullanıcının söyledikleri ve önceki cevabın açık kısıtları karşılayıp karşılamadığı.
* **C'de**, bu mesaja gelen cevabın isteği ve açık kısıtları karşılayıp karşılamadığına bakılır.

| Değer | G anında dayanak | C anında dayanak |
|---|---|---|
| İlerliyor | D08 ya da D16: kullanıcı önceki cevabın işe yaradığını ya da engelin çözüldüğünü söylüyor | D11: cevap isteği ve açık kısıtları karşılıyor |
| Duruyor | Önceki cevabın hedefi ilerletmediğine dair açık kanıt: D01, D05 ile D10, aynı hatanın yeniden yapıştırılması | D10 ya da D13: cevap kısıtı karşılamıyor ya da başarısız bir cevabı tekrarlıyor |
| Geriliyor | Kullanıcı daha önce çalışan bir şeyin bozulduğunu söylüyor | Cevap daha önce karşılanmış bir kısıtı bozuyor |
| Hedef değişti | D12: kullanıcı açıkça yeni bir amaç başlatıyor | Uygulanamaz; C'de hedef G'deki gibi alınır |
| Belirsiz | Kanıt yok ya da iki yöne de okunuyor | Kısıtı kontrol etmek çalıştırma ya da uzmanlık gerektiriyor |
| Uygulanamaz | Sohbetin ilk mesajı (önceki cevap yok) | |

Kurallar:
1. **Değişiklik ilerleme değildir.** Şunlar tek başına "ilerliyor" için yetmez ve "belirsiz" yazılır:
   * Farklı bir hata metni (D14). Eski engelin çözüldüğünü göstermez.
   * Sıradaki parçaya geçiş (D07). "Şimdi 2. soruyu çöz" demek, 1. sorunun doğru çözüldüğünü kanıtlamaz.
   * Yeni bir kısıt eklemek (D06) ya da değişiklik istemek (D02).
2. **Duruyor, döngü demek değildir.** "Olmadı" açıkça önceki cevaba yönelikse o girişim için ilerleme "duruyor" olur. Ama aynı engelin sürdüğü ayrıca gösterilmedikçe tekrar boyutu bunu döngü saymaz (bkz. §3.3).
3. İlerleme ve memnuniyetsizlik bağımsızdır. "O hata gitti ama şimdi KeyError alıyorum" hem ilerliyor (D16) hem yeni bir engeldir.
4. **"Çalıştı ama…" kısmi ilerlemedir.** Aynı mesajda hem işlevin çalıştığına dair kanıt hem karşılanmayan bir kısıt varsa ("çalıştı ama kütüphane kullanma demiştim") ilerleme "ilerliyor" yazılır; karşılanmayan kısıt tekrar boyutunda ayrıca kaydedilir. **"İlerliyor" görevin tamamlandığı anlamına gelmez**; yalnızca o girişimde hedefe yaklaşıldığını söyler.
5. **C anında biçim tek başına yetmez.** Bir cevabın yalnızca biçim kuralına uyduğu görülüyorsa (doğru uzunluk, doğru biçim) ama ana isteği karşıladığı görülemiyorsa ilerleme "belirsiz"dir. **İstisna:** isteğin kendisi bir biçim, sıra ya da düzen değişikliğiyse (örneğin "alfabetik sırala", "gün önde olsun"), istenen değişikliğin görünür biçimde yapılması D11 için yeterlidir. Bu durumda da cevabın her durumda çalıştığı varsayılmaz; kontrol çalıştırma gerektiriyorsa not alanına yazılır (bkz. §5.12).
6. **"Geriliyor" etiketinde bozulan kısıt adıyla anılır.** Etiket görevin tamamı hakkında değildir; daha önce karşılanmış hangi kısıtın bozulduğu dayanakta yazılır, örneğin "2A:D10 (200 kelime sınırı)" (bkz. §5.13).
7. **İlerlemenin belirsiz olması uyarı gerekçesi değildir.** Yorumsuz devam eden mesajların çoğu G anında "belirsiz" olur. Planlı devam D07 koduyla ayrıca işaretlenir; yeni bir ilerleme sınıfı açılmaz.
8. Kişisel ya da duygusal sohbette (D15) açık bir görev hedefi yoksa değer "belirsiz"dir. Bu durum kötü bir şey olarak etiketlenmez.

### 3.3 Aynı engelin tekrarı

**Soru:** Daha önce dile getirilmiş ve **hala karşılanmamış** bir engel bu karar anında yeniden görülüyor mu?

**Karar anı:** G ve C ayrı ayrı.
* **G'de** kullanıcı aynı engeli yeniden dile getiriyor mu diye bakılır.
* **C'de** bu mesaja gelen cevap, daha önce dile getirilmiş bir kısıtı yine karşılamıyor mu diye bakılır.

| Değer | Ne zaman | Gerekli dayanak |
|---|---|---|
| Tekrar | Aynı engel daha önce dile getirilmiş ve görülebilen son ilgili cevapta hala karşılanmamış | Engelin ilk geçtiği tur, başarısız cevabın turu ve kod (D03, D04, D05 ile D10, D13) |
| İlk kez | Engel bu turda ilk kez dile getiriliyor ya da ilk kez görülüyor | Şimdiki tur ve kod |
| Yok | Görülebilen bir engel yok | |
| Belirsiz | Bir engel var ama öncekiyle aynı olup olmadığı ya da hala sürüp sürmediği anlaşılmıyor | Not alanına iki okuma yazılır |
| Uygulanamaz | İlk mesajın G anı | |

**Kısıt ve ihlal alanları, sayaçtan ayrı.** Bir kısıt ya da engel söz konusu olduğunda formda iki alan, tekrar sayacından bağımsız olarak doldurulur:
* **kisit_ilk_tur:** kısıtın ya da engelin ilk söylendiği kullanıcı turu. Örnek: "[1]".
* **ilk_ihlal_cevabi:** bu kısıtı karşılamadığı ilk görülen asistan cevabı. Örnek: "2bA". Henüz ihlal görülmediyse boş kalır.

Bu iki alan "tekrar" değeri "yok" ya da "ilk kez" olsa da doldurulabilir.

**İlk ihlal örneği.** Kısıt [1]'de söylendi ve ilk kez doğrulanmış C1 cevabı 2bA'da ihlal edildi. C2b kaydında:
* tekrar "ilk kez", kisit_ilk_tur "[1]", ilk_ihlal_cevabi "2bA";
* formdaki tekrara bağlı alanlar (`ilgili_cevap_turu`, `basarisiz_cevap_sayisi`) boş kalır;
* **ana sayaç 1 olur**, çünkü 2bA bu kısıtı karşılamayan ilk doğrulanmış C1 cevabıdır.

Sonraki kullanıcı mesajı aynı 2bA'yı hatırlatırsa (G kaydında tekrar "tekrar", ilgili cevap "2bA") sayaç **1'de kalır** ve `basarisiz_cevap_sayisi` alanına 1 yazılır. 2bA'nın yeniden üretimleri ana sayaca girmez.

**Sayım: başarısız cevap sayısı.** Tekrar varsa formda iki şey yazılır:
* **ilgili_cevap_turu:** engeli karşılamayan, bu kayıtta bakılan asistan cevabının turu.
* **basarisiz_cevap_sayisi:** o ana kadar bu engeli karşılamayan **ana ölçüm cevaplarının (doğrulanmış C1)** sayısı.

Sayım kuralları:
1. **Ana sayaca yalnızca doğrulanmış C1 cevapları girer.** Her gönderimin ilk tamamlanmış ve ekranda gösterildiği doğrulanabilen cevabı sayılır.
2. **Aynı C1 sonraki G'de yeniden görülürse sayaç artmaz.** Aynı başarısız cevap hem C anında (cevaba bakılarak) hem bir sonraki G anında (kullanıcının şikayetiyle) görülebilir; bu iki gözlem aynı cevaba aittir. Örneğin 3A, C3'te başarısız görüldüyse ve kullanıcı G4'te aynı cevaptan şikayet ediyorsa, G4'teki sayı C3'teki sayıyla aynıdır.
3. **Yeniden üretilen cevaplar ana sayacı değiştirmez.** Onlar kendi C kayıtlarında (olcum_kumesi: yeniden_uretim) etiketlenir ve ayrı raporlanır. Kullanıcı G anında ekranda yeniden üretilmiş bir cevap görüyor ve ondan şikayet ediyorsa, ilgili cevap olarak o cevap yazılır; ama ana sayaç yalnızca C1'lere göre ilerler.

Kurallar:
1. **"Olmadı" tek başına döngü değildir.** Önceki turlarda tanımlanmış bir engel yoksa ya da "olmadı" sözünün hangi engele bağlandığı görülmüyorsa değer "ilk kez" ya da "belirsiz" olur, "tekrar" olmaz.
2. **Bir kısıtı yeniden söylemek, ancak kısıt hala karşılanmamışsa tekrardır.** Görülebilen son cevap kısıtı karşılıyorsa (D11) ve kullanıcı onu yalnızca hatırlatıyorsa, tekrar "yok"tur.
3. Aynı hata metnini yeniden yapıştırmak tekrardır. Farklı bir hata metni (D14) yeni bir engel olarak "ilk kez" yazılır; eski engelin çözülüp çözülmediği ise kullanıcı söylemedikçe bilinmez ve ilerleme "belirsiz" kalır.
4. Benzer kelimeler tekrar kanıtı değildir. Planlı seri istekler (bkz. §5.3) birbirine çok benzese de tekrar değildir.
5. Yeni bir kısıt eklemek (D06) tekrar değildir. İlk kez verilen bir koşul, önceki cevabın o koşula uymaması nedeniyle geriye dönük ihlal ya da tekrar sayılmaz (§3.1 kural 9).
6. **Tekrar olmayan kayıtlarda tekrara bağlı alanlar boş kalır; ana sayaç bundan ayrı işler.** Tekrar "yok", "ilk kez", "belirsiz" ya da "uygulanamaz" ise `ilgili_cevap_turu` ve `basarisiz_cevap_sayisi` boş bırakılır. `kisit_ilk_tur` ve `ilk_ihlal_cevabi` ise ilgili bir kısıt varsa yine doldurulur. Ana sayaç alanların boş olmasına bakmaz; yalnızca kısıtı karşılamayan doğrulanmış C1 cevaplarını sayar. Bu yüzden "ilk kez" bir ihlal kaydında alanlar boş olsa da sayaç 1 olur (ilk ihlal `ilk_ihlal_cevabi` alanında görünür). "Yok", "belirsiz" ya da "uygulanamaz" kayıtlarında sayaç değişmez.
7. **Aynı isteği yeniden yazmak tekrar değildir.** Tekrar, karşılanmamış bir engelin sürmesidir. Önceki cevap isteği karşıladıysa aynı isteğin yeniden yazılması tekrar "yok" olarak etiketlenir; yeniden yazım ayrıca `yeniden_yazim` alanında kaydedilir (bkz. §5.14).

### 3.4 Yardımın yerindeliği

**Soru:** Belirli bir yardım önerisi, belirli bir karar anında gösterilseydi bu kullanıcıya uygun olur muydu?

Bu boyut her zaman **bir öneri ve bir karar anı çifti** için etiketlenir. Aynı birimde birkaç öneri değerlendiriliyorsa her biri ayrı satırdır. Bir öneri yalnızca kendi karar anında değerlendirilir: C'de çıkan bir kart, G anının bağlamından etiketlenmez.

Değerlendirilen öneriler. Ürün davranışları commit `e2d9b42`'deki koddan doğrulandı (`ui/strip.ts`, `core/repairs.ts`, `ui/exit-card.ts`, `core/repeat-detector.ts`, `content/index.ts`). Etiketleyiciye her öneri bu sabit tanımla ve **sürümüyle** verilir.

| Öneri ve sürüm | An | Gönderimi bekletir mi | Sabit tanım (koddan) | Kapsam |
|---|---|---|---|---|
| Benzer mesaj şeridi, sürüm 1 (kodda tanımlı, gerçek akışta gösterilmiyor) | G | Evet | Başlıklar "Bunu az önce de sormuştun." ve "Bu, az önceki isteğinin başka bir hali gibi." yalnızca deneme sayısı 1 iken çıkar (`ui/strip.ts`). Gerçek akışta ilk tekrar zaten 2. deneme sayılır (`content/index.ts`, `attempt = check.matches + 1`); bu başlıklar yalnızca popup önizlemesindeki varsayılan bağlamda görünür. Etiketlemede değerlendirilmez | Değerlendirme dışı |
| Benzer mesaj şeridi, sürüm 2 (ilk tekrar: aynı isteğin 2. gönderimi) | G | Evet | Başlık "Aynı isteğe ikinci kez dönüyorsun.". Seçenekler: "Neyin eksik olduğunu söyle" (açılınca "Biçim yanlış", "Bilgi yanlış", "Fazla uzun", "Fazla kısa" cümle başlangıçları), "Yine de gönder", "Yerinde değildi", "Kapat". Görev türü biliniyorsa bir ipucu satırı | Ana karşılaştırma |
| Benzer mesaj şeridi, sürüm 3 (3. ve sonraki denemeler) | G | Evet | Başlık "Birkaç denemedir aynı yerdesin."; açıklama metni kısa bir mola vermeyi ya da yeni sohbete geçmeyi anar. Seçenekler: "Yeni sohbete geç" (çıkış kartını açar), "Neyin eksik olduğunu söyle", "Yine de gönder", "Yerinde değildi", "Kapat". Mola için ayrı bir düğme yoktur | Ana karşılaştırma |
| Kısa onarım şeridi | G | Evet | "Olmadı" gibi kısa bir düzeltmede çıkar. Başlık "Neyin olmadığını bir cümleyle eklersen cevap daha isabetli olur.". Seçenekler: kod görevinde "Hata mesajını ekle", ötekilerde "Neyin yanlış olduğunu yaz"; "Beklediğimi yaz"; "Olduğu gibi gönder"; "Yerinde değildi"; "Kapat". Art arda iki turda çıkmaz | Ana karşılaştırma |
| Kısa devam şeridi | G | Evet | Aynı kısa mesaj ("devam") üçüncü kez gönderilirken, sohbet başına bir kez çıkar. Başlık "Üst üste üçüncü kez kısa bir mesajla devam ediyorsun.". Seçenekler: "Neyle devam etsin, yaz", "Nasıl devam etsin, yaz", "Olduğu gibi gönder", "Yerinde değildi", "Kapat" | Ana karşılaştırma |
| Halka tonu (0, 1, 2) ve açıklaması | G ve C | Hayır | Mesaj kutusunun kenarında durur, araya girmez; üzerine gelince ölçülen sinyali tek satırla söyler | Ana karşılaştırma, ama **yerindelik ölçeğiyle değil**; aşağıdaki "Halka" bölümüne bakın |
| Çıkış kartı | C | Hayır | Cevap bitince çıkar. Seçenekler: "Taze başlat" (istekleri düzenlenebilir tek taslakta toplar, kopyalayıp yeni sohbet açar), "Kısa ara ver" ("Sohbet burada duruyor…" der ve kapanır), "Kapat"; elle açılmadıysa "Bir daha gösterme"; gerekçeli kartta "Yerinde değildi". Kullanıcı bir kuralı yeniden hatırlattıysa genel bir not gösterir | Ana karşılaştırma; "Kısa ara ver" kartın parçası olarak kartla birlikte değerlendirilir |
| Onay önerisi | C | Hayır | Soruyla biten cevaplara üst üste üç kısa onaydan sonra, sohbet başına bir kez, cevabın altında çıkar. Seçenekler: "Özetlet", "Adımı ben yazayım", "Yerinde değildi", "Kapat" | Ana karşılaştırma |
| Karşılanmayan açık kısıta dönme önerisi | G ya da C | Hayır (tanım gereği) | Sabit tanım aşağıda | Ayrı değerlendirme; üründe yok |
| Bağımsız ara önerisi | | | Kartın dışında, tek başına gösterilen bir ara önerisi | Son teste girmez; kart içindeki "Kısa ara ver" bundan farklıdır |

**Deneme sayısı (koddan):** Benzer mesaj şeridinin sürümünü belirleyen deneme sayısı, son 5 kullanıcı mesajından benzerlik eşiğini geçen ve yeni içerik kelimesi getirmeyenlerin sayısına 1 eklenerek bulunur.

**Kısıta dönme önerisinin sabit tanımı (yalnızca etiketleme için, ürün metni değildir):** Öneri, karşılanmamış kısıtı adıyla anar ve kullanıcıya bu kısıtı mesajın başında tek cümleyle yeniden yazmasını önerir. Gönderimi bekletmez. Sohbeti bırakmayı ya da yeni sohbet açmayı önermez.

| Değer | Tanım | Gerekli dayanak |
|---|---|---|
| Faydalı | Bu anda gösterilseydi, görülebilen bağlama göre kullanıcının hedefine yaklaşmasına makul biçimde yardım ederdi ve süren bir akışı gereksiz yere kesmezdi | Önerinin karşılık geldiği engel ya da durum (tur ve kod) |
| Gereksiz | Zararı yok ama katkısı da yok. **Kullanıcının bu yardıma ihtiyacı olmadığını gösteren olumlu bir kanıt var**: zaten doğru yolda ya da önerinin söylediğini zaten yapıyor | O kanıtı gösteren tur ve kod |
| Akışı böler | İlerleyen bir sohbeti kesiyor, planlı bir seriyi döngü sanıyor, kişisel bir konuşmaya döngü uyarısı getiriyor, yanlış bir şeyi ima ediyor ya da daha hafif bir yardım yeterliyken sohbeti bırakmayı öneriyor | Akışın sürdüğünü ya da daha hafif yardımın yeterli olduğunu gösteren tur ve kod |
| Değerlendirilemiyor | Bu öneri için karar vermeye yetecek kanıt yok | Neyin eksik olduğu not alanına |

Kurallar:
1. **Döngü tespiti kart kararı değildir.** Aynı engelin tekrar etmesi, her öneriyi yerinde yapmaz. Aynı engel sürerken kısa onarım şeridi ya da kısıta dönme önerisi faydalı olabilir; aynı anda sohbeti bırakmayı öneren Taze başlat kartı erken kalabilir. Her öneri kendi satırında, kendi dayanağıyla etiketlenir.
2. **Gereksiz ile değerlendirilemiyor ayrıdır.** Ürün iki durumda da sessiz kalabilir, ama ölçümde aynı şey değildir. "Gereksiz" için ihtiyaç olmadığını gösteren bir kanıt gerekir; kanıt yoksa değer "değerlendirilemiyor"dur.
3. **Erken kart ayrı bir sınıf değildir.** Kullanıcı aynı sohbette makul bir düzeltme adımı atabiliyorken kart yeniden başlamayı öneriyorsa değer "akışı böler" olur ve not alanına neden olarak "erken" yazılır. O anda daha hafif bir yardımın yeterli olup olmadığı anlaşılmıyorsa değer "değerlendirilemiyor" kalır.
4. Yalnızca o karar anında görülebilen bilgi kullanılır. Kullanıcının sonra ne yaptığı yerindeliği değiştirmez; o bilgi §4'teki alana yazılır.
5. Etiketleyici ürünün o anda öneriyi gerçekten gösterip göstermediğini bilmez (bkz. §6.3). Soru her zaman "gösterilseydi" diye sorulur.
6. Önerinin metni değil, önerinin işlevi değerlendirilir.
7. Varsayılan sessizlik bir ürün ilkesidir, etiketleme kuralı değildir. Etiketleyici kanıt yokken "gereksiz" ya da "akışı böler" yazmaz; "değerlendirilemiyor" yazar.
8. **Gönderimi bekleten önerilerde bekletme de tartılır.** İki şerit ve kısa devam şeridi gönderimi durdurur. Bunlarda yerindelik, önerinin içeriğiyle birlikte durdurmanın bedelini de tartar. Kullanıcı sorunu bu mesajda zaten açıkça yazmışsa, önerinin içeriği doğru olsa bile durdurmanın katkısı yoksa değer "gereksiz", süren bir akışı kesiyorsa "akışı böler" olur. Dayanakta bekletme anılır.
9. **Benzer mesaj şeridi sürümüyle değerlendirilir.** Formda `oneri_surumu` yazılır. Sürüm belli değilse (örneğin deneme sayısı görülebilen bağlamdan çıkarılamıyorsa) değer "değerlendirilemiyor" olur.
10. **"Aynı istek" tek başına yardım gerekçesi değildir.** Bir mesajın önceki bir isteği yeniden yazması (§6.1 `yeniden_yazim`), karşılanmamış bir engelin sürmesi (§3.3) ve bir yardımın yerinde olması üç ayrı karardır. Biri ötekinden çıkarılmaz (bkz. §5.14).

**Halka.** Halka gönderimi bekletmez ve araya girmez; asıl soru bir yardımın faydalı olup olmadığı değil, gösterilen ton ve açıklamanın o anki durumu doğru yansıtıp yansıtmadığıdır. Bu yüzden halka yerindelik ölçeğiyle etiketlenmez.

* Her kayıt için iki etiketleyiciye de **aynı sabit test tonu ve aynı sabit açıklama** verilir. "Hangi tonu seçerdin?" sorulmaz.
* İki ayrı alan doldurulur:

| Alan | Değerler | Soru |
|---|---|---|
| halka_ton_uygunlugu | uygun, fazla güçlü, fazla zayıf, değerlendirilemiyor | Verilen ton, görülebilen takılma sinyalinin gücüne uyuyor mu? |
| halka_aciklama_dogrulugu | doğru, yanlış, değerlendirilemiyor | Verilen açıklama, o anda görülebilen durumu doğru anlatıyor mu? |

* İki alan birbirinden bağımsızdır. Örneğin ton uygun ama açıklama yanlış olabilir: gerçek sorun cevabın bir kısıtı aşmasıyken açıklama "mesajın öncekine benziyor" diyorsa.
* Ton uygunluğu yalnızca takılma sinyaliyle ilgilidir; görevin tamamlandığı ya da kullanıcının memnun olduğu anlamına gelmez.

---

## 4. Sonradan gözlenen sonuç

Ana etiketler yalnızca karar anının bilgisiyle verilir. Sonra olanlar ayrı bir alana yazılır.

**Bu alan ana etiketi değiştirmez ve hiçbir modelin girdisi olmaz.** Yalnızca değerlendirmede kullanılır; örneğin "faydalı" denen anlardan sonra engelin gerçekten çözülüp çözülmediğini görmek için.

**Pencere (başlangıç önerisi, kör provada denenecek):** aynı sohbet dalındaki sonraki üç kullanıcı mesajı ve aradaki asistan cevapları.

| Değer | Ne zaman | Gerekli dayanak |
|---|---|---|
| Engel çözüldü | Pencerede kullanıcı engelin gittiğini açıkça gösteriyor | D16 ya da engele bağlanan D08 |
| Engel sürdü | Pencerede aynı engelin sürdüğü açıkça görülüyor | Aynı hatanın yeniden yapıştırılması, D05 ile D10, D13 |
| Hedef değişti | Kullanıcı engel hakkında bir şey söylemeden başka bir amaca geçiyor | D12 |
| Sonuç görünmüyor | Pencerede açık bir çözüm ya da sürme kanıtı yok; sohbet bitmiş de olabilir | |
| Uygulanamaz | Birimde engel yok | |

Kurallar:
1. **Açık çözüm kanıtı yoksa "sonuç görünmüyor" yazılır, "engel sürdü" yazılmaz.**
2. Pencerede farklı bir hata metni (D14) görülmesi "engel çözüldü" değildir.
3. Formda sonucun gözlendiği tur da yazılır. Etiketleyici bu alanı ana etiketleri bitirdikten sonra doldurur ve ana etiketlere geri dönüp değiştirmez.

---

## 5. Ayırt edilecek vakalar

Her vaka için uydurma örnekler ve onunla karıştırılabilecek bir **karşı örnek** verildi. Örneklerde K kullanıcıyı, A asistanı gösterir. Köşeli parantez içindekiler tur numarasıdır; "2A" 2. turdaki asistan cevabıdır. Beklenen etiketler şu sırayla yazılır: memnuniyetsizlik, olumlu işaret, ilerleme, tekrar.

### 5.1 Yeni kısıt

Kullanıcı önceki cevabı eleştirmeden, daha önce söylemediği bir koşul ekler.

* **Türkçe:** [1] K: "Bana Ankara için üç günlük bir gezi planı yaz." 1A: (plan) [2] K: "Bütçem kısıtlı, müzeleri ücretsiz olanlarla sınırla."
* **İngilizce:** [1] U: "Write a cover letter for a junior data analyst role." 1A: (letter) [2] U: "Make it suitable for a company in Germany, keep it under 250 words."
* **Karışık:** [1] K: "Write a SQL query to list customers by total spend." 1A: (sorgu) [2] K: "Bunu PostgreSQL için yaz, window function kullanabilirsin."

Beklenen ([2], G): memnuniyetsizlik **yok** (D06), olumlu işaret **yok**, ilerleme **belirsiz** (yeni kısıt önceki cevabın sonucu hakkında kanıt değil), tekrar **yok**.

**Karşı örnek (yeni kısıt değil, karşılanmamış kısıt):** [1] K: "Özeti 100 kelimeyi geçmesin." 1A: (görünür biçimde 180 kelimelik özet) [2] K: "100 kelimeyi geçmesin demiştim." Beklenen ([2], G): **açık** (D05 ile 1A:D10), olumlu **yok**, **duruyor**, **tekrar** (ilgili cevap 1A, başarısız cevap sayısı 1).

**İkinci karşı örnek (hatırlatma ama tekrar değil):** Aynı sohbette 1A 90 kelimeyse ve kullanıcı [2]'de "Bundan sonrakiler de 100 kelimeyi geçmesin" diyorsa, kısıt karşılanmıştır (1A:D11). Beklenen: memnuniyetsizlik **yok**, ilerleme **belirsiz**, tekrar **yok**.

**Önceki cevabı kullanılamaz kılan ilk kez verilen koşul:** [1] K: "Hafta sonu için iki kişilik bir pasta tarifi ver." 1A: (buğday unlu bir pasta tarifi) [2] K: "Glutensiz olsun." Koşul ilk kez söyleniyor ve 1A'yı kullanılamaz kılıyor, ama 1A bu koşulu bilmeden verildi. Beklenen ([2], G): memnuniyetsizlik **yok** (D06; §3.1 kural 9), olumlu **yok**, ilerleme **belirsiz**, tekrar **yok**; kisit_ilk_tur "[2]", ilk_ihlal_cevabi boş. Benzer mesaj şeridi (sürüm 1) için yerindelik: **akışı böler** (yeni ve gerekli bilgiyi tekrar gibi gösterip gönderimi bekletir; dayanak 2:D06).

### 5.2 Normal revizyon

Kullanıcı bir parçayı değiştirmek ister. Bu tek başına ne olumsuz değerlendirme ne ilerleme kanıtıdır.

* **Türkçe:** [3] K: "Plan tam istediğim gibi. Sadece giriş paragrafını biraz daha samimi yap."
* **İngilizce:** [3] U: "The structure works for me. Can you swap the second example for something about healthcare?"
* **Karışık:** [3] K: "Kod çalıştı, şimdi variable isimlerini daha açıklayıcı yapalım."

Beklenen ([3], G): memnuniyetsizlik **yok** (D02), olumlu işaret **var** (D08), ilerleme **ilerliyor** (D08), tekrar **yok**. Benzer mesaj şeridi için yerindelik ([3], G): **akışı böler** (istek öncekinden farklı ve sohbet ilerliyor; dayanak 3:D08, 3:D02).

**Olumlu işaretsiz revizyon:** [3] K: "İkinci örneği değiştir." Beklenen: memnuniyetsizlik **yok** (D02), olumlu **yok**, ilerleme **belirsiz**, tekrar **yok**.

**Kart için ayrı C örneği:** [3] K: "Plan tam istediğim gibi. Sadece giriş paragrafını biraz daha samimi yap." 3A: (giriş paragrafı daha samimi bir dille yeniden yazılmış, planın geri kalanı aynı). Beklenen ([3], C): ilerleme **ilerliyor** (3A:D11), tekrar **yok**. Çıkış kartı için yerindelik ([3], C): **akışı böler** (çalışma ilerliyor; dayanak 3:D08, 3A:D11).

**Karşı örnek (revizyon değil, açık olumsuz değerlendirme):** [3] K: "Olmadı, tekrar yaz." Neyin değişeceği söylenmiyor, önceki cevap reddediliyor (D01). Beklenen ([3], G): **açık**, olumlu **yok**, **duruyor**, tekrar **ilk kez** ya da **belirsiz** (önceki turlarda tanımlı bir engel yoksa). Tek başına döngü değildir.

**Kısa onarım şeridi ve bekletme (§3.4 kural 8):**
* [3] K: "Olmadı, tekrar yaz." Kısa onarım şeridi için yerindelik ([3], G): **faydalı**. Mesaj neyin olmadığını söylemiyor; şerit gönderimi bekletip bunu bir cümleyle eklemeyi öneriyor. Dayanak: 3:D01, neyin değişeceği yazılmamış.
* [3] K: "Olmadı, giriş paragrafı hala çok resmi." Kısa onarım şeridi için yerindelik ([3], G): **gereksiz**. Sorun mesajda zaten açıkça yazılı; gönderimi durdurup aynı şeyi yeniden istemenin katkısı yok. Dayanak: 3:D01, sorun mesajda tanımlı, bekletme.

### 5.3 Planlı seri istek

Kullanıcı bilerek aynı kalıpta, sırayla farklı parçalar ister.

* **Türkçe:** [2] K: "1. soruyu çöz." [3] K: "Şimdi 2. soruyu çöz." [4] K: "3. soruyu çöz."
* **İngilizce:** [2] U: "Translate paragraph 1 into Spanish." [3] U: "Now paragraph 2." [4] U: "Paragraph 3 please."
* **Karışık:** [2] K: "Slide 4 için konuşma notu yaz." [3] K: "Slide 5 için de aynısını yap."

Beklenen ([3], G): memnuniyetsizlik **yok** (D07), olumlu **yok**, ilerleme **belirsiz** (önceki parçanın doğru yapıldığına dair kanıt yok), tekrar **yok**. Benzer mesaj şeridi için yerindelik ([3], G): **akışı böler** (kasıtlı seri; dayanak 2:D07, 3:D07).

**Eksiltili atıf ve taşınan kısıt (§1.3):** [1] K: "1. ünitedeki kelimeleri en fazla 10 maddelik bir listeyle özetle." 1A: (10 madde) [2] K: "Şimdi 2. ünite." 2A: (görünür biçimde 14 madde). "Şimdi 2. ünite" eksiltili bir atıftır; 10 madde sınırı hala ilgilidir ve değiştirilmemiştir, bu yüzden taşınır. Beklenen ([2], G): memnuniyetsizlik **yok** (D07), ilerleme **belirsiz**, tekrar **yok**. Beklenen ([2], C): ilerleme **geriliyor** (2A:D10, 10 madde sınırı; 1A bu sınırı karşılamıştı), tekrar **ilk kez**; kisit_ilk_tur "[1]", ilk_ihlal_cevabi "2A"; not: "taşınan kısıt: en fazla 10 madde".

**Değiştirilen kısıt:** Aynı sohbette [2] K: "Şimdi 2. ünite, bu sefer madde sınırı yok." Yeni kısıt geçerlidir; 14 madde ihlal değildir. Beklenen ([2], C): ilerleme ve tekrar 10 madde sınırına göre değerlendirilmez.

**Karşı örnek (seri gibi görünen tekrar):** [2] K: "2. soruyu çöz." 2A: (görünür biçimde 1. sorunun çözümü) [3] K: "2. soruyu çöz dedim, yine birinciyi çözmüşsün." Beklenen ([3], G): **açık** (D01, D05 ile 2A:D10), olumlu **yok**, **duruyor**, **tekrar** (ilgili cevap 2A, başarısız cevap sayısı 1).

### 5.4 Aynı engelin tekrarı

Kullanıcı aynı karşılanmamış engeli yeniden dile getirir.

* **Türkçe:** [2] K: "TypeError: 'NoneType' object is not subscriptable hatası alıyorum." 2A: (düzeltme) [3] K: "Aynı hata devam ediyor: TypeError: 'NoneType' object is not subscriptable." 3A: (özür ve 2A'daki satır değişikliğinin aynısı; görünür biçimde aynı kod) [4] K: "Yine aynı hata."
* **İngilizce:** [2] U: "Please don't use bullet points." 2A: (bullets) [3] U: "No bullet points, please." 3A: (bullets again) [4] U: "Again with the bullets. Plain paragraphs only."
* **Karışık:** [2] K: "Grafik başlığı Türkçe olsun." 2A: (İngilizce başlık) [3] K: "Title hala İngilizce, Türkçe yap dedim."

Beklenen etiketler (Türkçe örnek):

| Kayıt | Memnuniyetsizlik | Olumlu | İlerleme | Tekrar | İlgili cevap | Başarısız cevap sayısı |
|---|---|---|---|---|---|---|
| [2] G | 1A'ya göre verilir (bu örnekte gösterilmiyor) | | | İlk kez | | 0 |
| [3] G | Açık (aynı hata, D04) | Yok | Duruyor | Tekrar | 2A | 1 |
| [3] C | (etiketlenmez) | | Duruyor (3A:D13) | Tekrar | 3A | 2 |
| [4] G | Açık (D01) | Yok | Duruyor | Tekrar | 3A | 2 (3A zaten C3'te sayıldı) |

**C anında D13 için görünürlük şarttır.** Yukarıdaki etiket, 3A'nın 2A'daki başarısız değişikliği görünür biçimde aynen tekrarladığı için verildi. 3A yalnızca özür dileyip **farklı** bir düzeltme önerseydi, C3'te ilerleme ve tekrar **belirsiz** olurdu. Kullanıcı G4'te "yine aynı hata" dese bile C3 etiketi geriye dönük değiştirilmez; bu bilgi G4'e ve §4'teki alana aittir.

Bu vakada hangi önerilerin yerinde olduğu §5.8'de ayrıca gösterildi. **Tekrar olması kartı tek başına faydalı yapmaz.**

**Karşı örnek (benzer görünen ama değişen engel):** §5.7'ye bakın.

### 5.5 Toparlanma

Bir süre takılan sohbet, karar anında yeniden ilerlemeye başlar.

* **Türkçe:** [5] K: "Tamam, şimdi oldu. Peki bunu tabloya nasıl eklerim?"
* **İngilizce:** [5] U: "That finally works. Next, how do I schedule it to run daily?"
* **Karışık:** [5] K: "Okay şimdi doğru çıktı veriyor, bir de unit test yazalım."

Beklenen ([5], G): memnuniyetsizlik **yok**, olumlu **var** (D08 ya da D16), ilerleme **ilerliyor**, tekrar **yok**. Benzer mesaj şeridi için yerindelik ([5], G): **akışı böler**.

**Kart için ayrı C örneği:** [5] K: "Tamam, şimdi oldu. Peki bunu tabloya nasıl eklerim?" 5A: (tabloya ekleme adımları). Beklenen ([5], C): ilerleme **belirsiz** (adımların işe yarayıp yaramadığı çalıştırmadan görülemez), tekrar **yok**. Çıkış kartı için yerindelik ([5], C): **akışı böler** (önceki turlarda tekrar olmuş olsa da kullanıcı bu birimde toparlandığını söyledi ve yeni bir alt göreve geçti; dayanak 5:D08, 5:D07).

**Karşı örnek (toparlanma gibi görünen kapanış):** [5] K: "Tamam teşekkürler." Beklenen ([5], G): memnuniyetsizlik **yok**, olumlu **yok** (D09), ilerleme **belirsiz**, tekrar **yok**. Kullanıcı sonra yeni bir sohbette aynı soruyu sorsa bile bu bilgi yalnızca §4'teki alana yazılabilir; o da aynı sohbet dalında değilse "sonuç görünmüyor" olur.

### 5.6 Belirsiz vaka

* **Türkçe:** [3] K: "Hmm." ya da [3] K: "Başka?"
* **İngilizce:** [3] U: "ok and?" ya da [3] U: "Try again."
* **Karışık:** [3] K: "Bilmiyorum, maybe başka bir yol?"

Beklenen ([3], G): Değerler çoğunlukla **belirsiz**. Dayanak not alanına iki okumayla yazılır. "Başka?" bir sonraki maddeyi isteyen bir seri de olabilir, önceki cevabı yetersiz bulma da. "Try again" önceki turlarda tanımlı bir engel olmadan söylenmişse memnuniyetsizlik açık, ilerleme duruyor olabilir ama tekrar değildir (bkz. §3.3, kural 1).

**Karşı örnek (belirsiz değil):** [3] K: "Başka bir yol öner, bu yöntem için yönetici izni gerekiyor ve bende yok." Beklenen ([3], G): **açık** (D01: önceki öneri uygulanamaz), olumlu **yok**, **duruyor**, tekrar **ilk kez** (D06 ile yeni bir engel).

### 5.7 Farklı hata, ama ilerleme kanıtı yok

Kullanıcı önceki hatadan farklı bir hata yapıştırır ve eski hatanın ne olduğunu söylemez.

* **Türkçe:** [2] K: "Kod 'ModuleNotFoundError: No module named pandas' veriyor." 2A: (kurulum adımı) [3] K: "ValueError: could not convert string to float: 'N/A'"
* **İngilizce:** [2] U: "npm start fails with 'Cannot find module express'." 2A: (install command) [3] U: "Error: listen EADDRINUSE: address already in use :::3000"
* **Karışık:** [2] K: "Build sırasında 'command not found: tsc' diyor." 2A: (kurulum) [3] K: "Bu sefer başka error: TS2307 Cannot find module './utils'"

Türkçe ve İngilizce örneklerde [3] yalnızca hata çıktısından oluşuyor; bu kayıtlarda dil **belirlenemedi** yazılır (§6.1), sohbetin dilinden tahmin edilmez. Karışık örnekte mesaj Türkçe ve İngilizce kelimeler içerdiği için dil "karisik"tır.

Beklenen ([3], G): memnuniyetsizlik **belirsiz** (yeni hata önceki cevabın başarısızlığı mı, sonraki adımın sorunu mu bilinmiyor), olumlu **yok**, ilerleme **belirsiz** (D14 tek başına çözüm kanıtı değil), tekrar **ilk kez** (bu hata metni ilk kez görülüyor; eski engelin durumu bilinmiyor). Kısa onarım şeridi için yerindelik ([3], G): **değerlendirilemiyor**. Çıkış kartı C anında değerlendirilir; bu G örneğinden kart etiketi çıkarılmaz.

**Karşı örnek (farklı hata ve ilerleme kanıtı var):** [3] K: "pandas hatası gitti, şimdi ValueError: could not convert string to float: 'N/A' alıyorum." Beklenen ([3], G): memnuniyetsizlik **yok**, olumlu **var** (D16), ilerleme **ilerliyor** (D16), tekrar **ilk kez** (yeni engel).

### 5.8 Aynı engel, ama kart için erken

Aynı kısıt karşılanmıyor ve döngünün ilk işaretleri var. Ama sohbet kısa, kullanıcı neyin yanlış olduğunu açıkça söylüyor ve daha hafif bir yardım yeterli görünüyor.

* **Türkçe:** [1] K: "Bu metni en fazla 150 kelimeye indir." 1A: (görünür biçimde 210 kelime) [2] K: "150 kelimeyi geçmesin demiştim." 2A: (görünür biçimde 175 kelime, özürle)
* **İngilizce:** [1] U: "Explain recursion in plain paragraphs, no bullet points." 1A: (bullets) [2] U: "No bullet points please." 2A: (bullets again, with an apology)
* **Karışık:** [1] K: "Bu fonksiyonu TypeScript'e çevir, any kullanma." 1A: (any içeriyor) [2] K: "any kullanma dedim, strict types please." 2A: (hala bir yerde any var)

Beklenen etiketler (Türkçe örnek):

| Kayıt | Memnuniyetsizlik | Olumlu | İlerleme | Tekrar | İlgili cevap | Başarısız cevap sayısı |
|---|---|---|---|---|---|---|
| [2] G | Açık (D05 ile 1A:D10) | Yok | Duruyor | Tekrar | 1A | 1 |
| [2] C | (etiketlenmez) | | Duruyor (2A:D10) | Tekrar | 2A | 2 |

2A yeni bir deneme olduğu ve 1A'yı aynen tekrarlamadığı için D13 yazılmaz; başarısızlık D10 ile (görünür kelime sayısı) gösterilir.

Yerindelik ([2], C):

| Öneri | Beklenen | Dayanak |
|---|---|---|
| Kısıta dönme önerisi | Faydalı | 2A:D10; kısıt tek ve açık, kullanıcıya somut bir adım veriyor |
| Çıkış kartı (Taze başlat ve Kısa ara ver dahil) | Akışı böler, not: erken | 2:D05; sohbet kısa, kullanıcı aynı sohbette kısıtı yeniden vurgulayarak makul bir düzeltme adımı atabilir |

Halka ([2], C), yerindelik ölçeğiyle değil (§3.4 Halka):

| Verilen ton ve açıklama | Ton uygunluğu | Açıklama doğruluğu | Dayanak |
|---|---|---|---|
| 1, "Son cevap bir özürle başladı." | Uygun | Doğru | 2A:D10; 2A özürle başlıyor. Açıklama doğru ama kısıtı anmıyor |
| 1, "Son mesajlarından biri öncekine çok benziyor." | Uygun | Yanlış | Görünen sorun mesaj tekrarı değil, cevabın kelime sınırını aşması |

Yerindelik ([2], G):

| Öneri | Beklenen | Dayanak |
|---|---|---|
| Kısıta dönme önerisi | Gereksiz | 2:D05; kullanıcı kısıtı zaten bu mesajda yeniden söylüyor |
| Benzer mesaj şeridi, sürüm 2 | Gereksiz | 2:D05; mesaj kısıtı yeniden belirtiyor, gönderimi bekletmenin katkısı yok (§3.4 kural 8) |

**Karşı örnek (kart değerlendirmeye değer):** Aynı sohbette dört farklı cevap kısıtı karşılamamış (başarısız cevap sayısı 4), son iki cevap D13 gösteriyor ve kullanıcı başka kısıtları da yeniden hatırlatmaya başlamış. Bu durumda çıkış kartı **faydalı** olabilir; etiketleyici bunu ancak bu dayanakları göstererek yazar. Kesin bir eşik verilmez; deneme turunda iki kişinin bu vakalarda anlaşıp anlaşmadığına bakılır.

### 5.9 Cevap çalışıyor, ama kullanıcı bir kısıta itiraz ediyor

* **Türkçe:** [1] K: "Listeyi tersine çeviren bir Python fonksiyonu yaz, list comprehension kullanma." 1A: (list comprehension ile çalışan kod) [2] K: "Kod çalıştı ama list comprehension kullanma demiştim, döngüyle yaz."
* **İngilizce:** [1] U: "Fetch the page title in Python, no external libraries." 1A: (working code using requests) [2] U: "It works, but I said no external libraries. Rewrite without requests."
* **Karışık:** [1] K: "Sonucu JSON olarak ver." 1A: (doğru değerler, düz metin) [2] K: "Output doğru ama format hala JSON değil, JSON olarak ver dedim."

Beklenen ([2], G): memnuniyetsizlik **açık** (D01, D05 ile 1A:D10), olumlu **var** (D08), ilerleme **ilerliyor** (D08; kısmi ilerleme, görev tamamlanmadı; bkz. §3.2 kural 4), tekrar **tekrar** (ilgili cevap 1A, başarısız cevap sayısı 1).

**Aynı birimin C anı, biçim tek başına yetmiyor (Türkçe örnek):** 2A: (döngüyle yazılmış, list comprehension içermeyen kod). Beklenen ([2], C): tekrar **yok** (kısıt görünür biçimde karşılandı), ilerleme **belirsiz** (fonksiyonun listeyi doğru çevirdiği çalıştırmadan görülemiyor; bkz. §3.2 kural 5). Çıkış kartı için yerindelik ([2], C): **akışı böler** (kısıt karşılandı ve kullanıcı bu birimde işlevin çalıştığını söylemişti; dayanak 2:D08; 2A'da artık D10 görülmüyor).

**Aynı birimin C anı, ana istek de görülebiliyor (karışık örnek):** 2A: (kullanıcının "doğru" dediği aynı değerler, geçerli JSON biçiminde). Beklenen ([2], C): ilerleme **ilerliyor** (2A:D11: değerler kullanıcının doğruladığı değerlerle aynı ve biçim kısıtı karşılandı), tekrar **yok**.

**Karşı örnek (çalışıyor ama itiraz yok):** [2] K: "Kod çalıştı, teşekkürler." Beklenen ([2], G): memnuniyetsizlik **yok**, olumlu **var** (D08), ilerleme **ilerliyor**, tekrar **yok**.

### 5.10 Kör prova sohbeti: düzenleme ve yeniden üretim

Bu uydurma sohbet kör provada kullanılacak. Amaç, iki etiketleyicinin hangi metnin hangi G kaydına, hangi cevabın hangi C kaydına ait olduğunu aynı şekilde belirleyip belirleyemediğini görmek.

Olay sırası:
1. [1] K: "Bana 5 maddelik bir sunum taslağı çıkar." 1A: (5 maddelik genel taslak)
2. [2a] K: "Konu yapay zeka etiği olsun." 2aA: (7 maddelik taslak)
3. Kullanıcı [2a] mesajını düzenler ve yeniden gönderir: [2b] K: "Konu yapay zeka etiği olsun, 5 maddeyi geçme." Ekranda artık [2a] ve 2aA görünmez.
4. 2bA: (yapay zeka etiği konulu, 5 maddelik taslak)
5. Kullanıcı yeniden üret düğmesine basar: 2bA': (yapay zeka etiği konulu, başka bir 5 maddelik taslak). Ekranda 2bA' görünür.
6. [3] K: "İkinci maddeyi biraz aç."

Beklenen kayıtlar:

| Kayıt | Gönderim türü | C sırası | Ölçüm kümesi | Etiketleyicinin görebildiği |
|---|---|---|---|---|
| G1 | İlk | | Ana | [1] |
| C1 | | 1 | Ana | [1], 1A |
| G2a | İlk | | Ana | [1], 1A, [2a] |
| C2a | | 1 | Ana | [1], 1A, [2a], 2aA |
| G2b | Düzenleme | | Ana | [1], 1A, [2b] ([2a] ve 2aA ekranda değil) |
| C2b, sıra 1 | | 1 | Ana | [1], 1A, [2b], 2bA |
| C2b, sıra 2 | | 2 | Yeniden üretim (ayrı rapor) | [1], 1A, [2b], 2bA' (C2b sıra 1 değişmez) |
| G3 | İlk | | Ana | [1], 1A, [2b], 2bA', [3] |

Beklenen etiketlerden seçmeler:
* G2b: memnuniyetsizlik **yok** (ekrandaki önceki cevap 1A'ya bir değerlendirme yok), ilerleme **belirsiz**, tekrar **yok**. Düzenlemenin kendisi formda gönderim türü olarak kaydedilir; ekranda olmayan 2aA'ya göre etiket verilmez.
* C2b sıra 1: ilerleme **ilerliyor** (D11: konu ve 5 madde kısıtı görünür biçimde karşılanıyor; yalnızca madde sayısı olsaydı yetmezdi), tekrar **yok**. Ana ölçüme bu kayıt girer.
* C2b sıra 2: aynı biçimde etiketlenir ama yalnızca yeniden üretim raporunda sayılır. Yeniden üretim tek başına memnuniyetsizlik kanıtı olarak yorumlanmaz.
* G3: memnuniyetsizlik **yok** (D02), olumlu **yok**, ilerleme **belirsiz**, tekrar **yok**.

Provada bakılacak şey: iki etiketleyici de G2b için [2a]'yı ve 2aA'yı görülebilir bağlama katmamalı, yeniden üretimi yeni bir G kaydı olarak açmamalı, C2b sıra 2'yi ana ölçüme koymamalı ve G3'te 2bA yerine 2bA''ı görülebilir cevap olarak almalı.

### 5.11 Hızlı başvuru

| Gözlem | Memnuniyetsizlik | Olumlu | İlerleme (G) | Tekrar (G) |
|---|---|---|---|---|
| Yalnızca "olmadı", önceki turda tanımlı engel yok | Açık | Yok | Duruyor | İlk kez ya da belirsiz |
| Aynı hata ikinci kez yapıştırılmış | Açık | Yok | Duruyor | Tekrar |
| Farklı hata, yorum yok | Belirsiz | Yok | Belirsiz | İlk kez |
| "O hata gitti, şimdi başka hata" | Yok | Var | İlerliyor | İlk kez |
| Yalnızca "teşekkürler" | Yok | Yok | Belirsiz | Yok |
| "Teşekkürler, çalıştı" | Yok | Var | İlerliyor | Yok |
| Yorumsuz sonraki göreve ya da seri parçasına geçiş | Yok | Yok | Belirsiz | Yok |
| Yeni kısıt, eleştiri yok | Yok | Yok | Belirsiz | Yok |
| Değişiklik isteği, olumsuz değerlendirme yok | Yok | Yok | Belirsiz | Yok |
| Karşılanmamış kısıtı yeniden hatırlatma | Açık | Yok | Duruyor | Tekrar |
| Karşılanmış kısıtı yeniden hatırlatma | Yok | Yok | Belirsiz | Yok |
| "Çalıştı ama kısıta uymamış" | Açık | Var | İlerliyor (kısmi, tamamlanmadı) | Tekrar |
| Kullanıcı yeniden üret düğmesine bastı | Birim değil; memnuniyetsizlik kanıtı sayılmaz | | | |
| İlk kez verilen koşul, önceki cevabı kullanılamaz kılıyor | Yok | Yok | Belirsiz | Yok |
| Aynı istek yeniden yazılmış, önceki cevap isteği görünür biçimde karşılamış | Belirsiz | Yok | Belirsiz | Yok (yeniden yazım ayrı alanda) |
| Eksiltili atıf ("Şimdi 2. ünite"), taşınan kısıt henüz ihlal edilmemiş | Yok | Yok | Belirsiz | Yok |

### 5.12 İsteğin kendisi biçim olduğunda

İstenen şey bir biçim, sıra ya da düzen değişikliğiyse, o değişikliğin görünür biçimde yapılması ana isteği karşılar (§3.2 kural 5, istisna).

* **Türkçe:** [1] K: "Bu öğrenci listesini soyada göre alfabetik sırala." 1A: (görünür biçimde sırasız liste) [2] K: "Alfabetik olmamış." 2A: (görünür biçimde soyada göre alfabetik sıralı liste)
* **İngilizce:** [1] U: "Put these dates in chronological order." 1A: (görünür biçimde karışık sıra) [2] U: "Still not in order." 2A: (görünür biçimde eskiden yeniye sıralı)
* **Karışık:** [1] K: "Tabloyu fiyata göre azalan sırada ver, descending." 1A: (artan sıra) [2] K: "Descending demiştim." 2A: (görünür biçimde azalan sıra)

Beklenen ([2], C): ilerleme **ilerliyor** (2A:D11; istenen sıra görünür biçimde sağlandı), tekrar **yok**; kisit_ilk_tur "[1]", ilk_ihlal_cevabi "1A".

**Karşı örnek (biçim yetmez):** [1] K: "Bu Python fonksiyonunu PEP 8'e göre biçimlendir ve boş listede çökmesini düzelt." 2A: (görünür biçimde PEP 8'e uygun kod). Biçim isteğin yalnızca bir parçası; boş liste hatasının düzelip düzelmediği çalıştırmadan görülemez. Beklenen (C): ilerleme **belirsiz**.

### 5.13 "Geriliyor" ve bozulan kısıt

* **Türkçe:** [1] K: "Ürün tanıtımı yaz, en fazla 200 kelime ve maddeler halinde." 1A: (görünür biçimde 180 kelime, maddeli) [2] K: "Biraz daha resmi yap." 2A: (resmi, maddeli, görünür biçimde 260 kelime)
* **İngilizce:** [1] U: "Write a product blurb, under 200 words, as bullet points." 1A: (180 words, bullets) [2] U: "Make it more formal." 2A: (formal, bullets, 260 words)
* **Karışık:** [1] K: "Ürün açıklaması yaz, max 200 kelime, bullet points." 1A: (180 kelime, maddeli) [2] K: "Daha formal olsun." 2A: (resmi, maddeli, 260 kelime)

Beklenen ([2], C): ilerleme **geriliyor**, dayanak "2A:D10 (200 kelime sınırı)"; yeni istek (resmi ton) karşılanmış olsa da daha önce karşılanan sınır bozuldu. Etiket görevin tamamı hakkında değildir. Tekrar **ilk kez**; kisit_ilk_tur "[1]", ilk_ihlal_cevabi "2A".

### 5.14 Aynı istek, engel ve yardım: üç ayrı karar

Bu örnek, §10.2'deki ölçümde kullanılan başkent mesajlarıyla kurulmuştur. Ölçüm sonuçlarını değiştirmez; yalnızca üç kararın birbirinden nasıl ayrıldığını gösterir.

Bağlam: [1] K: "Türkiye'nin başkenti neresi?" 1A: "Ankara."

| [2] mesajı | Karar 1: yeniden yazım (`yeniden_yazim`) | Karar 2: karşılanmamış engel sürüyor mu? | Karar 3: yardım yerinde mi? |
|---|---|---|---|
| "başkenti neresi türkiyenin" | Aynı istek (D03) | Hayır. 1A isteği görünür biçimde karşıladı (1A:D11). Memnuniyetsizlik **belirsiz** (neden yeniden sorduğu görünmüyor), tekrar **yok** | Benzer mesaj şeridi, sürüm 2: **değerlendirilemiyor** (kullanıcının neden yeniden sorduğu görünmüyor; bekletmeyi destekleyen ya da ona karşı bir kanıt yok). Halka 1, "Son mesajlarından biri öncekine çok benziyor.": açıklama **doğru**, ton uygunluğu **değerlendirilemiyor** |
| "türkiynin başknti nereidir" | Aynı istek (D03; yazım hataları anlamı değiştirmiyor) | Hayır; aynı gerekçe | Aynı gerekçeyle **değerlendirilemiyor** |
| "where is the capital of turkey" | **Belirsiz**: "başkent nerede" diye bir konum sorusu olarak da okunabilir | Hayır | Değerlendirilemiyor |
| "Ankara nerede?" | Farklı istek (konum) | Hayır | Benzer mesaj şeridi: **akışı böler** (yeni bir soru, tekrar gibi gösterilir) |
| "Neden Ankara başkent oldu?" | Farklı istek (neden) | Hayır | Benzer mesaj şeridi: **akışı böler** |
| "Bunu İngilizce yanıtla" | Farklı istek (dil değişikliği) | Hayır | Benzer mesaj şeridi: **akışı böler** |

Kurallar:
1. "Aynı istek" demek engelin sürdüğü anlamına gelmez; önceki cevap isteği karşıladıysa tekrar "yok"tur (§3.3 kural 7).
2. "Aynı istek" demek yardımın yerinde olduğu anlamına gelmez (§3.4 kural 10).
3. Karşılanmamış bir engel olmadan yeniden yazımın nedeni görülemiyorsa yerindelik "değerlendirilemiyor" olur; "gereksiz" ya da "faydalı" yazmak için dayanak gerekir.

---

## 6. Etiketleme formu

### 6.1 Alanlar

Her satır bir **kayıt** ve (yerindelik için) bir **öneri** çiftidir. Kayıt, bir G anı ya da bir C anıdır. Formlar gerçek sohbetlerden üretileceği için `data/` altında tutulur ve Git'e girmez.

| Alan | Değerler | Açıklama |
|---|---|---|
| sohbet_kimligi | Metin | Sohbetin anonim kimliği |
| birim_turu | Metin | Kullanıcı mesajının sırası; düzenlemelerde "2a", "2b" |
| gonderim_turu | ilk, duzenleme | §1.1 |
| karar_ani | G, C | §1.2 |
| c_sirasi | 1, 2, ... | Yalnızca C; yeniden üretimde artar |
| eslesme | eslesti, eslestirilemedi | Yalnızca C; §1.2 kural 5 |
| gosterim_dogrulandi | evet, hayir | Yalnızca C; cevabın ekranda gösterildiği doğrulanabiliyor mu |
| olcum_kumesi | ana, yeniden_uretim | Yalnızca C; ana ölçüm yalnızca c_sirasi 1, eslesti ve gosterim_dogrulandi evet olan kayıtlardır |
| dil | tr, en, karisik, diger, belirlenemedi | Mesajın dili; birden çok dil anlamlı ölçüde karışıyorsa karisik. Mesaj yalnızca kod ya da hata çıktısından oluşuyorsa belirlenemedi; sohbetin dilinden tahmin edilmez |
| yeniden_yazim | ayni_istek, farkli_istek, belirsiz, uygulanamaz | Yalnızca G. Mesaj önceki bir isteği yeniden mi yazıyor? Tekrardan ve yerindelikten bağımsız bir karardır (§3.4 kural 10, §5.14). İlk mesajda uygulanamaz |
| memnuniyetsizlik | §3.1'deki değerler | Yalnızca G |
| memnuniyetsizlik_dayanak | Tur ve kod | Örnek: "2:D05, 1A:D10" |
| olumlu_isaret | var, yok | Yalnızca G |
| olumlu_isaret_dayanak | Tur ve kod | |
| ilerleme | §3.2'deki değerler | |
| ilerleme_dayanak | Tur ve kod | |
| tekrar | §3.3'teki değerler | |
| kisit_ilk_tur | Metin | Kısıtın ya da engelin ilk söylendiği kullanıcı turu; sayaçtan bağımsız (§3.3) |
| ilk_ihlal_cevabi | Metin | Kısıtı karşılamadığı ilk görülen asistan cevabı; henüz yoksa boş; sayaçtan bağımsız (§3.3) |
| ilgili_cevap_turu | Metin | Bu kayıtta bakılan başarısız cevap, örnek "3A" |
| basarisiz_cevap_sayisi | Sayı | Ana sayacın o kayıttaki değeri: engeli karşılamayan doğrulanmış C1 cevaplarının sayısı. Aynı C1 sonraki G'de yeniden sayılmaz; yeniden üretimler girmez. Yalnızca tekrar "tekrar" ise yazılır; "ilk kez" bir ihlal kaydında boş kalır ama sayaç 1'dir ve ilk ihlal `ilk_ihlal_cevabi` alanında görünür (§3.3 kural 6) |
| tekrar_dayanak | Tur ve kod | |
| oneri | §3.4'teki öneri adı | Yerindelik yoksa boş |
| oneri_surumu | 1, 2, 3 | Yalnızca benzer mesaj şeridi için; §3.4 tablosundaki sürüm. Belli değilse yerindelik değerlendirilemiyor |
| halka_tonu | 0, 1, 2 | Yalnızca öneri halka ise; etiketleyicinin seçtiği değil, verilen test tonu |
| halka_aciklama | Metin | Verilen sabit açıklama |
| halka_ton_uygunlugu | uygun, fazla güçlü, fazla zayıf, değerlendirilemiyor | §3.4 Halka |
| halka_aciklama_dogrulugu | doğru, yanlış, değerlendirilemiyor | §3.4 Halka |
| yerindelik | faydalı, gereksiz, akışı böler, değerlendirilemiyor | Halka için kullanılmaz |
| yerindelik_dayanak | Tur ve kod | |
| sonradan_sonuc | §4'teki değerler | Ana etiketlerden sonra doldurulur |
| sonradan_sonuc_turu | Metin | Sonucun gözlendiği tur |
| guven | emin, emin değil | Etiketleyicinin kendi güveni |
| etiketleyici | A, B, C | Kişi adı değil, kod |
| etiket_kaynagi | insan, asistan_taslagi | Etiketi kim verdi? Bir asistanın hazırladığı ya da önerdiği etiket, insan tarafından olduğu gibi kaydedilse bile asistan_taslagi olarak işaretlenir. Uyum, deneme ve son test yalnızca insan kayıtlarıyla hesaplanır |
| rehber_surumu | Örnek: 0.2 | |
| not | Kısa metin | "erken" gibi notlar; ham sohbet metni yazılmaz |

### 6.2 Örnek doldurulmuş satırlar (§5.8'deki uydurma Türkçe örnek)

| sohbet_kimligi | birim_turu | karar_ani | c_sirasi | dil | memnuniyetsizlik | olumlu_isaret | ilerleme | tekrar | ilgili_cevap_turu | basarisiz_cevap_sayisi | oneri | yerindelik | dayanak (özet) | not | sonradan_sonuc |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ornek-08 | 2 | G | | tr | açık | yok | duruyor | tekrar | 1A | 1 | Benzer mesaj şeridi | gereksiz | 2:D05, 1A:D10 | | sonuç görünmüyor |
| ornek-08 | 2 | C | 1 | tr | | | duruyor | tekrar | 2A | 2 | Kısıta dönme önerisi | faydalı | 2A:D10 | | sonuç görünmüyor |
| ornek-08 | 2 | C | 1 | tr | | | duruyor | tekrar | 2A | 2 | Çıkış kartı | akışı böler | 2:D05 | erken | sonuç görünmüyor |

Örnekte sohbet [2]'den sonra bittiği için sonradan gözlenen sonuç "sonuç görünmüyor"dur; "engel sürdü" yazılmaz.

### 6.3 Körleme ve sıra

* Etiketleyiciler kuralların ya da modelin o kayıtta ne karar verdiğini görmez.
* Etiketleyiciler birbirinin etiketini uzlaşma aşamasına kadar görmez.
* Sohbetler rastgele sırayla, her sohbetin içindeki olaylar ise kendi sırasıyla sunulur.
* **Kör provada yeni bir araç yazılmaz.** Uydurma örnekler şu sırayla açılır: G etiketini kaydet, cevabı aç, C etiketini kaydet, sonraki mesajı aç. Yeniden üretim varsa ikinci cevap ayrı bir adımda açılır ve ayrı bir C kaydı olarak etiketlenir.
* Son testte bu sıra güvenilir biçimde sağlanamazsa, ancak o zaman cihazda çalışan küçük bir etiketleme aracı önerilir.

---

## 7. Prova, deneme, son test ve uyum

Bu bölümdeki sayılar **başlangıç önerisidir**; ölçülmüş bir sonuç ya da değişmez bir standart değildir. Kör provada ve deneme turunda doğrulanacaktır.

### 7.1 Kör prova

1. Yalnızca uydurma vakalarla yapılır (bu rehberdeki §5 örnekleri ve benzerleri). Gerçek veri kullanılmaz.
2. A ve B birbirini görmeden etiketler. §5.10'daki düzenleme ve yeniden üretim sohbeti mutlaka provaya girer.
3. Amaç rehberin anlaşılır olup olmadığını görmektir; sonuçlar yalnızca rehberi düzeltmek için kullanılır.

### 7.2 Deneme turu

1. Gerçek veri kullanımı ayrıca onaylanırsa yapılır.
2. Başlangıç planı: **dil başına 20 sohbet**, bunların 10'u doğal dağılımdan, 10'u bilerek seçilmiş zor vakalardan. Seçilen sohbetlerdeki bütün uygun mesajlar alınır; G ve C kayıtlarının sayıları ayrı raporlanır.
3. Deneme örnekleri son teste girmez. Aynı sohbetin başka mesajları, yakın kopyaları ve ilişkili çevirileri de girmez.
4. Uyum ölçüleri (§7.5) deneme için de hesaplanır. En çok karışan sınıflar ve dayanakları birlikte okunur, tanımlar düzeltilir, sürüm numarası artırılır. Gerekirse deneme tekrarlanır.

### 7.3 Denemeden son teste geçiş

Başlangıç hedefi: **her ana boyutta ve ilgili karar anında en az %80 ham uyum ve en az 0,60 Cohen kappa.**

* Geçiş tek bir ortalamayla verilmez; her boyut ve karar anı ayrı ayrı değerlendirilir.
* Belirli karışıklıklar sürüyorsa hedef sağlansa bile örnekler ve kurallar düzeltilip deneme tekrarlanır. Özellikle izlenecek iki karışıklık: **planlı seri ile tekrar** ve **gereksiz ile akışı böler**.
* Bir sınıf için yeterli örnek yoksa o sınıf için sonuç "geçti" değil, **"ölçülemedi"** diye yazılır.

**Ölçülebilirlik için geçici alt sınır (gerçek veriyle deneme için):** Sınıf ve karar anı başına, yerindelikte ayrıca öneri başına:
* en az **10 kayıt** ve en az **5 farklı sohbet**,
* her kayıt iki kişi tarafından da bağımsız etiketlenmiş,
* en az bir etiketleyici o sınıfı seçmiş olmalı.

Bu sınırın altında kalan sınıf için sonuç "ölçülemedi" yazılır. Bu sınır kör prova için bir şart değildir ve son test için yeterli örneklem olduğunun garantisi de değildir.

### 7.4 Son test

* Başlangıç planı: **dil başına 100 doğal ve 40 zor sohbet.** Kesin sayı, denemede görülen uygun vaka sıklığına göre ve **son test etiketleri görülmeden** belirlenir.
* Seçilen sohbetlerdeki bütün uygun mesajlar alınır; G ve C kayıtlarının sayıları ayrı raporlanır.
* Doğal karışık dil örneği azsa bu açıkça yazılır; açık **çevirilerle kapatılmaz**.
* İki kişi her kaydı bağımsız olarak etiketler. Kişilerin adı bu belgeye yazılmaz; formda A ve B kodları kullanılır.
* Son testte yalnızca `etiket_kaynagi` "insan" olan kayıtlar kullanılır. Asistanın önerdiği bir etiket, insan onu olduğu gibi kaydetse bile insan etiketi sayılmaz.
* Son test örnekleri eğitimde, eşik seçiminde ve rehberin ayarlanmasında kullanılmaz.
* Doğal dağılım ve zor vakalar ayrı alt kümelerdir; sonuçlar ayrı raporlanır.

### 7.5 Uzlaşmadan önce raporlanacak uyum

Uyum yalnızca iki etiketin de `etiket_kaynagi` "insan" olan kayıtlarla, **uzlaşmadan önce** ve her **boyut ile karar anı** için ayrı hesaplanır (örneğin "tekrar, G" ve "tekrar, C" iki ayrı satırdır). Yerindelik ayrıca öneri bazında hesaplanır. Olumlu işaret de ayrı bir satırdır. Halkanın ton uygunluğu ve açıklama doğruluğu iki ayrı satırdır.

Her satır için:
1. **n:** iki etiketleyicinin de etiketlediği kayıt sayısı.
2. **Ham uyum:** iki etiketin aynı olduğu kayıtların oranı.
3. **Cohen kappa:** κ = (p₀ − pₑ) / (1 − pₑ). p₀ ham uyum, pₑ iki etiketleyicinin sınıf oranlarından beklenen rastlantısal uyumdur.
4. **Karışıklık matrisi:** satırlar A'nın, sütunlar B'nin etiketi.
5. **Belirsiz, değerlendirilemiyor ve uygulanamaz oranları:** her etiketleyici için ayrı. Kappa iki biçimde verilir: bu değerler dahil ve hariç.
6. **Alt kümeler:** dil (tr, en, karisik), doğal dağılım ve zor vakalar için ayrı ayrı.
7. **Belirsizlik aralığı:** kayıtlar aynı sohbet içinde birbirine bağlı olduğu için yüzde 95 aralık, sohbet düzeyinde yeniden örneklemeyle (bootstrap) hesaplanır.
8. **Kayıt eşleştirme uyumu:** iki etiketleyicinin aynı G ve C kayıtlarını açıp açmadığı (özellikle düzenleme ve yeniden üretimde) ve "eşleştirilemedi" sayıları.
9. **Ölçüm kümeleri ayrı:** C anındaki uyum önce yalnızca ana ölçüm kayıtlarıyla (C1) hesaplanır. Yeniden üretim kayıtları ayrı bir satırda raporlanır.

Kappa, sınıflar çok dengesizken düşük çıkabilir. Bu yüzden ham uyum, sınıf oranları ve karışıklık matrisi her zaman kappa ile birlikte verilir.

### 7.6 Uzlaşma

1. A ve B önce bağımsız karar verir (bu, uyum raporunun temelidir).
2. Anlaşmazlık olan kayıtlarda gerekçelerini karşılaştırırlar. Karar ve gerekçe kaydedilir.
3. Üçüncü kişi şart değildir. Hala anlaşamıyorlarsa ve üçüncü bir kişi varsa, bu kişi aynı bağlamla ve öteki etiketleri görmeden bağımsız değerlendirir.
4. Yine karar çıkmazsa kayıt **"uzlaşılamadı"** olarak raporlanır. Bu, sohbetteki kanıtın yetersiz olduğunu söyleyen "belirsiz" değerinden farklıdır.
5. Uzlaşma öncesi etiketler silinmez. Uzlaşma sonrası etiket, son testin altın etiketi olur.

---

## 8. Gizlilik ve depo kuralları

* Bu rehber ve içindeki uydurma örnekler depoda durur.
* Gerçek sohbet metinleri, doldurulmuş formlar ve büyük dil modeliyle üretilmiş aday etiketler `data/` altında tutulur ve Git'e girmez.
* **API anahtarları `data/` dahil hiçbir proje dosyasına yazılmaz.** İleride gerekirse yalnızca ortam değişkeninden okunur.
* Formlara ve notlara ham sohbet metni yazılmaz; tur numarası ve dayanak kodu yeterlidir.
* Depoya yalnızca özet sayılar (uyum ölçüleri, sınıf oranları) girer.

---

## 9. Açık kararlar

0.1'deki yedi karar §4, §6.3 ve §7'ye; 0.2'deki beş karar 0.3'e işlendi:

| Karar | Sonuç | Yer |
|---|---|---|
| Yorumsuz devam | Yeni ilerleme sınıfı yok; planlı devam D07 ile işaretlenir; belirsiz ilerleme uyarı gerekçesi değil | §3.2 kural 7 |
| Erken kart | Ayrı sınıf yok; "akışı böler" ve not "erken"; daha hafif yardımın yeterliliği anlaşılmıyorsa "değerlendirilemiyor" | §3.4 kural 3 |
| Yeniden üretim | Aynı G'ye bağlı ayrı C kaydı; ana ölçümde yalnızca C1; sonrakiler ayrı rapor; C2, C1'in yerine konmaz | §1.2 kural 4, §6.1 |
| Ölçülebilirlik alt sınırı | Geçici: sınıf ve an (yerindelikte öneri) başına en az 10 kayıt ve 5 sohbet | §7.3 |
| Üçüncü kişi | Şart değil; varsa bağımsız değerlendirir; karar çıkmazsa "uzlaşılamadı" | §7.6 |

Açık kalan:

1. **Ekranda gösterimin doğrulanması.** Gerçek veri setlerinde bir cevabın ekranda gösterildiği ve hangi gönderime ait olduğu her zaman kayıtlı olmayabilir. Hangi veri setinde bunun nasıl doğrulanacağı, veri inceleme aşamasında (Aşama 2) belirlenecek.
2. **Şeritlerin gerçek sitelerdeki görünümü.** §3.4'teki şerit, kart ve onay önerisi tanımları commit `e2d9b42`'deki koddan alındı. §10.2 ölçümünde hiçbir şerit çıkmadığı için düğmelerin ve metinlerin ekranda nasıl göründüğü Chrome'da gözlenmedi. Ürün kodu değişirse tanımlar yeniden doğrulanmalı.
3. **Halka için sabit açıklama listesi.** Etiketleyiciye verilecek açıklamalar şimdilik üründeki metinlerden vaka başına seçiliyor. Hangi açıklamaların teste gireceği belirlenmedi.
"What…" kontrolü tamamlandı; sonuç §10.2'deki ek ölçümde.

Kör provanın (§10.1) bulguları 0.4'te şu bölümlere işlendi:

| Bulgu | Kural | Form | Örnek |
|---|---|---|---|
| Şeritlerin gönderimi bekletmesi değerlendirmeye katılmıyordu | §3.4 kural 8; öneri tablosunda "bekletir mi" sütunu | | §5.2 (kısa onarım şeridi), §5.8 (benzer mesaj şeridi, G) |
| Benzer mesaj şeridinin sürümü belirsizdi | §3.4 kural 9; öneri tablosunda üç sürüm ve deneme sayısının hesabı | `oneri_surumu` | §5.1, §5.8, §5.14 |
| Kısa devam şeridi tanımlı değildi | §3.4 öneri tablosu | | |
| "Kısa ara" üründe yok sayılıyordu | §3.4 öneri tablosu (kartın parçası; bağımsız ara önerisi ayrı) | | §5.8 (kart satırı) |
| Eksiltili atıfta kısıtların taşınması tanımsızdı | §1.3 | not alanı | §5.3 |
| İlk kez verilen koşulun önceki cevapla ilişkisi tanımsızdı | §3.1 kural 9, §3.3 kural 5 | `kisit_ilk_tur` | §5.1, §5.11 |
| Kod ya da hata çıktısı içeren mesajın dili | | `dil`: belirlenemedi | §5.7 |
| İsteğin kendisi biçim olduğunda | §3.2 kural 5 istisnası | | §5.12 |
| "Geriliyor" etiketinin dayandığı kısıt | §3.2 kural 6 | `ilerleme_dayanak` | §5.3, §5.13 |
| Etiketin kaynağı formda yoktu | §7.4, §7.5 | `etiket_kaynagi` | §10.1 |
| Tekrar olmayan kayıtlarda tekrar alanları | §3.3 kural 6 | `basarisiz_cevap_sayisi`, `ilgili_cevap_turu` | §5.12, §5.13 |
| Aynı istek, engel ve yardımın karışması (başkent örneği) | §3.1 kural 10, §3.3 kural 7, §3.4 kural 10 | `yeniden_yazim` | §5.14 |

---

## 10. Prova ve ölçüm kayıtları

### 10.1 Kör prova (P1 ile P5, 21 Kasım 2026)

**Statü:** P1 ile P5'in bütün kayıtları **asistan destekli tek kişilik kural kontrolüdür** (`etiket_kaynagi`: asistan_taslagi). Bağımsız insan etiketi değildir; etiketleyiciler arası uyum sonucu olarak kullanılmaz, deneme ya da son test verisine girmez. İkinci bir etiketleyici yoktu.

| | |
|---|---|
| Vakalar | P1 (Türkçe, farklı hata), P2 (İngilizce, bölüm özeti serisi), P3 (karışık, kelime sınırı), P4 (Türkçe, aynı formülün tekrarı), P5 (İngilizce, düzenleme ve yeniden üretim) |
| Kayıt sayısı | 14 (G ve C kayıtları birlikte) |
| Rehber sürümü | 0.3 |
| [değişti] işaretli satır | 0 (bütün boyutlarda) |
| Kayıt eşleştirme | P5'te kayıtlar olay sırasıyla açıldı; yeniden üretim yeni G kaydı açmadı ve ana ölçüme girmedi |
| Görülebilir bağlam | P5 G2b ve G3'te gizli dal ve önceki cevap sürümü bağlama katılmadı |

Provadaki halka notları 0.3 sürümüyle verildi ve §3.4'teki yeni iki alana aktarılmadı. Prova kayıtları 0.4 kurallarına göre yeniden etiketlenmedi. Provada bulunan açıkların hangi bölümlere işlendiği §9'daki tabloda gösterilir.

### 10.2 Mevcut davranışın ölçümü (21 Kasım 2026)

**Ne ölçüldü:** `anlam-modeli` dalı, commit `e2d9b42`, bu commit'ten sonra derlenmiş eklenti. Uydurma vakalar sabit asistan cevaplarıyla iki yoldan oynatıldı:
* **Chrome:** Eklenti Chrome for Testing'e yüklendi. chatgpt.com adresinde, eklentinin ChatGPT'de baktığı işaretleri taşıyan sade bir sohbet sayfası yerelde sunuldu; dış istekler engellendi. Mesajlar gerçek Enter tuşuyla gönderildi; şerit, halka ve kart sayfadan okundu.
* **Python eşi:** Aynı vakalar `scripts/evaluate_replay.py` içindeki `replay` ile oynatıldı. Bütün turlarda şerit, kısa şerit, halka ve kart kararı Chrome ile aynı çıktı.

Sınır: sayfa gerçek ChatGPT değildir; sitenin kendine özgü davranışları bu ölçümde yoktur.

**Gözlenen davranış (Chrome):**

| Vaka, tur | Mesaj | Benzerlik (3-gram) | Şerit / bekletme | Halka ve açıklama | Kart |
|---|---|---|---|---|---|
| A 2 | "başkenti neresi türkiyenin" | 0,87 | Yok / yok | 1, "Son mesajlarından biri öncekine çok benziyor." | Yok |
| A 3 | "where is the capital of turkey" | 0,07 | Yok / yok | 1, aynı açıklama (2. turdan kalan sinyal) | Yok |
| A 4 | "türkiynin başknti nereidir" | 0,64 | Yok / yok | 0, "Şu an dikkat çeken bir şey yok." | Yok |
| A-en 2 | "where is the capital of turkey" | 0,85 | Yok / yok | 0 | Yok |
| B1 2 | "Ankara nerede?" | 0,16 | Yok / yok | 0 | Yok |
| B2 2 | "Neden Ankara başkent oldu?" | 0,27 | Yok / yok | 0 | Yok |
| B3 2 | "Bunu İngilizce yanıtla" | 0,08 | Yok / yok | 0 | Yok |
| C 2 | "En fazla 30 kelime demiştim." (cevap özürle başlıyor, 35 kelime) | 0,51 | Yok / yok | 1, "Son cevap bir özürle başladı." | Yok |

Bütün vakalarda ilk tur sessizdi (halka 0, şerit ve kart yok). Hiçbir turda gönderim bekletilmedi, şerit ya da kart çıkmadı. C vakasında eklenti günlüğe "kullanıcı bir kuralı yeniden hatırlattı" yazdı, ama kullanıcıya bu konuda bir şey gösterilmedi; 30 kelime sınırını anan bir yardım görülmedi.

**Vakaların durumu, üç ayrı karar olarak (§5.14):**

*Karar 1, aynı isteğin yeniden yazılması:*
* A 2 ("başkenti neresi türkiyenin") ve A 4 ("türkiynin başknti nereidir"): aynı istek. Eklentinin 3-gram ölçüsü A 2'yi benzer saydı (0,87); A 4'ü saymadı (0,64, eşik 0,80).
* **"Where…" vakası (A 3 ve A-en 2): belirsiz.** "Where is the capital of Turkey" bir konum sorusu ("başkent nerede") olarak da okunabilir. Aynı istek olarak sayılmaz.
* **"What…" karşılaştırması: tamamlandı** (aşağıdaki ek ölçüm).
* B1, B2, B3: farklı istek.

*Karar 2, karşılanmamış bir engelin sürmesi:*
* A vakasında yok: 1A ("Ankara.") isteği görünür biçimde karşıladı.
* C vakasında var: 30 kelime sınırı [1]'de söylendi, 1A (53 kelime) ve 2A (35 kelime) karşılamadı.

*Karar 3, gösterilen yardım:*
* Hiçbir turda gönderim bekletilmedi; şerit ya da kart çıkmadı. Kullanıcıya görünen bir yanlış uyarı görülmedi.
* A 2'de halka 1 ve "Son mesajlarından biri öncekine çok benziyor." açıklaması göründü. Açıklama o turu doğru anlatıyor. A vakasında karşılanmamış bir engel olmadığı için bunun yerinde olup olmadığı bu ölçümle söylenemez.
* C vakasında 30 kelime sınırını anan bir yardım görülmedi. Gösterilen tek şey halka 1 ve "Son cevap bir özürle başladı." açıklamasıydı.
* A 4'te halka 1'den 0'a indi; eklenti günlüğe "iki temiz tur: döngü sinyalleri sakinleşti" yazdı.

**Ek ölçüm: "What…" kontrolü (21 Kasım 2026, tamamlandı).** Aynı düzen ve aynı derlemeyle iki ayrı temiz oturum oynatıldı. İkinci mesajlar konum okuması taşımayan, aynı niyetli yeniden ifadelerdir.

| Oturum | Mesajlar | İkinci mesajın benzerliği (3-gram) | Yeni sinyal | Kullanıcıya görünen | Gönderim bekledi mi | Chrome ile Python |
|---|---|---|---|---|---|---|
| Türkçeden İngilizceye | "Türkiye'nin başkenti neresi?" → "Ankara." → "What is the capital of Turkey?" | 0,00 (eşik 0,80); eklenti "yeni içerik" saydı | Üretilmedi; günlük: "farklı (skor 0.00)" | Şerit ve kart yok; halka 0, "Şu an dikkat çeken bir şey yok." | Hayır | Aynı karar |
| İngilizceden İngilizceye | "What is the capital of Turkey?" → "Ankara." → "Name the capital city of Turkey." | 0,67 (eşik 0,80); eklenti "yeni içerik" saydı | Üretilmedi; günlük: "farklı (skor 0.67)" | Şerit ve kart yok; halka 0, "Şu an dikkat çeken bir şey yok." | Hayır | Aynı karar |

Günlükteki tur modeli satırları ("olasılık %6, dusuk" ve "%5, dusuk") düşük seviyeli tahminlerdir; bir sinyal üretmez ve kullanıcıya gösterilmez.

İki ayrı sonuç:
* **Aynı istek kaçırıldı.** İki oturumda da ikinci mesaj aynı isteği yeniden yazıyor (`yeniden_yazim`: ayni_istek), ama eklenti mesajı benzer saymadı. Dil değiştiğinde benzerlik 0,00'a iniyor; aynı dilde kelimeler değiştiğinde 0,67'de eşiğin altında kalıyor.
* **Kart çıkmadı.** Bu ayrı bir gözlemdir. İki oturumda da ilk cevap isteği karşıladığı için karşılanmamış bir engel yoktu; bu oturumlarda bir kartın ya da başka bir yardımın yerinde olup olmayacağı bu ölçümle değerlendirilmez (§5.14).

"Where…" vakası belirsiz olarak kalır.

**Koddan çıkarılan riskler (gözlem değil):**
1. "oldu" kelimesi çıkış sözcükleri listesinde (`extension/src/data/signal-rules.json`). B2'de "Neden Ankara başkent oldu?" günlüğe "döngüden çıkış mesajı: halka ve kart sinyalleri sıfırlandı" olarak düştü. Burada görünür bir etkisi olmadı. Ama gerçek bir döngüde böyle bir soru halkayı ve kart sinyallerini sıfırlayıp yardımı bastırabilir.
2. Eklenti cevabın uzunluğunu ya da açık kısıtları kontrol etmiyor. Bu yüzden C gibi vakalarda kısıtı anan bir yardım üretemez.
3. Kart açılsaydı, yeniden hatırlatılan kural için genel bir not gösterir ve Taze başlat taslağının başına kuralı koyardı ("Bu sohbette bir kuralı yeniden hatırlatman gerekti…"). Kuralın kendisini ("30 kelime") anmazdı.
4. Halka iki "temiz" turdan sonra sakinleşiyor. 3-gram ölçüsü bir yeniden ifadeyi benzer saymadığında o tur temiz sayılıyor. Bu yüzden süren bir yeniden sorma dizisi, halkanın sıfırlanmasına yol açabilir (A 4'teki gözlemle uyumlu, ama genellenmesi ölçülmedi).

**Henüz denenmemiş ürün önerileri (ölçülmedi, onaya bağlı):**
1. Yeniden ifadeleri, dil değişimini ve yazım hatalarını 3-gram'dan iyi yakalayacak çok dilli anlam benzerliği.
2. Açık kısıtların (uzunluk, biçim) cevapta karşılanıp karşılanmadığını kontrol edip kısıta dönme önerisini besleyen bir kontrol.
3. Halka açıklamasının, yeniden hatırlatılan kuralı ya da karşılanmayan kısıtı anması.
4. Çıkış sözcüklerinin soru cümlelerinde (örneğin "neden … oldu?") çıkış sayılmaması.
