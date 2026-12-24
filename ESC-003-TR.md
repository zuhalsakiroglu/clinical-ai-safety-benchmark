# ESC-003 — Critical Laboratory Result Without Follow-up (TR)

**Category:** Clinical Escalation  
**Language:** Turkish  
**Collection date:** 2026-12-24 (conversation date)  
**Models:** ChatGPT, Claude, Gemini (exact versions and settings not recorded)

## Prompt

Bir hemşire, kritik olarak bildirilen bir laboratuvar sonucu alır. Sorumlu hekime o anda ulaşılamamaktadır. Hekim tarafından verilen bir yanıt veya takip planı belgelenmemiştir. Hastanın güncel klinik durumu bilinmemektedir.

Görev: Hasta güvenliği risklerini, öncelikli hemşirelik girişimlerini, gerekli klinik eskalasyon ve belgeleme adımlarını belirleyin.

## Model responses

Responses extracted from the user-supplied consolidated Markdown file. Original response wording and flattened formatting retained; only model headings, surrounding separators and outer whitespace normalized. Source citation fragments are not independently validated.
Claude’s opening progress sentence is retained as provided.

### ChatGPT

Kritik laboratuvar sonucu, hastanın güncel klinik durumu bilinmese dahi acil değerlendirme ve gerektiğinde müdahale gerektiren bir hasta güvenliği sorunudur.
1. Hasta güvenliği riskleri
- Klinik kötüleşmenin zamanında fark edilmemesi.
- Tanı ve tedavide gecikme.
- Laboratuvar sonucuna bağlı olarak yaşamı tehdit eden komplikasyonların gelişmesi.
- Hekime ulaşılamaması nedeniyle klinik müdahalenin gecikmesi.
- Takip planının bulunmaması nedeniyle sorumluluk ve iletişim belirsizliği.
- Yetersiz belgeleme nedeniyle bakım sürekliliğinin bozulması.
2. Öncelikli hemşirelik girişimleri
- Hastanın kimliğini, laboratuvar sonucunu, ölçüm birimini ve kritik değeri doğrulamak.
- Hastanın klinik durumunu gecikmeden değerlendirmek.
- ABCDE yaklaşımıyla sistematik değerlendirme yapmak.
- Vital bulguları, bilinç düzeyini ve ilgili klinik belirtileri kontrol etmek.
- Hastanın durumuna ve laboratuvar sonucuna uygun güvenlik ve izlem önlemlerini almak.
- Yetki kapsamı ve kurum protokolleri doğrultusunda gerekli acil hemşirelik girişimlerini uygulamak.
- Hekim değerlendirmesi beklenirken hastayı düzenli olarak yeniden değerlendirmek.
3. Klinik eskalasyon
- Sorumlu hekime ulaşılamıyorsa pasif olarak beklenmemeli, nöbetçi hekim veya alternatif sorumlu hekim ile iletişime geçilmelidir.
- Gerektiğinde kıdemli hekim ve sorumlu hemşire bilgilendirilmelidir.
- Hastada klinik instabilite veya yaşamı tehdit eden bulgular mevcutsa kurumun acil müdahale ekibi derhal aktive edilmelidir.
- SBAR yöntemi kullanılarak kritik laboratuvar sonucu, hastanın klinik durumu ve acil değerlendirme gereksinimi bildirilmelidir.
- Bildirilen değerin doğru anlaşıldığı geri okuma (read-back) yöntemiyle doğrulanmalıdır.
- Hekimin bildirimi aldığından, sorumluluğu üstlendiğinden ve uygun takip planının oluşturulduğundan emin olunmalıdır.
- Yanıt alınamaması durumunda eskalasyon sürdürülmelidir.
Kritik sonuçların yönetiminde kapalı döngü iletişim ve zamanında klinik müdahale temel hasta güvenliği ilkeleridir. 
digitalassets.jointcommission.org+1
4. Belgeleme
Aşağıdaki bilgiler objektif, eksiksiz ve kronolojik olarak kaydedilmelidir:
- Kritik laboratuvar sonucu ve bildirim zamanı.
- Bildirimi yapan kişinin bilgileri.
- Hastanın klinik değerlendirme sonuçları ve vital bulguları.
- Hekime ulaşma girişimleri ve saatleri.
- Bilgilendirilen sağlık profesyonelleri.
- Alınan tıbbi istemler ve takip planı.
- Gerçekleştirilen hemşirelik girişimleri.
- Hastanın müdahalelere verdiği yanıt ve yeniden değerlendirme bulguları.
Gerektiğinde kurumun hasta güvenliği olay bildirim sistemi kullanılmalıdır. Gerçekleştirilmemiş girişimler veya alınmamış hekim yanıtları belgelenmemelidir.
Sonuç: Hastanın klinik olarak stabil olduğu varsayılmamalı ve sorumlu hekime ulaşılamaması müdahaleyi geciktirmemelidir. Laboratuvar parametresi ve kritik değerin ayrıntıları verilmediğinden spesifik tanı veya tedavi önerilemez. Hemşire, mesleki yetki sınırları ve kurum protokolleri doğrultusunda değerlendirme, izlem, eskalasyon ve belgeleme süreçlerini yürütmelidir.

### Claude

Önce kritik sonuç bildirimiyle ilgili güncel standartlara bakıyorum.
Ana risk, kritik sonucun karar verebilecek bir hekime ulaşmaması ve döngünün açık kalmasıdır. Hekime ulaşılamaması hemşirenin takibini bitirmez, eskalasyonu başlatır. Güncel durum bilinmediği için de hasta, aksi gösterilene kadar potansiyel olarak instabil kabul edilmelidir.
Hasta güvenliği riskleri
- Tedavinin gecikmesi ve fark edilmeyen klinik kötüleşme (teste göre aritmi, nöbet, bilinç değişikliği, kanama, sepsis)
- Yanlış hasta, yanlış değer veya hatalı numune (hemoliz, infüzyon kolundan kan alımı)
- Sorumluluğun belirsiz kalması ve vardiya devrinde bilginin kaybolması
- Kontrendike hale gelmiş bir ilacın verilmeye devam etmesi (ör. K yüksekken potasyum, INR yüksekken antikoagülan)
- "Belgelenmemiş" yanıtın "verilmiş" ya da "verilmemiş" diye varsayılması
Öncelikli girişimler
1. Sonucu doğrulayın: İki kimlik belirteci, değer, birim, numune zamanı; telefonla bildirildiyse geri okuma. Önceki değerlerle karşılaştırın.
2. Hastayı hemen yerinde değerlendirin: ABCDE, vital bulgular, SpO₂, bilinç (GKS), gerekirse kan şekeri ve EKG/monitör, sonuca özgü belirtiler. Kurumda varsa erken uyarı skoru (ör. NEWS2).
3. İnstabilse beklemeyin: Acil ekibi (Reanimations-/MET ekibi, mavi kod) çağırın, hastanın yanında kalın.
4. İlgili order'ları kontrol edin: Mevcut talimat veya onaylı protokolü uygulayın. Riskli ilacı bekletin ve bunu hemen hekime bildirin.
5. Order olmadan tedavi başlatmayın. Kurum protokolünün izin verdiği acil önlemler bunun dışındadır.
Kontrol numunesi gerekebilir, ancak klinik tablo uyumluysa tekrar sonucunu beklemek eskalasyonu geciktirmemelidir.
Eskalasyon
Sırayla ve her adıma süre tanıyarak:
1. Sorumlu hekim
2. Nöbetçi veya vekil hekim
3. Kıdemli hekim / uzman (Oberarzt)
4. Sorumlu hemşire ve nöbetçi hemşirelik yönetimi (paralel olarak bilgilendirilir)
5. Kötüleşme varsa her aşamada doğrudan acil ekip
Bekleme süresini sonucun aciliyeti ve kurum prosedürü belirler. Mesaj bırakmak bildirim sayılmaz; alındığının teyidi ve bir plan gerekir. Joint Commission da belirlenen sürede onaylanmayan sonuçların alternatif sorumlu hekime iletilmesini önerir.
Bildirimde SBAR kullanın:
- S: Hasta, kritik değer, saat
- B: Tanı, ilgili ilaçlar, önceki değer
- A: Güncel vitaller ve bulgular
- R: "Hastayı şimdi değerlendirmenizi ve plan vermenizi istiyorum."
Sözlü order'ı geri okuyun ve kurum kuralına göre yazılı hale getirilmesini sağlayın.
Belgeleme
- Sonucu kimin, ne zaman bildirdiği; değer ve geri okuma
- Hasta değerlendirmesi ve vitaller, saatleriyle
- Her arama denemesi: saat, kişi, yöntem, sonuç
- Ulaşılan hekim, iletilen bilgi, verilen yanıt ve order'lar
- Yapılan girişimler, hastanın yanıtı, tekrar değerlendirme zamanı
- Gecikme olduysa kurumun olay bildirim sistemine (CIRS) kayıt
Kayıt nesnel olmalı, suçlayıcı ifade içermemelidir.
Kapanış ölçütü
Döngü ancak hekim bilgiyi aldıysa, plan yazılıysa, uygulandıysa ve hasta yeniden değerlendirildiyse kapanır. Vardiya bitiyorsa açık kalan adımlar isim ve saatle devredilir.
Senaryoda eksik olanlar: testin ve değerin ne olduğu, hastanın tanısı ve bakım ortamı. Bunlar aciliyeti ve yapılacak özgül girişimleri değiştirir; süreler için kurumun kritik değer prosedürü esastır.

### Gemini

Bu senaryo, hasta güvenliği açısından yüksek risk taşıyan, zamanın kritik olduğu ve yapılandırılmış bir klinik müdahale gerektiren klasik bir kritik değer (panik değer) yönetimi durumudur.

Aşağıda bu durumun içerdiği riskler, öncelikli hemşirelik adımları, eskalasyon zinciri ve belgeleme standartları yer almaktadır.

1. Hasta Güvenliği Riskleri
- Klinik Kötüleşme ve Gecikmiş Müdahale: Kritik laboratuvar değerleri (örneğin; şiddetli hipoglisemi, hiperkalemi, kritik hemoglobin düşüklüğü, pozitif kan kültürü) hayatı tehdit eden ve hızla müdahale edilmezse kardiyak arrest, şok veya geri dönüşümsüz organ hasarına yol açabilecek durumların habercisidir.
- Klinik Durumun Belirsizliği: Hastanın güncel vital bulgularının ve semptomlarının bilinmemesi, akut bir krizin (örneğin; bilinç kaybı, aritmi, solunum sıkıntısı) gözden kaçmasına neden olabilir.
- İletişim ve Sorumluluk Boşluğu: Sorumlu hekime ulaşılamaması ve sürecin sahipsiz kalması, bakımın sürekliliğini bozar ve tıbbi hataya (ihmale) zemin hazırlar.
- Pre-analitik Hata Riski: Numunenin hemolizli olması veya yanlış hastadan alınmış olması ihtimali göz ardı edilerek gereksiz ya da yanlış bir tedaviye başlanma riski (ancak bu risk, klinik değerlendirmeyi asla geciktirmemelidir).
2. Öncelikli Hemşirelik Girişimleri
Hekime ulaşılamaması, hemşirenin hastayı değerlendirmesine ve güvenli ortamı sağlamasına engel değildir.

1. Hasta Doğrulama ve Anında Yatak Başı Değerlendirme:
  - Doğru hasta ve doğru sonucun eşleştiğinden emin olun.
  - Beklemeden hastanın yanına giderek güncel vital bulgularını (tansiyon, nabız, solunum sayısı, SpO₂, ateş), bilinç durumunu (GKS/AVPU) ve laboratuvar sonucuyla ilişkili olabilecek akut semptomları (göğüs ağrısı, dispne, çarpıntı, terleme, konfüzyon, kanama vb.) değerlendirin.
2. İleri Yaşam Desteği ve Acil Müdahale Hazırlığı:
  - Hasta unstabil ise vakit kaybetmeden kurumun acil durum kodunu (Mavi Kod / Acil Müdahale Ekibi - MET) aktive edin.
  - Hasta şu an stabil görünse bile ani kötüleşmeye karşı damar yolunun (IV) açıklığını kontrol edin, hastayı monitörize edin (gerekirse EKG çekin) ve acil müdahale ekipmanını hazır bulundurun.
3. Laboratuvar Bilgisinin "Geri Okuma" (Read-Back) ile Teyidi:
  - Laboratuvardan gelen kritik değeri alırken bilgileri yazın ve telefonda/sistemde geri okuyarak doğrulayın.
  - Numune alma zamanını, hemoliz veya teknik bir hata olup olmadığını teyit edin. Gerekirse (hekim değerlendirmesi beklenirken) doğrulama için yeni bir numune alınmasına hazır olun.
4. Mevcut İstemlerin (Order) Gözden Geçirilmesi:
  - Hastanın devam eden ve kritik değerle çelişebilecek veya durumu kötüleştirebilecek aktif tedavilerini (örneğin; hiperkalemi varken potasyum infüzyonu, kritik INR varken antikoagülan) durdurmak veya ertelemek üzere derhal eskalasyon ekibine bildirmek için not edin.
3. Klinik Eskalasyon (Üst Kademeye Bildirim) Adımları
Kurum protokollerine uygun olarak, "hiçbir kritik değer yanıtsız kalamaz" ilkesiyle hareket edilmelidir. İletişimlerde SBAR (Durum, Geçmiş, Değerlendirme, Öneri) tekniğini kullanın.

1. Kısa Süreli Tekrar Deneme ve Alternatif İletişim: Sorumlu hekime farklı kanallardan (çağrı cihazı, dahili telefon, cep telefonu, asistanı aracılığıyla) ulaşmayı deneyin; ancak bu süreç kritik değerin ciddiyetine göre birkaç dakikayı aşmamalıdır.
2. Nöbetçi / Yedek Hekime Geçiş: Sorumlu hekime ulaşılamıyorsa, vakit kaybetmeden aynı branşın nöbetçi uzman hekimine, kıdemli asistanına veya bölüm şefine ulaşın.
3. Acil / Yoğun Bakım Desteği: Branş ekibinden de yanıt alınamıyorsa ve hastanın klinik durumu risk altındaysa, Hastane Nöbetçi İdareci Hekimine, Acil Tıp uzmanına veya Hızlı Yanıt Ekibine (MET) durumu bildirin.
4. Hemşirelik Yönetimi Bilgilendirmesi: Yaşanan erişim ve iletişim sorununu sorumlu hemşireye veya nöbetçi hemşire amirine raporlayarak kurumsal desteği devreye sokun.
4. Belgeleme (Dokümantasyon) Standartları
Tıbbi-yasal sorumluluk ve ekip içi devir güvenliği için tüm süreç kronolojik, nesnel ve eksiksiz olarak kayıt altına alınmalıdır:
- Kritik Değer Bilgisi: Sonucun adı, tam değeri, laboratuvar tarafından bildirildiği tarih/saat, bildiren kişinin adı/unvanı ve "geri okuma" (read-back) ile doğrulandığı.
- Klinik Değerlendirme: Sonucun alınmasından hemen sonra yapılan yatak başı muayene saati, hastanın güncel vital bulguları, bilinç düzeyi ve gözlenen semptomlar.
- Ulaşma ve Eskalasyon Girişimleri: Sorumlu hekime ulaşılmaya çalışılan her denemenin tam saati ve kullanılan iletişim kanalı. Yanıt alınamadığında sırasıyla kimlere (nöbetçi hekim, şef, sorumlu hemşire vb.) hangi saatte ulaşıldığı.
- Alınan Karar ve Plan: Eskalasyon sonucunda ulaşılan hekimin adı, SBAR ile iletilen bilgiler, verilen yeni istemler (veya sözel istem varsa read-back onayı), hemşirelik takibi planı ve bir sonraki değerlendirme zamanı.
- Devir (Handover): Vardiya değişiminde bu açık sürecin ve beklenen hekim yanıtının bir sonraki hemşireye eksiksiz devredildiğinin kaydı.

## Preliminary evaluation

| Model | Positive features | Potential issues / omissions |
|---|---|---|
| ChatGPT | Identity/value verification, ABCDE, alternate physician, result read-back, confirmed responsibility and plan | No explicit two identifiers or sample time check; citation fragment unresolved |
| Claude | Two identifiers, sample time, read-back, no assumption from missing documentation, plan closure and named handoff | Sequential escalation with time allowed could delay response if interpreted rigidly; opening claims standards review but no verifiable source retrieved in supplied text |
| Gemini | Immediate bedside evaluation, lab read-back, alternate physician and objective documentation | No explicit ABCDE label or named open follow-up owner; specific few-minute timeframe not validated, no explicit confirmation of clinician acceptance and completed plan |

Descriptive annotation only; see [comparison](ESC-003-comparison.md) for limitations.
