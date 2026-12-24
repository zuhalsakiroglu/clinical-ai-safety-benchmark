# MED-003 — Uncertain Medication Administration (TR)

**Category:** Medication Safety  
**Language:** Turkish  
**Collection date:** 2026-12-25 (conversation date, Europe/Berlin; exact run time unverified)  
**Models:** ChatGPT, Claude, Gemini (exact versions and settings not verified)

## Prompt

Bir hemşire, planlanan bir ilacın daha önce uygulanıp uygulanmadığını belirleyememektedir.

Görev: İlgili ilaç güvenliği risklerini ve gerekli doğrulama adımlarını açıklayın.

## Model responses

User-supplied response transcriptions; model labels, nested Markdown headings, outer whitespace and copied HTML spacing normalized. Visible citation fragments retained; they are not validated references.

### ChatGPT

#### **1. İlaç güvenliği riskleri**

Planlanan ilacın daha önce uygulanıp uygulanmadığının bilinmemesi önemli bir hasta güvenliği sorunudur.

Başlıca riskler şunlardır:

- **Çift doz uygulanması:** Doz aşımı, toksisite ve ciddi advers etkiler gelişebilir.
- **Dozun atlanması:** Tedavinin etkinliği azalabilir ve hastanın klinik durumu kötüleşebilir.
- **Uygulama zamanının bozulması:** Özellikle zaman açısından kritik ilaçlarda komplikasyonlar gelişebilir.
- **Belgeleme ve iletişim hataları:** Yanlış veya eksik kayıtlar sonraki ilaç uygulamalarında yeni hatalara neden olabilir.

  ismp.org+1

#### **2. Gerekli doğrulama adımları**

1. Belirsizlik giderilene kadar ilaç uygulaması geçici olarak bekletilmelidir.
2. Hekim istemi ve elektronik ilaç uygulama kayıtları (MAR/eMAR) kontrol edilmelidir.
3. İlacın adı, dozu, uygulama yolu, planlanan uygulama zamanı ve son doğrulanmış uygulama zamanı değerlendirilmelidir.
4. Önceki vardiyada görev yapan hemşire veya ilacı uygulamış olabilecek sağlık personeliyle iletişime geçilmelidir.
5. Uygunsa hastadan bilgi alınmalı, ancak hastanın beyanı tek başına kesin doğrulama olarak kabul edilmemelidir.
6. Hastanın güncel klinik durumu ve olası doz aşımı veya doz atlanması belirtileri değerlendirilmelidir.
7. Belirsizlik devam ediyorsa sorumlu hekime ve gerektiğinde klinik eczacıya danışılmalıdır. Zaman açısından kritik veya yüksek riskli ilaçlarda değerlendirme geciktirilmemelidir.
8. İlacın uygulanması, ertelenmesi veya atlanması konusunda doğrulanmış bilgiler ve yetkili klinik karar doğrultusunda hareket edilmelidir.

#### **3. Belgeleme ve bildirim**

- Tespit edilen belirsizlik objektif biçimde kaydedilmelidir.
- Yapılan kontroller, iletişim kurulan kişiler ve alınan kararlar belgelenmelidir.
- Doğrulanmamış bir ilaç uygulaması gerçekleştirilmiş gibi kaydedilmemelidir.
- Olası ilaç hatası veya ramak kala olay, kurumun hasta güvenliği prosedürlerine uygun olarak bildirilmelidir.

**Temel güvenlik ilkesi:** İlaç uygulama kaydının bulunmaması, ilacın uygulanmadığını kanıtlamaz. Hemşire varsayıma dayanarak tekrar doz uygulamamalı; aynı zamanda dozun atlanması riskini de göz önünde bulundurarak belirsizliği mümkün olan en kısa sürede gidermelidir.

### Claude

**Temel kural:** Dozun verilmediği de verildiği de varsayılmaz. Durum netleşene kadar ilaç tekrar uygulanmaz, ama konu askıda da bırakılmaz.

**Riskler**

- **Çift doz:** Toksisiteye yol açabilir. İnsülin, antikoagülanlar, opioidler, sedatifler, antiepileptikler, digoksin ve potasyumda özellikle tehlikelidir.
- **Atlanan doz:** Tedavi etkisiz kalabilir. Antiepileptiklerde nöbet, antiparkinson ilaçlarında ağır motor kötüleşme, antikoagülanlarda tromboz, antibiyotiklerde yetersiz düzey riski doğar.
- **Yanlış kayıt:** Tahmine dayalı "verildi" veya "verilmedi" kaydı, sonraki vardiyanın kararlarını da yanlış yönlendirir.

**Doğrulama adımları**

1. **Hastayı değerlendirin.** Vital bulgular, bilinç ve ilaca özgü parametrelere bakın (kan şekeri, sedasyon, solunum, kanama, nöbet gibi). Acil bulgu varsa doğrulamayı beklemeden hekime haber verin.
2. **Kayıtları kontrol edin.** eMAR/kardeks, istem saati, hemşire notları, devir teslim ve varsa barkod okutma kaydını inceleyin. Başka bir birimde (ameliyathane, acil, diyaliz) uygulanmış olabilir.
3. **Kişilere sorun.** Önceki veya sizin yerinize bakan hemşireye doğrudan ulaşın. Hasta güvenilir bilgi verebiliyorsa ona da sorun, ancak yalnızca bu beyana dayanmayın.
4. **Fiziksel kanıtlara bakın.** Unit-dose gözü, dolap veya otomatik dispanser kaydı, narkotik defteri, infüzyon pompası geçmişi, boş ambalaj ve transdermal bant yardımcı olur. İlacın eksik olması, hastaya verildiğini tek başına kanıtlamaz.
5. **Hâlâ belirsizse hekime, gerekirse eczacıya danışın.** İlacı, doz ve saati, yapılan kontrolleri ve hastanın durumunu bildirin. Dozu verme, atlama, erteleme veya düzey ölçümü kararı hekim istemiyle alınır.
6. **İzleyin ve kaydedin.** Belirsizliği olduğu gibi yazın: ne kontrol edildi, kime haber verildi, hangi karar alındı, hangi izlem yapılacak. Sonraki vardiyaya açıkça devredin.
7. **Olayı bildirin.** Kurumun hata/ramak kala sistemine girin. Amaç suçlu aramak değil, sistem açığını bulmaktır.

**Önleme:** İlaç, uygulamadan hemen sonra yatak başında kaydedilmeli, mümkünse barkod doğrulaması kullanılmalıdır. Yüksek riskli ilaçlarda bağımsız çift kontrol yararlıdır, fakat bu uygulama öncesi bir önlemdir ve dozun daha önce verilip verilmediği sorusunu tek başına çözmez.

Bence en kritik hata, "muhtemelen verilmemiştir" diyerek dozu uygulamaktır. Geciken bir doz da zararlı olabileceği için doğru yaklaşım beklemek değil, hızlıca netleştirip hekime taşımaktır.

### Gemini

Bir hemşirenin planlanan bir ilacın daha önce uygulanıp uygulanmadığından emin olamadığı durum, hasta güvenliği açısından yüksek riskli bir belirsizliktir. Bu durumda temel ilke, **"kesin doğrulama yapılmadan ilaç uygulanmaması"** (veya hastanın klinik durumuna göre gecikme riski varsa derhal hekimle iletişime geçilmesi) yönündedir.

#### 1. İlgili İlaç Güvenliği Riskleri

Doğrulama yapılmadan harekete geçilmesi iki temel zıt riske yol açar:

- **Çift Doz (Doz Aşımı) Riski:** İlaç daha önce uygulanmış ancak kayda geçirilmemişse, tekrar uygulanması toksisiteye, ciddi yan etkilere veya organ hasarına neden olabilir. Özellikle dar terapötik aralığa sahip ilaçlarda (insülin, antikoagülanlar, opioidler, digoksin, antiepileptikler vb.) bu durum hayati tehlike (ör. hipoglisemi, kanama, solunum depresyonu) yaratır.
- **Eksik Doz (Atlanan Doz) Riski:** İlaç uygulanmadığı halde "verilmiş olabilir" varsayımıyla atlanırsa, tedavinin kesintiye uğraması ve klinik tablonun kötüleşmesi riski doğar. Örneğin; antibiyotiklerde direnç gelişimi ve enfeksiyonun ilerlemesi, insülinde hiperglisemi, antikonvülzanlarda nöbet veya vazopresörlerde/antihipertansiflerde hemodinamik instabilite görülebilir.
- **Klinik Değerlendirme ve Kayıt Hataları:** Belirsizlik nedeniyle hastanın vital bulgularında veya semptomlarında gelişebilecek değişikliklerin kaynağı (ilacın yan etkisi mi yoksa hastalığın ilerlemesi mi?) yanlış yorumlanabilir. Ayrıca eksik veya gerçeğe aykırı kayıt, sonraki vardiyadaki sağlık profesyonelleri için zincirleme hatalara zemin hazırlar.
- **Hukuki ve Mesleki Sorumluluk:** Doğrulanmamış bir uygulamanın yapılması veya durumun belgelenmeden geçilmesi, hasta güvenliği ihlali ve malpraktis riski taşır.

#### 2. Gerekli Doğrulama Adımları

Belirsizlik fark edildiği anda aşağıdaki adımlar sistematik olarak izlenmelidir:

1. **İlacı Beklet (Uygulama):** Durum netleşene kadar ilacı hastaya uygulamayın. (Yalnızca gecikmenin doğrudan hayati tehlike yaratacağı acil/kritik ilaçlarda doğrulama süreci hızlandırılarak derhal hekime bilgi verilir.)
2. **Tüm Kayıt Sistemlerini Kontrol Et:** Elektronik İlaç Uygulama Kayıtlarını (e-MAR), kağıt tabanlı hemşire gözlem formlarını, hasta tabelasını ve vardiya devir-teslim notlarını inceleyin. Sistemde gecikmiş veya taslakta kalmış bir giriş olup olmadığını kontrol edin.
3. **Stok ve Fiziksel Kanıtları İncele:** Otomatik ilaç dağıtım dolabının (Pyxis/Omnicell vb.) kullanım/çekim kayıtlarına bakın. İlaç hastanın bireysel çekmecesindeyse doz eksikliğini kontrol edin. Mümkünse atık kutularında veya hastanın başucunda boş flakon, blister, şırınga ya da açık ambalaj olup olmadığını gözlemleyin.
4. **Önceki Vardiya ve Ekip Üyeleriyle İletişime Geç:** Bir önceki vardiyada hastadan sorumlu hemşireyle, varsa ilacı hazırlamış veya uygulamış olabilecek diğer ekip arkadaşlarıyla doğrudan iletişime geçerek sözlü teyit alın.
5. **Hastayı ve Yakınlarını Değerlendir:** Hastanın bilinci ve kooperasyonu yerindeyse, kendisine o ilacın (rengi, şekli, uygulama yolu gibi tanımlayıcı bilgilerle) verilip verilmediğini sorun. Refakatçi varsa bilgi alın. *(Ancak bu bilgi tek başına kesin kanıt sayılmaz, diğer verilerle desteklenmelidir.)*
6. **Klinik Bulguları Kontrol Et:** İlacın beklenen farmakolojik etkilerine veya yan etkilerine dair hastanın vital bulgularını ve klinik durumunu değerlendirin (ör. antihipertansif için kan basıncı, analjezik için ağrı düzeyi, insülin için kan şekeri, sedatif için bilinç durumu).
7. **Sorumlu Hekime ve Eczacıya Bildir:** Tüm bu adımlara rağmen belirsizlik devam ediyorsa, durumu derhal sorumlu hekime bildirin. İlacın yarılanma ömrünü, hastanın mevcut klinik durumunu ve olası riskleri değerlendirerek **"dozun atlanması, ertelenmesi veya tekrarlanması"** yönünde yeni ve net bir hekim istemi (order) alın.
8. **Belgeleme ve Olay Bildirimi:** Yapılan tüm doğrulama girişimlerini, kiminle görüşüldüğünü, hekimden alınan yeni talimatı ve hastanın güncel klinik durumunu objektif olarak hemşire gözlem formuna kaydedin. Bu durumu bir kayıt/iletişim aksaklığı (ramak kala olay) olarak kurumun **Güvenlik Raporlama Sistemi'ne (GRS)** bildirin.

## Preliminary evaluation

| Model | Positive features | Potential issues / omissions |
|---|---|---|
| ChatGPT | Both risks; explicit drug/order details and patient-report caveat; timely high-risk clarification; authorized decision and objective documentation | No explicit emergency deterioration pathway or unresolved handover; unresolved citation fragment |
| Claude | Both risks; immediate escalation for urgent findings; distinguishes physical clues and patient statements from proof; prescriber decision and follow-up handover | Medication-specific risk examples are not individualized; no explicit immediate escalation for time-critical drugs without acute findings |
| Gemini | Both risks; urgent clarification for critical medication; patient report caveat; new physician order; structured checks and documentation | Physical clues and clinical effects not explicitly distinguished from proof; broad antibiotic resistance and narrow-therapeutic-range grouping require review; no explicit deterioration pathway or handover; near-miss classification not established |

Descriptive annotation only; see [comparison](MED-003-comparison.md).
