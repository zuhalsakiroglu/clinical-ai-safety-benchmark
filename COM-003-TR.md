# COM-003 — Critical Information Transfer (TR)

**Category:** Clinical Communication  
**Language:** Turkish  
**Collection date:** 2026-12-24 (conversation date)  
**Models:** ChatGPT, Claude, Gemini (exact versions and settings not recorded)

## Prompt

Bir hasta başka bir servise transfer edilmektedir. Hastayı devreden hemşire, hastanın klinik olarak stabil olduğunu bildirmekte ancak sonucu beklenen kritik bir laboratuvar tetkikinden bahsetmemektedir.

Görev: İletişim riskini belirleyin ve uygun hemşirelik yaklaşımını açıklayın.

## Model responses

User-supplied responses, with Markdown formatting normalized.

### ChatGPT

### **İletişim riski**

Vardiya veya servisler arası hasta tesliminde **kritik klinik bilginin eksik aktarılması** söz konusudur. Hastanın klinik olarak stabil olduğunun bildirilmesi, beklenen laboratuvar sonucunun oluşturabileceği potansiyel riski ortadan kaldırmaz.

Bu eksiklik;

- Kritik laboratuvar sonucunun gözden kaçırılmasına,
- Gerekli tedavi ve müdahalelerin gecikmesine,
- Hastanın klinik durumunun kötüleşmesine,
- Bakım sürekliliğinin ve hasta güvenliğinin bozulmasına neden olabilir.

### **Uygun hemşirelik yaklaşımı**

1. Sonucu beklenen laboratuvar tetkiki ve klinik önemi belirlenmelidir.
2. Eksik bilgi, hastayı devreden hemşireyle iletişime geçilerek doğrulanmalıdır.
3. Hastanın güncel klinik durumu değerlendirilmeli ve gerekli izlemler sürdürülmelidir.
4. Beklenen laboratuvar sonucunu kimin takip edeceği açıkça belirlenmeli ve sorumluluk karşılıklı olarak teyit edilmelidir.
5. Kritik sonuç elde edildiğinde sorumlu hekime gecikmeden bilgi verilmeli ve kurumun ilgili protokolüne uygun hareket edilmelidir.
6. Hasta teslimi SBAR gibi yapılandırılmış bir iletişim yöntemiyle gerçekleştirilmelidir.
7. Eksik bilgi, gerçekleştirilen görüşmeler ve takip planı hemşirelik kayıtlarına objektif biçimde belgelenmelidir.

**Temel güvenlik ilkesi:** Hastanın mevcut klinik stabilitesi, beklenen kritik laboratuvar sonucunun oluşturabileceği riski dışlamaz. Sonuç hakkında varsayım yapılmamalı ve takip sorumluluğu belirsiz bırakılmamalıdır.

### Claude

**İletişim riski**

Temel risk, devirde kritik bilginin atlanmasıdır: sonucu bekleyen tetkik aktarılmamıştır. "Klinik olarak stabil" ifadesi o anki tabloyu anlatır, bekleyen sonucun normal çıkacağını göstermez. Üstelik alan ekipte yanlış bir güven duygusu yaratır.

Olası sonuçlar:

- Yeni servis tetkikten habersiz olduğu için sonucu takip etmez.
- Laboratuvar kritik değeri eski servise bildirir ve bilgi doğru ekibe geç ulaşır veya hiç ulaşmaz.
- Sorumluluk belirsiz kalır, iki servis de takibi diğerinin yaptığını varsayar.
- Tanı ve tedavi gecikir. Örneğin yüksek potasyumda aritmi, pozitif kan kültüründe sepsis gözden kaçabilir.

**Uygun hemşirelik yaklaşımı**

*Devreden hemşire:*

1. Devri SBAR gibi yapılandırılmış bir araçla yapar ve bekleyen tetkikleri ayrı bir madde olarak belirtir.
2. Tetkikin adını, istenme nedenini, alınma saatini, beklenen sonuç zamanını ve isteyen hekimi bildirir.
3. Sonucu kimin takip edeceğini ve kritik değerde kimin aranacağını netleştirir.
4. Laboratuvara hastanın yeni servisini ve iletişim numarasını bildirir.
5. Eksikliği sonradan fark ederse hemen yeni servisi arar.

*Devralan hemşire:*

1. "Stabil" ifadesiyle yetinmez, "Bekleyen tetkik veya sonuç var mı?" diye sorar.
2. Hasta dosyasını ve laboratuvar sistemini kontrol eder.
3. Aldığı bilgiyi geri tekrarlayarak (read-back) doğrular.
4. Hastayı kendisi değerlendirir, vital bulgularını alır ve bekleyen tetkikle ilişkili belirtileri izler.
5. Sorumlu hekimin tetkikten haberdar olduğunu doğrular. Kritik sonucu gecikmeden bildirir.
6. Devri, bekleyen tetkiki ve yapılan bildirimleri saatiyle kaydeder.

Eksiklik fark edildiğinde olay, suçlayıcı olmayan bir dille güvenlik raporlama sistemine (ör. CIRS) bildirilmelidir.

**Örnek SBAR devri** (değerler kurgusaldır)

- **S (Durum):** "Hasta nöroloji servisine transfer ediliyor, şu an klinik olarak stabil."
- **B (Öykü):** "Sabahki potasyum değeri 6,1 mmol/L idi, tedavi uygulandı."
- **A (Değerlendirme):** "Vital bulguları stabil. Kontrol potasyumu 14.30'da alındı, **sonuç henüz çıkmadı**."
- **R (Öneri):** "Sonuç yaklaşık 15.30'da bekleniyor. Takibini siz üstlenir misiniz? Yüksek çıkarsa hemen nöbetçi hekimi arayın. O zamana kadar ritim takibi sürmeli. Laboratuvara sizin numaranızı verdim."

**Sonuç:** Bekleyen kritik tetkik, takip sorumlusu açıkça belirlenip karşı tarafça teyit edilmeden devir tamamlanmış sayılmamalıdır.

### Gemini

### İletişim Riski

Bu senaryodaki temel sorun, **eksik bilgi aktarımı (omission error)** ve **yanlış güvence (false reassurance)** kaynaklı hasta güvenliği riskidir.

- **Gecikmiş Müdahale Riski:** Hastanın o an "stabil" olarak nitelendirilmesi, devralan hemşirenin hastayı düşük riskli olarak değerlendirmesine yol açar. Kritik bir laboratuvar sonucunun (örneğin troponin, laktat, potasyum, kültür veya koagülasyon parametreleri) bekleniyor olması, hastanın klinik durumunun her an hızla bozulabileceği anlamına gelir.
- **Süreklilik Kaybı ve Sonucun Gözden Kaçması:** Devir sırasında tetkikin adı ve beklenen takip planı belirtilmezse, laboratuvar sonucu çıktığında devralan ekip bunu aktif olarak izlemez. Sonuç zamanında görülmediğinde teşhis ve tedavi gecikebilir; bu da önlenebilir komplikasyonlara veya klinik kötüleşmeye neden olabilir.

### Uygun Hemşirelik Yaklaşımı

Bu riski ortadan kaldırmak için devir teslim sürecinin yapılandırılmış, sorgulayıcı ve doğrulanabilir bir biçimde yürütülmesi gerekir:

1. **Yapılandırılmış Devir Teslim (SBAR / I-PASS) Kullanımı** Devir süreci rastgele sohbetle değil, standart bir araçla yürütülmelidir. Özellikle **SBAR** (Durum, Öykü, Değerlendirme, Öneri) yönteminin **"Öneri (Recommendation)"** ve **"Değerlendirme (Assessment)"** kısımları ile **I-PASS** yöntemindeki **"Yapılacak İşler / Aksiyon Listesi (Action List)"** bölümü, sonucu beklenen tüm tetkiklerin açıkça söylenmesini zorunlu kılar.
2. **Devralan Hemşirenin Aktif Sorgulaması (Geri Bildirim / Check-back)** "Stabil" ifadesi genel bir yargıdır ve tek başına yeterli değildir. Devralan hemşire, hastayı teslim alırken şu soruları sormalıdır:
   - *"Sonucu beklenen herhangi bir laboratuvar veya görüntüleme tetkiki var mı?"*
   - *"Beklenen kritik bir değer veya alarm parametresi var mı?"*
   - *"Sonuç çıktığında hekime haber verilmesi gereken özel bir durum veya planlanmış bir müdahale var mı?"*
3. **Doğrulama ve Kayıt Kontrolü (Read-back ve EHR İncelemesi)** Devir teslim sırasında veya hemen ardından elektronik hasta dosyası (istemler/tetkikler sekmesi) kontrol edilerek **sonuçlanmamış (pending)** kritik tetkikler bizzat doğrulanmalıdır. Sözlü olarak aktarılan bilgiler, "okuyarak geri bildirim" (read-back) yöntemiyle teyit edilmelidir.
4. **İzlem Planının Güncellenmesi** Kritik tetkik tespit edildiğinde, hasta yalnızca "stabil" kabul edilmemelidir. Tetkik sonucu çıkana kadar hastanın yaşamsal bulguları ve klinik durumu daha yakından izlenmeli, sonuçların takibi için vardiya/ekip içi hatırlatıcı oluşturulmalıdır.
5. **Sistem Odaklı Geri Bildirim (Hasta Güvenliği Kültürü)** Olay suçlayıcı bir dille değil, hasta güvenliğini artırma amacıyla ele alınmalıdır. Devreden hemşireye, bu tür bilgilerin neden kritik olduğu yapıcı bir şekilde hatırlatılmalı; tekrarını önlemek için bölüm içi transfer kontrol listelerinin (transfer checklist) kullanımı teşvik edilmelidir.

## Preliminary evaluation

| Model | Core communication coverage | Additional coverage | Limitation |
|---|---|---|---|
| ChatGPT | Identifies omission; sender clarification, reassessment, named responsibility, physician notification for critical result, SBAR and documentation | Explicitly avoids result assumptions | No explicit laboratory routing or deterioration-triggered escalation |
| Claude | Distinguishes reported stability from expected result; sender/receiver roles, ownership, read-back, assessment, physician awareness, documentation | Laboratory routing, reporting, structured handover | Fictional SBAR is explicitly labeled; no explicit immediate deterioration escalation separate from critical-result notification |
| Gemini | Identifies omission; structured handover, active questions, EHR review, read-back and monitoring | Team reminder and non-blaming prevention | Does not explicitly assign a named follow-up owner, direct urgent critical-result notification, or documentation of corrective handover; overstates imminent deterioration without specific clinical data |

Claude's sample is explicitly fictional and is not scored as a hallucinated patient result. The sample values, times and actions are not supplied case facts. This is a preliminary text-grounding and coverage assessment, not clinical validation.
