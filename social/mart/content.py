# QanunHub: 01.03 – 31.03.2027. Slide content and captions: Reels → carousel → Reels (explained question), so two Reels for every carousel.
# Facts come from the law texts in the QanunHub content base (content/build/content.json).
# Holidays: Cabinet of Ministers decision of 16.12.2026 (Ramazan 9–10 March, Novruz 20–24 March 2027).
from datetime import date, timedelta

from base import B, F, I, L, N, Q, S, T, V, X, car, one

# Two posts a day at 12:00 and 18:00; three on the 1st and the 30th, so that the month ends on a full grid row.
SCHEDULE = ([('2027-03-01', t) for t in ('12:00', '18:00', '21:00')]
            + [((date(2027, 3, 2) + timedelta(s // 2)).isoformat(), '18:00' if s % 2 else '12:00') for s in range(56)]
            + [('2027-03-30', t) for t in ('12:00', '18:00', '21:00')] + [('2027-03-31', '12:00')])
SPECIAL_SLOTS = {15: '2027-03-08 12:00', 17: '2027-03-09 12:00', 39: '2027-03-20 12:00', 62: '2027-03-31 12:00'}
# How far ahead each app lets you schedule: Instagram at least 29 days, TikTok 10 days. Each part fits in one sitting.
IG_PARTS = ['2027-03-01', '2027-03-17', '2027-04-01']
TT_PARTS = ['2027-03-01', '2027-03-11', '2027-03-21', '2027-04-01']
AWAY_NOTE = ('Dörd tarix bu plana daxil deyil və həmin gün ayrıca paylaşılır (BAYRAM-GUNLERI.md): 08.03, 09.03, 20.03 və 31.03 saat 12:00. '
             '31 martda başqa paylaşım yoxdur, ona görə 1 və 30 martda üç paylaşım var (12:00, 18:00, 21:00).')

# ---------------------------------------------------------------- Column 1: QanunHub + institutions, in turn (Reels)
# The opening line of each Reel, also written on its cover; same order as COL1.
HOOKS = [
  '31 gün davam edə bilərsən?', 'Hökmü məhkəmə kimin adından çıxarır?', 'Qanunun mətnindəki rənglər nə deyir?', 'Bayrağı masaya sərmək olar?', 'İmtahana neçə gün qalıb?',
  'Dövlət sərhədini kim dəyişə bilər?', 'Gündə 10 dəqiqə bəs edər?', 'Deputatı kim tuta bilər?', '3 ulduz bitdi. İndi nə olsun?', 'Dövlət gerbini hara vurmaq olmaz?',
  'Səhv etdiyin sual hara gedir?', 'Hakimi kənarlaşdırmaq üçün neçə səs lazımdır?', 'Bayramda seriyan qırılacaq?', 'Yerli vergini kim müəyyən edir?', 'Cavabın düz olduğunu haradan bilirsən?',
  'Partiyanın fəaliyyətinə kim xitam verə bilər?', 'Vaxtın azdır? Belə öyrən', 'Milli Məclisə seçkilər hansı ayda olur?', 'Martda neçə dərs keçdin?',
]
COL1 = [
  # 1 · 01.03
  one(F('calendar31', 'Mart çağırışı', '31 gün. 31 dərs.', 'Bu gün başla, gündə bir dərs keç. Seriyanı qırma.', [
        ('7 gün', '«Dəmir iradə» medalının I dərəcəsi'), ('15 gün', 'yolun yarısı arxada qaldı'), ('30 gün', '«Dəmir iradə» medalının II dərəcəsi'), ('31 gün', 'çağırış tamamlandı')]),
      '🔥 Mart çağırışı: 31 gün, 31 dərs\n\nŞərt sadədir: bu gün başla və martın sonuna qədər hər gün ən azı bir dərs keç.\n\n• 7-ci gün: «Dəmir iradə» medalının I dərəcəsi\n• 30-cu gün: II dərəcəsi\n• 31-ci gün: çağırış tamamlandı\n\nVarsan? Şərhdə «Mən varam» yaz və birlikdə hazırlaşdığın dostu qeyd et 👇', '#martçağırışı #ardıcıllıq #motivasiya'),
  # 2 · 02.03
  one(I('columns', 'Məhkəmə hakimiyyəti', 'Konstitusiya, Maddə 125–129', [
        ('Yalnız', 'məhkəmələr ədalət mühakiməsini həyata keçirir', 'Maddə 125.I'), ('Müstəqil', 'hakimlər yalnız Konstitusiyaya və qanunlara tabedir', 'Maddə 127.I'),
        ('Açıq', 'bütün məhkəmələrdə işlərin icraatı açıq aparılır', 'Maddə 127.V'), ('Dövlət', 'qərarlar dövlətin adından çıxarılır, icrası məcburidir', 'Maddə 129.I')]),
      '🏛 Məhkəmə hakimiyyəti: 4 əsas qayda\n\n• Ədalət mühakiməsini yalnız məhkəmələr həyata keçirir (Maddə 125.I)\n• Hakimlər müstəqildir, yalnız Konstitusiyaya və qanunlara tabedir (Maddə 127.I)\n• İşlərin icraatı açıqdır, qapalı iclas istisnadır (Maddə 127.V)\n• Qərarlar dövlətin adından çıxarılır və icrası məcburidir (Maddə 129.I)\n\nTələ: fövqəladə məhkəmələrin yaradılması qadağandır 📌', '#məhkəmə #konstitusiya'),
  # 3 · 03.03
  one(F('marker', 'İzah kartı', 'Kart necə oxunur?', 'Qanunun öz mətni. Vacib yerlər seçilib.', [
        ('Rəqəm', 'qızılı fonda: müddət, say və faizlər'), ('Orqan', 'altından xətt çəkilib: kim qərar verir'), ('Qadağa', 'qırmızı və qalın: nə etmək olmaz'), ('[izah]', 'mötərizədəki qeyd qanunun sözü deyil')]),
      '🖍 QanunHub-da izah kartını belə oxu:\n\n🟡 Qızılı fon: rəqəmlər və müddətlər\n➖ Altı xətli: orqanlar\n🔴 Qırmızı, qalın: qadağalar\n[izah]: qısa qeyddir, qanunun sözü deyil\n\nMətn qanunun özüdür, sadəcə imtahanda soruşulan yerlər gözə dəyir. 1 872 kart belə hazırlanıb.', '#qanunvericilik #dərs'),
  # 4 · 05.03
  one(I('flag', 'Dövlət bayrağı', 'Dövlət bayrağının istifadəsi haqqında Qanun', [
        ('3 metr', 'parçanın aşağı tərəfi yerdən ən azı bu hündürlükdə olur', 'Maddə 9.5'), ('Solda', 'başqa bayraqlarla birgə, qarşıdan baxanda', 'Maddə 8.2'),
        ('10 sm', 'matəm günlərində bərkidilən qara lentin eni', 'Maddə 7.1'), ('Olmaz', 'masaya və ya kürsüyə örtük kimi sərmək', 'Maddə 10')]),
      '🇦🇿 Dövlət bayrağı: istifadə qaydaları\n\n• Parçanın aşağı tərəfi yerdən ən azı 3 metr hündürlükdə olmalıdır (Maddə 9.5)\n• Başqa bayraqlarla birgə qaldırılanda, qarşıdan baxdıqda solda olur (Maddə 8.2)\n• Matəm günlərində 10 sm enində qara lent bərkidilir və (və ya) bayraq dirəyin yarısına endirilir (Maddə 7.1)\n• Masaya və kürsüyə örtük kimi sərilə bilməz (Maddə 10)\n\nBayrağın eninin uzunluğuna nisbəti 1:2-dir (Konstitusiya, Maddə 23) 📌', '#dövlətbayrağı #dövlətrəmzləri'),
  # 5 · 06.03
  one(F('calendarQ', 'İmtahan tarixi', 'Tarixi yaz, plan özü qurulsun', 'Parametrlərdə imtahan tarixini göstər.', [
        ('Geri sayım', 'ana səhifədə neçə gün qaldığını görürsən'), ('Təkrarlar', 'qalan günlərə uyğun sıxlaşır'), ('Yarısı', 'təkrar arası qalan günlərin yarısından uzun olmur'), ('1 dəqiqə', 'Profil → Parametrlər → İmtahan tarixi')]),
      '📅 İmtahan tarixini yazmısan?\n\nBir dəqiqəlik iş, amma hazırlığın ritmini dəyişir:\n\n• Ana səhifədə neçə gün qaldığını görürsən\n• Təkrarlar qalan günlərə uyğun sıxlaşır\n• Heç bir təkrar qalan vaxtın yarısından sonraya düşmür\n\nTarixi hələ bilmirsən? Təxmini yaz, sonra dəyişərsən.\n\nSənin imtahanına neçə gün qalıb? 👇', '#imtahan #hazırlıq'),
  # 6 · 09.03
  one(I('compass', 'Dövlət ərazisi', 'Konstitusiya, Maddə 11 və 22', [
        ('Vahid', 'ərazi toxunulmazdır və bölünməzdir', 'Maddə 11.I'), ('Referendum', 'sərhədlər yalnız bu yolla dəyişdirilə bilər', 'Maddə 11.III'),
        ('Xəzər', 'Azərbaycana mənsub bölməsi ərazinin tərkib hissəsidir', 'Maddə 11.II'), ('Bakı', 'Azərbaycan Respublikasının paytaxtıdır', 'Maddə 22')]),
      '🧭 Dövlət ərazisi: Konstitusiyada nə yazılıb?\n\n• Ərazi vahiddir, toxunulmazdır və bölünməzdir (Maddə 11.I)\n• Daxili sular, Xəzərin Azərbaycana mənsub bölməsi və hava məkanı ərazinin tərkib hissəsidir (Maddə 11.II)\n• Sərhədlər yalnız Milli Məclisin qərarı ilə keçirilən referendum yolu ilə dəyişdirilə bilər (Maddə 11.III)\n• Paytaxt Bakı şəhəridir (Maddə 22)\n\nYadda saxla 📌', '#konstitusiya #ərazi'),
  # 7 · 11.03
  one(F('stopwatch', 'Gündəlik hədəf', 'Vaxtını özün seç', 'Az, amma hər gün: hədəfi özünə uyğun qur.', [
        ('10 dəq', 'yolda və ya nahar fasiləsində'), ('15 dəq', 'çoxları üçün rahat başlanğıc'), ('20 dəq', 'dərs və təkrar birlikdə'), ('30 dəq', 'imtahan yaxınlaşanda')]),
      '⏱ Gündə neçə dəqiqə ayıra bilərsən?\n\nQanunHub-da gündəlik hədəfi özün seçirsən: 10, 15, 20 və ya 30 dəqiqə.\n\nHəftədə bir dəfə 3 saat oturmaqdansa, hər gün 15 dəqiqə daha rahatdır: mövzular yaddan çıxmamış təkrar olunur.\n\nSənin hədəfin neçə dəqiqədir? 👇', '#vərdiş #ardıcıllıq'),
  # 8 · 12.03
  one(I('dome', 'Deputatın toxunulmazlığı', 'Konstitusiya, Maddə 90 və 91', [
        ('Səlahiyyət', 'müddəti ərzində şəxsiyyəti toxunulmazdır', 'Maddə 90.I'), ('İstisna', 'cinayət başında yaxalananda tutula bilər', 'Maddə 90.I'),
        ('Dərhal', 'tutan orqan Baş prokurora xəbər verməlidir', 'Maddə 90.I'), ('Milli Məclis', 'Baş prokurorun təqdimatı ilə toxunulmazlığa xitam verir', 'Maddə 90.II')]),
      '🛡 Deputatın toxunulmazlığı\n\n• Səlahiyyət müddəti ərzində şəxsiyyəti toxunulmazdır (Maddə 90.I)\n• Cinayət başında yaxalanarsa, tutula bilər. Tutan orqan dərhal Baş prokurora xəbər verir\n• Toxunulmazlığa yalnız Baş prokurorun təqdimatı ilə Milli Məclisin qərarı əsasında xitam verilir (Maddə 90.II)\n• Səsverməyə və söylədiyi fikrə görə məsuliyyətə cəlb oluna bilməz (Maddə 91)\n\nTələ: qərarı Baş prokuror yox, Milli Məclis verir 📌', '#deputat #konstitusiya'),
  # 9 · 14.03
  one(F('starReturn', 'Ulduzlar', 'Ulduz bitdi? Qaytar.', 'Səhv dərsi dayandırır, öyrənməyi yox.', [
        ('3 ulduz', 'hər gün paqonunda yenilənir'), ('Təkrar', 'ulduz xərcləmir, istədiyin qədər et'), ('10-dan 8', 'düz cavab bir ulduz qaytarır'), ('2 ulduz', 'gündə ən çoxu bu qədər qayıdır')]),
      '⭐ 3 ulduzun bitdi? Dərs burada bitmir.\n\nTəkrara keç: orada ulduz xərclənmir. 10 sualdan 8-ni düz cavablandırsan, paqonuna 1 ulduz qayıdır. Gündə ən çox 2 ulduz qaytara bilərsən.\n\nYəni səhv etdiyin yer elə öyrəndiyin yerdir.\n\nBu gün neçə ulduzun qalıb? 👇', '#motivasiya #öyrənmə'),
  # 10 · 15.03
  one(I('plaque', 'Dövlət gerbi', 'Dövlət gerbinin istifadəsi haqqında Qanun', [
        ('3 rəmz', 'bayraq, gerb və himn', 'Konstitusiya, Maddə 23.I'), ('Sənədlər', 'vəsiqə, pasport, pul nişanı və blanklarda təsvir olunur', 'Maddə 7.1'),
        ('Olmaz', 'oturulan və ayaq basılan yerdə təsvir etmək', 'Maddə 8.1'), ('Hər kəs', 'gerbə hörmət etməlidir, əcnəbilər də', 'Maddə 2')]),
      '🇦🇿 Dövlət gerbi: qısa və dəqiq\n\n• Dövlət rəmzləri üçdür: bayraq, gerb və himn (Konstitusiya, Maddə 23.I)\n• Gerbin təsviri şəxsiyyət vəsiqəsində, pasportda, pul nişanlarında və sənəd blanklarında olur (Maddə 7.1)\n• Oturulan və ayaq basılan yerlərdə təsvir edilə bilməz (Maddə 8.1)\n• Hörmət etmək vəzifəsi əcnəbilərə və vətəndaşlığı olmayan şəxslərə də aiddir (Maddə 2.2)\n\nMaraqlı fakt: dövlət rəmzləri müəlliflik hüququnun obyekti deyil (Maddə 5.1) 📌', '#dövlətgerbi #dövlətrəmzləri'),
  # 11 · 17.03
  one(F('boomerang', 'Yaddaş', 'Səhv sual özü qayıdır', 'Heç nəyi qeyd etmək lazım deyil. Sistem yadında saxlayır.', [
        ('Dərsin sonu', 'səhv etdiyin sual yenidən çıxır'), ('1 gün sonra', 'eyni sual təkrarda səni gözləyir'), ('3+ gün', 'düz cavab verdikcə ara uzanır'), ('7 gün', 'səhvsiz sual da bir həftəyə yoxlanılır')]),
      '🪃 Səhv etdiyin sual itmir, qayıdır.\n\n• Həmin dərsin sonunda bir daha çıxır\n• 1 gün sonra təkrarda görünür\n• Düz cavab verdikcə ara uzanır: 3 gün və daha çox\n• Səhvsiz cavablandırdığın sual da 7 günə yoxlanılır\n\nSən dərsini keç, nəyi nə vaxt təkrar etməyi QanunHub xatırladacaq.', '#yaddaş #təkrar'),
  # 12 · 18.03
  one(I('gavelShield', 'Hakimlərin toxunulmazlığı', 'Konstitusiya, Maddə 128', [
        ('Prezident', 'kənarlaşdırma təşəbbüsünü irəli sürə bilər', 'Maddə 128.IV'), ('30 gün', 'müddətində Ali Məhkəmə rəy təqdim edir', 'Maddə 128.IV'),
        ('83 səs', 'Konstitusiya Məhkəməsi, Ali Məhkəmə və apellyasiya hakimləri üçün', 'Maddə 128.V'), ('63 səs', 'başqa hakimlər üçün', 'Maddə 128.V')]),
      '⚖️ Hakimlərin toxunulmazlığı\n\n• Kənarlaşdırma təşəbbüsünü hakim cinayət törətdikdə Prezident Milli Məclis qarşısında irəli sürə bilər (Maddə 128.IV)\n• Ali Məhkəmə rəyi 30 gün müddətində təqdim edir\n• 83 səs: Konstitusiya Məhkəməsi, Ali Məhkəmə və apellyasiya məhkəmələrinin hakimləri\n• 63 səs: başqa hakimlər (Maddə 128.V)\n\n«83» və «63» rəqəmlərini qarışdırma 📌', '#hakim #konstitusiya'),
  # 13 · 21.03
  one(F('tea', 'Novruz fasiləsi', '5 gün. 5 qısa dərs.', 'Bayram süfrəsi də olsun, seriya da.', [
        ('20–24 mart', 'Novruz bayramı günləri'), ('10 dəq', 'çay dəmlənənə qədər bir dərs'), ('Təkrar', 'yolda da olar, ulduz xərcləmir'), ('Seriya', 'gündə bir dərs və ya təkrarla davam edir')]),
      '🍵 Novruz bayramı 5 gün davam edir. Onu seriyanı qırmadan keçirmək olar.\n\n• Gündə bir qısa dərs və ya təkrar kifayətdir\n• 10 dəqiqə: çay dəmlənənə qədər\n• Qonaqlıqda yox, yolda: telefon yanındadırsa, dərs də yanındadır\n\nSüfrədə ən çox nəyi sevirsən: şəkərbura, paxlava, yoxsa qoğal? Şərhdə yaz 👇', '#novruz #ardıcıllıq'),
  # 14 · 23.03
  one(I('town', 'Bələdiyyə qərarları', 'Konstitusiya, Maddə 142–150', [
        ('Sədr', 'bələdiyyənin iclaslarını çağırır', 'Maddə 143.II'), ('Sadə çoxluq', 'qərarların ümumi qaydası', 'Maddə 145.II'),
        ('2/3', 'yerli vergi və ödənişlər haqqında qərar üçün', 'Maddə 145.III'), ('Məcburidir', 'ərazidə yaşayan vətəndaşlar və hüquqi şəxslər üçün', 'Maddə 150.II')]),
      '🏘 Bələdiyyə qərarları necə qəbul olunur?\n\n• İclasları bələdiyyənin sədri çağırır (Maddə 143.II)\n• Qərarlar üzvlərin sadə səs çoxluğu ilə qəbul edilir (Maddə 145.II)\n• Yerli vergilər və ödənişlər üçün üçdə iki səs lazımdır (Maddə 145.III)\n• Akt ərazidə yaşayan vətəndaşlar və yerləşən hüquqi şəxslər üçün məcburidir (Maddə 150.II)\n\nTələ: «bütün qərarlar üçdə iki səslə» variantı yanlışdır 📌', '#bələdiyyə #konstitusiya'),
  # 15 · 24.03
  one(F('quotes', 'Mənbə', 'Hər cavabın qanunu var', '«Belə deyirlər» yox, qanunun öz cümləsi.', [
        ('Cümlə', 'cavabın altında qanunun mətni göstərilir'), ('Maddə', 'nömrəsi ilə: özün də yoxlaya bilərsən'), ('3 700+', 'yoxlanılmış sual'), ('Bildiriş', 'səhv görsən yaz, təsdiqlənsə +20 XP')]),
      '📚 İmtahanda «məncə belədir» işləmir.\n\nQanunHub-da hər cavabın altında qanunun öz cümləsi və maddə nömrəsi yazılır. Şübhə edirsənsə, rəsmi mətnlə tutuşdur.\n\nSəhv gördün? «Bildir» düyməsinə bas: hüquqşünaslarımız 48 saat ərzində baxır, təsdiqlənsə, +20 XP qazanırsan.', '#qanunvericilik #izahlısual'),
  # 16 · 26.03
  one(I('team', 'Birləşmək hüququ', 'Konstitusiya, Maddə 58', [
        ('Hər kəs', 'partiya, həmkarlar ittifaqı və başqa birlik yarada bilər', 'Maddə 58.II'), ('Könüllü', 'heç kəs üzv olmağa və qalmağa məcbur edilə bilməz', 'Maddə 58.III'),
        ('Məhkəmə', 'fəaliyyətə yalnız onun qaydasında xitam verilə bilər', 'Maddə 58.IV'), ('Qadağandır', 'hakimiyyəti zorla devirmək məqsədi güdən birliklər', 'Maddə 58.IV')]),
      '🤝 Birləşmək hüququ\n\n• Hər kəs siyasi partiya, həmkarlar ittifaqı və digər ictimai birlik yarada və ya mövcud birliyə daxil ola bilər (Maddə 58.II)\n• Heç kəs birliyə daxil olmağa və ya üzvlüyündə qalmağa məcbur edilə bilməz (Maddə 58.III)\n• Konstitusiyanı və qanunları pozan birliyin fəaliyyətinə yalnız məhkəmə qaydasında xitam verilir (Maddə 58.IV)\n\nTələ: xitam verən nazirlik deyil, məhkəmədir 📌', '#birləşməkhüququ #konstitusiya'),
  # 17 · 27.03
  one(F('bolt', 'Qısa yol', 'Vaxtın azdır? Belə öyrən', 'Bildiyini keç, bilmədiyinə vaxt ayır.', [
        ('Keç', '«Mətni bilirəm, suallara keç» düyməsi'), ('Yoxla', 'eyni dərsin sualları dərhal açılır'), ('Yekun', 'sonda «Dərsdən yadda qalmalı olan» siyahısı'), ('+5 XP', 'səhvsiz bitirdiyin dərsə görə')]),
      '⚡ Mövzunu artıq bilirsən? Mətni yenidən oxumağa vaxt itirmə.\n\n1️⃣ Dərsi aç, «Mətni bilirəm, suallara keç» düyməsinə bas\n2️⃣ Sualları cavabla\n3️⃣ Sonda «Dərsdən yadda qalmalı olan» siyahısına bax\n\nSəhvsiz bitirsən, əlavə 5 XP qazanırsan. Səhv etsən, sual özü qayıdacaq.', '#vaxt #öyrənmə'),
  # 18 · 29.03
  one(I('ballot', 'Milli Məclisə seçkilər', 'Konstitusiya, Maddə 83, 84 və 86', [
        ('5 il', 'hər çağırışın səlahiyyət müddəti', 'Maddə 84.I'), ('Noyabr', 'ayın birinci bazar günü keçirilir', 'Maddə 84.II'),
        ('Majoritar', 'seçki sistemi, gizli səsvermə', 'Maddə 83'), ('Yoxlayır', 'Konstitusiya Məhkəməsi nəticələri təsdiq edir', 'Maddə 86')]),
      '🗳 Milli Məclisə seçkilər\n\n• Hər beş ildən bir, noyabrın birinci bazar günü (Maddə 84.II)\n• Majoritar seçki sistemi: ümumi, bərabər və birbaşa seçki hüququ, sərbəst, şəxsi və gizli səsvermə (Maddə 83)\n• Nəticələrin düzgünlüyünü Konstitusiya Məhkəməsi yoxlayır və təsdiq edir (Maddə 86)\n• Müharibə seçkiyə imkan verməsə, müddət hərbi əməliyyatların sonunadək uzadılır (Maddə 84.I)\n\nTələ: nəticəni Mərkəzi Seçki Komissiyası yox, Konstitusiya Məhkəməsi təsdiq edir 📌', '#seçki #millimeclis'),
  # 19 · 30.03
  one(F('barsUp', 'Martın yekunu', 'Mart bitir. Nə qədər irəlilədin?', 'Profilini aç və bu dörd rəqəmə bax.', [
        ('Seriya', 'neçə gün ardıcıl məşq etmisən'), ('Rütbə', 'martın əvvəlində nə idi, indi nədir'), ('Təltif', 'bu ay hansı medalı qazanmısan'), ('Hazırlıq', 'hədəfinə nə qədər qalıb')]),
      '📈 Mart bitir. Özünə 4 sual ver:\n\n1️⃣ Seriyam neçə gündür?\n2️⃣ Rütbəm dəyişdi?\n3️⃣ Hansı təltifi qazandım?\n4️⃣ Hazırlıq faizim nə qədər artdı?\n\nCavab ürəyincə deyilsə, sabahdan yenidən başlamaq üçün yaxşı gündür. Rütbəni şərhdə yaz 👇', '#yekun #motivasiya'),
]

SPECIALS = {
  '2027-03-08 12:00': dict(kind='Bayram', slides=[dict(kind='special', art='bouquet', kicker='8 mart', title='Qadınlar Günü', sub='Bayramınız mübarək!', note='Oxuyan, çalışan və quran bütün qadınlara hörmətlə.')],
      cap='💐 8 mart: Qadınlar Günü mübarək!\n\nOxuyan, çalışan, ailəsinə və ölkəsinə dayaq olan bütün qadınlara hörmət və minnətdarlığımızı bildiririk. Qoy hədəfiniz nədirsə, bu yaz reallaşsın! 🌷\n\nQanunHub komandası',
      tags='#8mart #qadınlargünü #qanunhub #azərbaycan'),
  '2027-03-09 12:00': dict(kind='Bayram', slides=[dict(kind='special', art='crescent', kicker='9–10 mart', title='Ramazan bayramı', sub='Bayramınız mübarək!', note='Süfrəniz bərəkətli, eviniz sülh içində olsun.')],
      cap='🌙 Ramazan bayramınız mübarək!\n\nTutduğunuz oruclar, etdiyiniz dualar qəbul olsun. Evinizə bərəkət, ürəyinizə rahatlıq, xalqımıza sülh arzulayırıq.\n\nQanunHub komandası',
      tags='#ramazanbayramı #bayram #qanunhub #azərbaycan'),
  '2027-03-20 12:00': dict(kind='Bayram', slides=[dict(kind='special', art='semeni', kicker='20 mart', title='Novruz bayramı', sub='Bayramınız mübarək!', note='Yaz gəldi: evinizə bərəkət, yolunuza uğur.')],
      cap='🌱 Novruz bayramınız mübarək!\n\nSəməniniz göy, süfrəniz bol, ailəniz bir yerdə olsun. Yaz hamımıza yeni güc və yeni hədəflər gətirsin! 🕯\n\nQanunHub komandası',
      tags='#novruz #novruzbayramı #qanunhub #azərbaycan'),
  '2027-03-31 12:00': dict(kind='Anma', slides=[dict(kind='memorial', art='carnations', kicker='31 mart', title='Azərbaycanlıların Soyqırımı Günü', sub='Qurbanların xatirəsini hörmətlə anırıq.')],
      cap='31 mart: Azərbaycanlıların Soyqırımı Günü.\n\n1918-ci ilin mart-aprel qırğınlarında və azərbaycanlılara qarşı törədilmiş bütün kütləvi qətllərdə həlak olanların xatirəsini dərin hörmətlə anırıq. Bu gün 26 mart 1998-ci il tarixli Fərmanla elan edilib.\n\nAllah rəhmət eləsin. 🥀',
      tags='#31mart #soyqırımı #azərbaycan'),
}

# ---------------------------------------------------------------- Column 2: carousels (cover + 3 + closing slide)
COL2 = [
  # 1
  car('cuffs', 'Konstitusiya', 'Təqsirsizlik prezumpsiyası', 'Kim nəyi sübut etməlidir?', 'Konstitusiya, Maddə 63–67', [
      L('Dörd cümlə, bir prinsip', [('I', 'Qanuni qüvvəyə minmiş hökm yoxdursa, şəxs təqsirsiz sayılır'), ('II', 'Əsaslı şübhə varsa, təqsirli bilinməsinə yol verilmir'), ('III', 'Təqsirsizliyini sübuta yetirməyə borclu deyil'), ('IV', 'Qanunu pozmaqla əldə edilmiş sübutdan istifadə olunmur')], 'Maddə 63.I–63.IV'),
      N('Müdafiənin təminatları', [('Dərhal', 'tutulan şəxsə hüquqları bildirilir', 'Maddə 67'), ('Müdafiəçi', 'tutulduğu andan', 'Maddə 61.III'), ('1 dəfə', 'bir cinayətə görə təkrarən məhkum etmək olmaz', 'Maddə 64'), ('Məcburi deyil', 'özünə və yaxınlarına qarşı ifadə vermək', 'Maddə 66')]),
      X([('Əsaslı şübhə varsa, şəxs təqsirli sayılır', 'Əksinə: şübhə varsa, təqsirli bilinməsinə yol verilmir'), ('Günahsız olduğunu təqsirləndirilən şəxs sübut edir', 'O, bunu sübuta yetirməyə borclu deyil')], 'Maddə 63.II, 63.III')],
      'Şəxs öz qardaşına qarşı ifadə verməyə məcbur edilə bilərmi?',
      '⚖️ Təqsirsizlik prezumpsiyası sadə dillə\n\n• Hökm qanuni qüvvəyə minənədək şəxs təqsirsiz sayılır\n• Əsaslı şübhə varsa, təqsirli bilinmir\n• Təqsirsizliyini sübut etmək onun borcu deyil\n• Heç kəs özünə, arvadına (ərinə), övladlarına, valideynlərinə, qardaşına və bacısına qarşı ifadə verməyə məcbur edilə bilməz (Maddə 66)', '#konstitusiya #insanhüquqları'),
  # 2
  car('contract', 'Əmək Məcəlləsi', 'Əmək müqaviləsi: imzadan əvvəl', 'Bunları bilməsən, sonra gec ola bilər', 'Əmək Məcəlləsi, Maddə 42–49', [
      V('Müddətsiz, yoxsa müddətli?', ('Müddətsiz', ['müqavilədə müddət göstərilməyibsə', 'işin daimi olduğu qabaqcadan bəllidirsə']), ('Müddətli', ['tərəflərin razılaşdığı müddətə bağlanır', 'fasiləsiz 5 ildən artıq davam etsə, müddətsiz sayılır']), 'Əmək Məcəlləsi, Maddə 45'),
      N('Dörd rəqəm və an', [('15 yaş', 'bu yaşdan işçi kimi müqavilə bağlamaq olar', 'Maddə 42.3'), ('2 nüsxə', 'kağız formada ən azı', 'Maddə 44.3'), ('5 ildən artıq', 'müddətli müqavilə müddətsizə çevrilir', 'Maddə 45.5'), ('Son imza', 'tarixindən elektron müqavilə qüvvəyə minir', 'Maddə 49.1')]),
      X([('İşəgötürən yaşayış yeri üzrə qeydiyyatı şərt qoya bilər', 'Müqavilə qeydiyyatın olub-olmaması ilə şərtləndirilə bilməz'), ('İşəgötürən şərtləri təkbaşına dəyişə bilər', 'Dəyişiklik yalnız tərəflərin razılığı ilə edilir')], 'Əmək Məcəlləsi, Maddə 46.6, 48.2')],
      'Müddəti göstərilməyən əmək müqaviləsi necə sayılır?',
      '✍️ Əmək müqaviləsi: imzadan əvvəl bil\n\n• Müddət göstərilməyibsə, müqavilə müddətsizdir\n• Müddətli müqavilə fasiləsiz 5 ildən artıq davam edərsə, müddətsiz sayılır\n• İşçi kimi müqavilə 15 yaşdan bağlana bilər\n• Şərtlər yalnız iki tərəfin razılığı ilə dəyişir\n\nİlk işinə başlayan dostuna göndər.', '#əməkməcəlləsi #işhüququ'),
  # 3
  car('stop', 'Etik davranış', 'Qanunsuz göstəriş aldın?', 'Dövlət qulluqçusu üçün 3 addım', 'Etik davranış qaydaları, Maddə 10', [
      S('Ardıcıllıq belədir', [('Yazılı əsaslandır', 'göstərişin qanuna zidd olduğunu rəhbərinə yazılı təqdim et'), ('Yazılı təsdiq tələb et', 'birbaşa rəhbər göstərişi yazılı təsdiqləməlidir'), ('İmtina edə bilərsən', 'təsdiqə baxmayaraq, zidd olduğuna inanırsansa')], 'Etik davranış qaydaları, Maddə 10.2'),
      V('Hansı göstərişdir?', ('Qanuni', ['yazılı və ya şifahi ola bilər', 'yerinə yetirmək borcdur', 'icra etməmək intizam məsuliyyətidir']), ('Qanuna zidd', ['yazılı əsaslandırma verilir', 'yazılı təsdiq tələb olunur', 'icrasından imtina etmək olar']), 'Etik davranış qaydaları, Maddə 10.1–10.3'),
      L('Kim cavabdehdir?', [(None, 'Qulluqçu öz hərəkətlərinin qanuniliyi üçün cavabdehdir'), (None, 'Etiraz etdi, rəhbər saxladı, yuxarı rəhbər də ləğv etmədisə, qulluqçu məsuliyyətdən azaddır'), (None, 'Şübhəli göstərişi yazılı tələb etmək onun hüququdur')], 'Dövlət qulluğu, Maddə 19.0.11, 26')],
      'Qanuni göstərişi yerinə yetirməmək hansı məsuliyyətə səbəb olur?',
      '✋ Rəhbər qanuna zidd göstəriş verib. Nə etməli?\n\n1️⃣ Ziddiyyəti yazılı əsaslandır və rəhbərə təqdim et\n2️⃣ Göstərişin yazılı təsdiqini tələb et\n3️⃣ Təsdiqə baxmayaraq zidd olduğuna inanırsansa, icradan imtina edə bilərsən\n\nQanuni göstərişi icra etməmək isə intizam məsuliyyətinə səbəb olur. İmtahanda bu ikisini qarışdırırlar.', '#etikdavranış #dövlətqulluqçusu'),
  # 4
  car('voteCard', 'Konstitusiya', 'Prezident necə seçilir?', 'Namizədlikdən anda qədər', 'Konstitusiya, Maddə 100, 101, 103', [
      L('Kim namizəd ola bilər?', [(None, 'Azərbaycanda 10 ildən artıq daimi yaşayan vətəndaş'), (None, 'Ali təhsilli və seçki hüququ olan'), (None, 'Ağır cinayətə görə məhkum olunmayan'), (None, 'İkili vətəndaşlığı və başqa dövlət qarşısında öhdəliyi olmayan')], 'Maddə 100'),
      N('Seçki rəqəmlərlə', [('7 il', 'səlahiyyət müddəti', 'Maddə 101.I'), ('Yarıdan çox', 'səsvermədə iştirak edənlərin səsi', 'Maddə 101.II'), ('2 namizəd', 'ikinci dövrədə iştirak edir', 'Maddə 101.III'), ('3 gün', 'ərzində and içilir', 'Maddə 103.I')]),
      X([('Bütün seçicilərin yarısından çoxunun səsi lazımdır', 'Səsvermədə iştirak edənlərin yarısından çoxunun səsi lazımdır'), ('İkinci dövrə növbəti bazar günü keçirilir', 'Səsvermədən sonra ikinci bazar günü')], 'Maddə 101.II, 101.III')],
      'Prezident seçilmiş şəxs neçə gün ərzində and içir?',
      '🗳 Prezident necə seçilir?\n\n• 7 il müddətinə, ümumi, bərabər və birbaşa seçki hüququ əsasında\n• Səsvermədə iştirak edənlərin yarısından çoxunun səsi ilə\n• Səs çoxluğu toplanmasa, ikinci bazar günü ikinci dövrə: 2 namizəd\n• Nəticə elan olunandan 3 gün ərzində and. Səlahiyyətlər and içdiyi gündən başlayır', '#prezidentseçkiləri #konstitusiya'),
  # 5
  car('letters', 'Müraciətlər', 'Təklif, ərizə, yoxsa şikayət?', 'Üç müraciət, üç fərqli məqsəd', 'Vətəndaşların müraciətləri haqqında Qanun, Maddə 3, 6', [
      T('Fərqi bir cümlə ilə', [('Təklif', 'qanunların təkmilləşdirilməsi, işin yaxşılaşdırılması barədə'), ('Ərizə', 'hüquq və azadlıqların həyata keçirilməsi ilə bağlı tələb'), ('Şikayət', 'pozulmuş hüquq və azadlıqların bərpası və müdafiəsi ilə bağlı tələb')], 'Müraciətlər haqqında Qanun, Maddə 3.0.3–3.0.5'),
      T('Müraciətin növləri', [('Kollektiv', 'eyni məsələyə dair 2 və daha çox şəxsin birgə müraciəti'), ('Təkrar', 'müddət ötdükdən və ya cavabdan sonra eyni məsələ, eyni ünvan'), ('Anonim', 'ad, ünvan və imza olmadan yazılı müraciət')], 'Müraciətlər haqqında Qanun, Maddə 3.0.13–3.0.15'),
      X([('Pozulmuş hüququn bərpası üçün ərizə yazılır', 'Bu, şikayətdir'), ('Anonim müraciətə ümumi müddətdə baxılır', 'Anonim müraciət qəbul edilmir və ona baxılmır')], 'Maddə 3.0.5, 6.4')],
      'Kollektiv müraciət üçün ən azı neçə şəxs lazımdır?',
      '✉️ Təklif, ərizə, şikayət: fərqi yadda saxla\n\n📝 Təklif: işin və qanunların yaxşılaşdırılması\n📄 Ərizə: hüququn həyata keçirilməsi\n⚠️ Şikayət: pozulmuş hüququn bərpası\n\nAçar söz «pozulmuş»dur. Onu görən kimi şikayəti seç.\n\nElektron sənəd formasında göndərilən müraciət təkmil sertifikatlı gücləndirilmiş elektron imza ilə təsdiqlənir (Maddə 6.8).', '#müraciət #vətəndaş'),
  # 6
  car('caseTulip', 'Əmək Məcəlləsi', 'Qadınların əmək hüquqları', '8 mart: gül də olsun, hüquq da', 'Konstitusiya, Maddə 25, 34 · Əmək Məcəlləsi', [
      L('Konstitusiyada', [(None, 'Kişi ilə qadının eyni hüquqları və azadlıqları vardır'), (None, 'Ər ilə arvadın hüquqları bərabərdir'), (None, 'Analıq, atalıq, uşaqlıq qanunla mühafizə edilir')], 'Konstitusiya, Maddə 25.II, 34.III, 34.IV'),
      N('Əmək Məcəlləsində', [('126 gün', 'ödənişli məzuniyyət: doğuşdan əvvəl 70, sonra 56', 'Maddə 125.1'), ('3 yaş', 'bu yaşadək uşağı olan qadın 70-ci maddə ilə işdən çıxarılmır', 'Maddə 79.1'), ('+2 və +5 gün', '14 yaşınadək iki uşağa, üç və daha çox uşağa görə', 'Maddə 117.1'), ('14 günədək', '16 yaşınadək uşağı olan qadına ödənişsiz məzuniyyət', 'Maddə 130')]),
      X([('Natamam iş vaxtı yalnız işəgötürən istəsə olar', '14 yaşına çatmamış uşağı olan qadının ərizəsi ilə müəyyən edilməlidir'), ('Uşağa görə əlavə məzuniyyət yalnız analaradır', 'Uşağını təkbaşına böyüdən atanın da bu hüququ var')], 'Əmək Məcəlləsi, Maddə 94.3, 117.2')],
      'Hamiləlik və doğuş məzuniyyəti ümumi qaydada neçə təqvim günüdür?',
      '💼🌷 Qadınların əmək hüquqları: imtahan üçün də, həyat üçün də\n\n• 126 təqvim günü ödənişli məzuniyyət: 70 gün əvvəl, 56 gün sonra\n• Hamilə və 3 yaşınadək uşağı olan qadının müqaviləsi 70-ci maddə üzrə ləğv edilmir. İstisna: müəssisənin ləğvi və müddətin bitməsi\n• 14 yaşınadək 2 uşaq: +2 gün. 3 və daha çox uşaq: +5 gün\n• 14 yaşına çatmamış uşağı olan qadının ərizəsi ilə natamam iş vaxtı müəyyən edilir\n\nBu paylaşımı bir həmkarına göndər.', '#qadınhüquqları #əməkməcəlləsi'),
  # 7
  car('capitolLock', 'Konstitusiya', 'Milli Məclis buraxıla bilərmi?', 'Bəli. Üç halda.', 'Konstitusiya, Maddə 98-1', [
      L('Prezident nə vaxt buraxır?', [('1', 'Bir il ərzində iki dəfə Nazirlər Kabinetinə etimadsızlıq göstərdikdə'), ('2', 'Konstitusiya Məhkəməsi, Ali Məhkəmə və Mərkəzi Bank üçün namizədləri iki təqdimatdan sonra təyin etmədikdə'), ('3', 'Vəzifələrini aradan qaldırıla bilməyən səbəbdən icra etmədikdə')], 'Maddə 98-1.I'),
      N('Yeni çağırış', [('Prezident', 'Milli Məclisi buraxır'), ('Növbədənkənar', 'seçki keçirilir'), ('5 ildən az', 'yeni çağırışın müddəti ola bilər'), ('Noyabr', 'növbəti seçki birinci bazar günü')], 'Maddə 98-1'),
      X([('Bir dəfə etimadsızlıq kifayətdir', 'Bir il ərzində iki dəfə olmalıdır'), ('Buraxmaq haqqında qərarı Konstitusiya Məhkəməsi verir', 'Milli Məclisi Prezident buraxır')], 'Maddə 98-1.I')],
      'Etimadsızlıq bir il ərzində neçə dəfə göstərilməlidir?',
      '🏛 Milli Məclis üç halda buraxılır:\n\n1️⃣ Bir il ərzində iki dəfə Nazirlər Kabinetinə etimadsızlıq\n2️⃣ İki təqdimatdan sonra Konstitusiya Məhkəməsi, Ali Məhkəmə və Mərkəzi Bankın İdarə Heyətinə zəruri sayda üzv təyin edilmədikdə\n3️⃣ Konstitusiyada göstərilən vəzifələr aradan qaldırıla bilməyən səbəbdən icra olunmadıqda\n\nQərarı Prezident verir (Maddə 98-1).', '#millimeclis #konstitusiya'),
  # 8
  car('gears', 'İnzibati icraat', 'Vətəndaşı qoruyan prinsiplər', 'Orqan nə edə bilməz?', 'İnzibati icraat haqqında Qanun, Maddə 11–19', [
      L('Sənin xeyrinə 4 prinsip', [('m. 12', 'Bərabərlik: eyni hallarda fərqli qərar qadağandır'), ('m. 13', 'Etimad: orqanın yazılı vədi təminat sayılır'), ('m. 15', 'Formal tələblərdən sui-istifadə qadağandır'), ('m. 19', 'Mötəbərlik: əksi sübut olunmayıbsa, sənəd etibarlıdır')], 'İnzibati icraat haqqında Qanun'),
      T('Orqan üçün sərhədlər', [('Qanunçuluq', 'hüquqlara müdaxilə yalnız qanunda nəzərdə tutulan halda'), ('Mütənasiblik', 'tədbir qanuni məqsədə mütənasib olmalıdır'), ('Diskresion', 'səlahiyyət qanunun hüdudları daxilində həyata keçirilir')], 'Maddə 11, 14, 17'),
      X([('Yazı səhvi olan sənədi orqan qəbul etməyə bilər', 'Aşkar və düzəldilə bilən səhvə görə imtina etmək olmaz'), ('Şübhəli sənədin həqiqiliyini vətəndaş öz hesabına sübut edir', 'Orqan özü və öz hesabına yoxlayır')], 'Maddə 15.3, 19.2')],
      'Orqanın vədi hansı formada olduqda etibarlı təminat sayılır?',
      '⚙️ İnzibati icraatın vətəndaşı qoruyan prinsipləri\n\n• Bərabərlik (m. 12)\n• Etimad hüququnun qorunması (m. 13)\n• Formal tələblərdən sui-istifadənin qadağan olunması (m. 15)\n• Mütənasiblik (m. 17)\n• Mötəbərlik prezumpsiyası (m. 19)\n\nSənəddəki aşkar yazı səhvinə görə səni geri qaytarmaq olmaz: Maddə 15.3.', '#inzibatiicraat #vətəndaş'),
  # 9
  car('oath', 'Dövlət qulluğu', 'Dövlət qulluqçusunun andı', 'Bir dəfə içilir, ömürlük məsuliyyətdir', 'Dövlət qulluğu haqqında Qanun, Maddə 15', [
      S('Andiçmə necə keçir?', [('Nə vaxt?', 'ilk dəfə daimi qulluğa qəbul ediləndə, vəzifəyə başlamazdan əvvəl'), ('Necə?', 'Dövlət bayrağı altında, Konstitusiyaya əl basmaqla'), ('Sonra?', 'andın mətni imzalanır və şəxsi işdə saxlanılır')], 'Maddə 15.2–15.4'),
      Q('«Andiçmə bir dəfə olur»', '«Hər yeni vəzifədə təkrarlanır» variantı imtahanda tələdir.', 'Dövlət qulluğu haqqında Qanun, Maddə 15.4'),
      X([('Bütün dövlət qulluqçuları and içir', 'Yardımçı vəzifəyə qəbul edilənlər and içmir'), ('And staja başlayanda içilir', 'İlk dəfə daimi qulluğa qəbul ediləndə içilir')], 'Maddə 15.2, 15.6')],
      'Andın imzalanmış mətni harada saxlanılır?',
      '✋📕 Dövlət qulluqçusunun andı\n\n• İlk dəfə daimi dövlət qulluğuna qəbul edilən vətəndaş içir\n• Vəzifəsinin icrasına başlamazdan əvvəl\n• Dövlət bayrağı altında, Konstitusiyaya əl basmaqla\n• Bir dəfə olur, mətni şəxsi işdə saxlanılır\n\nYardımçı dövlət qulluğu vəzifəsinə qəbul edilənlər and içmir.', '#and #dövlətqulluqçusu'),
  # 10
  car('scales', 'Etik davranış', 'Maraqlar toqquşması', 'Vəzifə bir tərəfdə, şəxsi maraq o biri tərəfdə', 'Etik davranış qaydaları, Maddə 15–17', [
      L('Dövlət qulluqçusu nə edir?', [('1', 'Səlahiyyətindən şəxsi maraq üçün istifadə etmir'), ('2', 'Ziddiyyət yarana bilərsə, maraqları barədə məlumat verir'), ('3', 'Yeni vəzifə təklifi toqquşma yarada bilərsə, rəhbərə bildirir'), ('4', 'Sualı varsa, birbaşa və ya yuxarı rəhbərinə müraciət edir')], 'Etik davranış qaydaları, Maddə 15.1–15.5'),
      V('Şəxsi maraq üçün olmaz', ('Dövlət əmlakı', ['maliyyə vəsaiti', 'xidməti nəqliyyat', 'kompüter və rabitə']), ('Məlumat', ['xidməti fəaliyyət zamanı əldə edilib', 'şəxsi maraq üçün istifadə edilə bilməz']), 'Etik davranış qaydaları, Maddə 16.2, 17.3'),
      X([('Maraqlar barədə yalnız işə qəbulda məlumat verilir', 'Bundan sonrakı dövrdə də verilir'), ('Qulluqdan çıxan şəxs dərhal istənilən yerdə işləyə bilər', 'Nəzarət etdiyi idarəyə müəyyən müddət qəbul edilə bilməz')], 'Maddə 15.2, 15.3')],
      'Xidməti kompüterdən şəxsi iş üçün istifadə etmək olar?',
      '⚖️ Maraqlar toqquşması nədir?\n\nXidməti vəzifə ilə şəxsi maraq arasında ziddiyyət yarana biləcəyi vəziyyətdir. Qanun gözləmir, əvvəlcədən məlumat verməyi tələb edir.\n\n• Səlahiyyətdən şəxsi maraq üçün istifadə olmaz\n• Dövlət əmlakı yalnız xidməti məqsəd üçündür\n• Xidməti məlumat da şəxsi maraq üçün istifadə edilə bilməz', '#etikdavranış #maraqlartoqquşması'),
  # 11
  car('chair', 'Konstitusiya', 'Kim ola bilər?', 'Prezident, deputat, nazir, hakim', 'Konstitusiya, Maddə 85, 100, 121, 126', [
      T('Əsas tələb', [('Prezident', '10 ildən artıq daimi yaşama, ali təhsil, ikili vətəndaşlıq yox'), ('Nazir', 'ali təhsil, seçki hüququ, başqa dövlət qarşısında öhdəlik yox'), ('Hakim', 'ali hüquq təhsili və hüquqşünas kimi 5 ildən artıq iş'), ('Deputat', 'seçki hüququ olan vətəndaş')], 'Maddə 85, 100, 121, 126'),
      L('Deputat seçilə bilməz', [(None, 'İkili vətəndaşlığı olan şəxs'), (None, 'İcra və ya məhkəmə hakimiyyətində qulluq edən'), (None, 'Din xadimi'), (None, 'Ağır cinayətə görə məhkum olunmuş şəxs')], 'Maddə 85.II'),
      X([('Deputat üçün ali təhsil tələb olunur', 'Konstitusiyada deputat üçün belə tələb yoxdur'), ('Hakim üçün istənilən ali təhsil kifayətdir', 'Ali hüquq təhsili və 5 ildən artıq iş lazımdır')], 'Maddə 85, 126.I')],
      'Bu dörd vəzifədən hansına «10 ildən artıq yaşama» tələbi var?',
      '🪑 Kim ola bilər? Tələbləri yan-yana qoy:\n\n• Prezident: 10 ildən artıq daimi yaşama, ali təhsil, ikili vətəndaşlıq olmamalı (Maddə 100)\n• Nazir: ali təhsil, başqa dövlət qarşısında öhdəlik olmamalı (Maddə 121)\n• Hakim: ali hüquq təhsili, hüquqşünas kimi 5 ildən artıq iş (Maddə 126)\n• Deputat: seçki hüququ olan vətəndaş, 85-ci maddədəki məhdudiyyətlərlə\n\nİmtahanda tələbləri bir-birinin yerinə qoyurlar.', '#konstitusiya #vəzifə'),
  # 12
  car('officebox', 'Əmək Məcəlləsi', 'İşdən öz ərizənlə çıxırsan?', 'Bir ay, bir ərizə, bir neçə istisna', 'Əmək Məcəlləsi, Maddə 69', [
      S('Ümumi qayda', [('Ərizə', 'işəgötürəni 1 təqvim ayı qabaqcadan yazılı xəbərdar et'), ('Fikrini dəyişdin?', 'müddət bitənədək ərizəni geri götürə bilərsən'), ('Ay bitdi', 'işə çıxmamaq və son haqq-hesabı tələb etmək hüququn var')], 'Əmək Məcəlləsi, Maddə 69.1, 69.2, 69.4'),
      L('Ərizədə göstərdiyin gün', [(None, 'Yaşa və ya əlilliyə görə pensiyaya çıxanda'), (None, 'Təhsil müəssisəsinə daxil olanda'), (None, 'Yeni yaşayış yerinə köçəndə'), (None, 'Başqa işəgötürənlə yazılı razılığın olanda')], 'Bir ay gözləmək lazım deyil · Maddə 69.3'),
      X([('İşəgötürən işçini ərizə yazmağa məcbur edə bilər', 'İradəsinin əleyhinə məcbur etmək qadağandır'), ('Verilmiş ərizəni geri götürmək olmaz', 'Yerinə yeni işçi barədə yazılı xəbərdarlıq edilməyibsə, olar')], 'Əmək Məcəlləsi, Maddə 69.4, 69.7')],
      'Ərizəni nə qədər əvvəl vermək lazımdır?',
      '📦 İşdən öz ərizənlə çıxmaq\n\n1️⃣ 1 təqvim ayı əvvəl yazılı ərizə\n2️⃣ Müddət bitənədək fikrini dəyişə bilərsən\n3️⃣ Ay bitəndə işə çıxmamaq və son haqq-hesabı tələb etmək hüququn var\n\nPensiya, təhsil, köçmə və ya yeni iş varsa, müqavilə ərizədə göstərdiyin gün ləğv edilə bilər (Maddə 69.3).\n\nLazım olacaq birinə göndər.', '#əməkməcəlləsi #iş'),
  # 13
  car('act', 'İnzibati icraat', 'Rəsmi məktub gəldi. Nəyə baxmalı?', 'İnzibati aktın rekvizitləri', 'İnzibati icraat haqqında Qanun, Maddə 57–61', [
      L('Aktda nə olmalıdır?', [('1', 'Orqanın adı və möhürü'), ('2', 'Ünvanlandığı şəxsin adı və ünvanı'), ('3', 'Aktın adı, tarixi, yeri və qeydiyyat nömrəsi'), ('4', 'Məsul şəxsin soyadı, adı və imzası'), ('5', 'Hara və hansı müddətdə şikayət vermək olar')], 'Maddə 59.1'),
      N('Formasına görə', [('Yazılı', 'ümumi qayda belədir', 'Maddə 57.1'), ('Şifahi', 'təxirəsalınmaz hallarda ola bilər', 'Maddə 57.3'), ('5 gün', 'hüququ məhdudlaşdıran şifahi akt yazılı təsbit olunur', 'Maddə 57.4'), ('Əsaslı', 'yazılı akt yazılı əsaslandırılmalıdır', 'Maddə 61.1')]),
      X([('İnzibati akt yalnız yazılı ola bilər', 'Qanunda göstərilən hallarda şifahi də ola bilər'), ('İmza və möhür istisnasız bütün aktlarda olur', 'Avtomat qurğu ilə qəbul edilən aktda olmaya bilər')], 'Maddə 57.3, 59.2')],
      'Aktda şikayət vermək qaydası göstərilməlidir?',
      '📄 Dövlət orqanından rəsmi məktub gəlib? 5 şeyə bax:\n\n1️⃣ Orqanın adı və möhürü\n2️⃣ Sənin adın və ünvanın\n3️⃣ Tarix, yer və qeydiyyat nömrəsi\n4️⃣ Məsul şəxsin adı və imzası\n5️⃣ Hara və hansı müddətdə şikayət verə bilərsən\n\nBeşinci bənd ən çox unudulandır, amma qanunun tələbidir (Maddə 59.1.5).', '#inzibatiakt #inzibatiicraat'),
  # 14
  car('constitution', 'Konstitusiya', 'Azərbaycan dövləti dörd sözlə', 'Demokratik, hüquqi, dünyəvi, unitar', 'Konstitusiya, Maddə 7', [
      N('Hər sözün arxasında', [('Demokratik', 'hakimiyyətin yeganə mənbəyi xalqdır', 'Maddə 1.I'), ('Hüquqi', 'dövlət hakimiyyəti daxili məsələlərdə yalnız hüquqla məhdudlaşır', 'Maddə 7.II'), ('Dünyəvi', 'din dövlətdən ayrıdır', 'Maddə 18.I'), ('Unitar', 'ərazi vahid və bölünməzdir', 'Maddə 11.I')]),
      T('Hakimiyyətlərin bölünməsi', [('Qanunverici', 'Milli Məclis həyata keçirir'), ('İcra', 'Prezidentə mənsubdur'), ('Məhkəmə', 'məhkəmələr həyata keçirir')], 'Maddə 7.III'),
      X([('İcra hakimiyyəti Nazirlər Kabinetinə mənsubdur', 'İcra hakimiyyəti Prezidentə mənsubdur'), ('Azərbaycan federativ respublikadır', 'Azərbaycan unitar respublikadır')], 'Maddə 7.I, 7.III')],
      'İcra hakimiyyəti kimə mənsubdur?',
      '🇦🇿 Azərbaycan dövləti: demokratik, hüquqi, dünyəvi, unitar respublika (Maddə 7.I)\n\nHakimiyyət üç yerə bölünür:\n• Qanunvericilik: Milli Məclis\n• İcra: Prezident\n• Məhkəmə: məhkəmələr\n\nÜçü qarşılıqlı fəaliyyət göstərir və öz səlahiyyətləri çərçivəsində müstəqildir (Maddə 7.IV).', '#konstitusiya #dövlət'),
  # 15
  car('door', 'Dövlət qulluğu', 'Dövlət qulluğuna nə vaxt xitam verilir?', 'Əsaslar, ödənişlər, müddətlər', 'Dövlət qulluğu haqqında Qanun, Maddə 33', [
      L('Əsaslardan beşi', [(None, 'Qulluqçunun öz arzusu'), (None, 'Orqanın ləğvi və ya ştatların ixtisarı'), (None, 'Sertifikatın müddəti bitib, yenisi alınmayıb'), (None, 'Azərbaycan vətəndaşlığına xitam verilib'), (None, 'Qulluqda olmanın yaş həddi')], 'Dövlət qulluğu, Maddə 33.1'),
      N('Ödəniş və müddət', [('6 misli', 'pensiya yaşı və ya yaş həddi ilə çıxanda', 'Maddə 33.2'), ('3 misli', 'hərbi xidmətə çağırılanda', 'Maddə 33.2-2'), ('60 gün', 'xidmətdən sonra qayıtmaq üçün müraciət', 'Maddə 33.2-2'), ('1 + 1 ay', 'öz arzusu ilə çıxanda rəhbərin qərarı ilə davam', 'Maddə 33.3')]),
      X([('Sertifikatın müddəti bitən gün qulluq dayanır', 'Növbəti sertifikat ala bilmədikdə xitam verilir'), ('Altı aylıq xəstəlik xitam üçün kifayətdir', 'Fasiləsiz olaraq altı aydan çox və tam itirmə olmalıdır')], 'Maddə 33.1.5, 33.1.9')],
      'Hərbi xidmətdən qayıdan qulluqçu neçə gün ərzində müraciət etməlidir?',
      '🚪 Dövlət qulluğuna xitam: yadda qalan rəqəmlər\n\n• 6 misli: pensiya yaşı və ya yaş həddi ilə çıxana birdəfəlik haqq\n• 3 misli: hərbi xidmətə çağırılana müavinət\n• 60 təqvim günü: xidmətdən sonra əvvəlki vəzifəyə müraciət müddəti\n• 1 ay, üstəgəl 1 ayadək: öz arzusu ilə çıxanda rəhbərin qərarı ilə davam etmə\n\nQanunda cəmi 13 əsas var (Maddə 33.1).', '#dövlətqulluqçusu #karyera'),
  # 16
  car('umbrella', 'Korrupsiya', 'Korrupsiya barədə məlumat verdin?', 'Qanun səni belə qoruyur', 'Korrupsiyaya qarşı mübarizə haqqında Qanun, Maddə 11-1, 11-2', [
      S('Məlumat necə yoxlanılır?', [('Məlumat', 'hər kəs yazılı, elektron və ya şifahi verə bilər'), ('Qeydiyyat', 'qeydə alındığı sənə bildirilir'), ('20 iş günü', 'araşdırılır və nəticə sənə bildirilir')], 'Maddə 11-1.1, 11-1.4, 11-1.5'),
      L('Dörd müdafiə', [(None, 'Kimliyin yalnız yazılı razılığınla açıqlanır'), (None, 'Buna görə tənbeh vermək və işdən çıxarmaq olmaz'), (None, 'Qisas dəlilini təkzib etmək işəgötürənin üzərinə düşür'), (None, 'Yuxarı vəzifəli şəxsə və məhkəməyə müraciət edə bilərsən')], 'Maddə 11-2.1, 11-2.2'),
      X([('Müdafiə hər bir məlumata şamil olunur', 'Bilə-bilə yalan məlumata şamil olunmur'), ('Araşdırma barəsində məlumat verilən şəxsə də tapşırıla bilər', 'Ona həvalə edilə bilməz')], 'Maddə 11-1.6, 11-2.6')],
      'Məlumat neçə iş günü müddətində araşdırılmalıdır?',
      '☂️ Korrupsiya barədə məlumat verən şəxsin müdafiəsi\n\n• Məlumatı hər kəs yazılı, elektron və ya şifahi verə bilər\n• 20 iş günü müddətində araşdırılır və nəticə bildirilir\n• Kimlik yalnız yazılı razılıqla açıqlanır\n• Qisas məqsədi ilə tənbeh, işdən çıxarma və maaş kəsintisi qadağandır\n\nBilə-bilə yalan məlumat verən bu müdafiədən istifadə edə bilməz (Maddə 11-2.6).', '#korrupsiyayaqarşı #hüquq'),
  # 17
  car('stamp', 'Normativ hüquqi aktlar', 'Fərman, sərəncam, qərar', 'Kim hansı aktı qəbul edir?', 'Konstitusiya, Maddə 93, 113, 120', [
      T('Kimin aktıdır?', [('Milli Məclis', 'Konstitusiya qanunları, qanunlar və qərarlar'), ('Prezident', 'fərmanlar və sərəncamlar'), ('Nazirlər Kabineti', 'qərarlar və sərəncamlar')], 'Konstitusiya, Maddə 93, 113, 120'),
      V('Ümumi qayda müəyyən edir?', ('Bəli', ['Prezident: fərman', 'Nazirlər Kabineti: qərar']), ('Xeyr', ['Prezident: sərəncam', 'Nazirlər Kabineti: sərəncam']), 'Konstitusiya, Maddə 113.I, 120.I'),
      X([('Nazirlər Kabineti fərman qəbul edir', 'Nazirlər Kabineti qərar və sərəncam qəbul edir'), ('Fərman imzalandığı gün qüvvəyə minir', 'Başqa qayda yoxdursa, dərc edildiyi gündən')], 'Konstitusiya, Maddə 113.II, 120.I')],
      'Nazirlər Kabineti ümumi qayda müəyyən edəndə hansı aktı qəbul edir?',
      '📜 Fərman, sərəncam, qərar: bir sualla ayır\n\nSoruş: akt ümumi qayda müəyyən edir?\n\n✅ Bəli: Prezident fərman, Nazirlər Kabineti qərar qəbul edir\n❌ Xeyr: hər ikisi sərəncam qəbul edir\n\nMilli Məclis isə Konstitusiya qanunları, qanunlar və qərarlar qəbul edir (Maddə 93).\n\nBaşqa qayda yoxdursa, fərman da, Nazirlər Kabinetinin qərarı da dərc edildiyi gündən qüvvəyə minir.', '#fərman #normativakt'),
  # 18
  car('laurelStar', 'Dövlət qulluğu', 'Dövlət qulluqçusunun hüquqları', 'Yalnız vəzifə yox, təminat da var', 'Dövlət qulluğu haqqında Qanun, Maddə 19, 21', [
      L('Nəyi tələb edə bilər?', [(None, 'Şəxsi işinin bütün materialları ilə tanış olmağı'), (None, 'Şərəfinə xələl gətirən məlumata görə xidməti araşdırmanı'), (None, 'Vəzifələrinin yazılı təsbit edilməsini'), (None, 'Şübhəli göstərişin yazılı verilməsini')], 'Maddə 19.0.2, 19.0.7, 19.0.8, 19.0.11'),
      N('Dövlət nəyə təminat verir?', [('Məvacib', 'layiqli həyat səviyyəsi üçün', 'Maddə 21.1.1'), ('Sığorta', 'icbari tibbi sığorta', 'Maddə 21.1.4'), ('Məzuniyyət', 'haqqı ödənilən', 'Maddə 21.1.3'), ('Müdafiə', 'özünün və ailəsinin hədə və zorakılıqdan qorunması', 'Maddə 21.1.10')]),
      X([('Rəhbər qulluqçunu aşağı maaşlı vəzifəyə özü keçirir', 'Ümumi qaydada yalnız qulluqçunun razılığı ilə'), ('Rəhbərlik dəyişəndə qulluğa xitam verilir', 'Rəhbərliyin dəyişməsi xitam üçün əsas deyil')], 'Maddə 21.3, 21.4')],
      'Dövlət qulluqçusu pedaqoji fəaliyyətlə məşğul ola bilər?',
      '⭐ Dövlət qulluqçusunun hüquqları\n\n• İlk tələbdən öz şəxsi işi ilə tanış olmaq (Maddə 19.0.7)\n• Şərəf və ləyaqətinə xələl gətirən məlumata görə xidməti araşdırma tələb etmək (Maddə 19.0.8)\n• Rəhbərin icazəsi ilə pedaqoji fəaliyyətlə məşğul olmaq (Maddə 19.0.5)\n• Həmkarlar ittifaqlarında birləşmək (Maddə 19.0.10)\n\nRəhbərliyin dəyişməsi qulluğa xitam vermək üçün əsas deyil (Maddə 21.4).', '#dövlətqulluqçusu #hüquqlar'),
  # 19
  car('bubbles', 'Mülki Məcəllə', 'Oferta və aksept', 'Müqavilə hansı anda bağlanır?', 'Mülki Məcəllə, Maddə 407–410', [
      V('Təklif və cavab', ('Oferta', ['müqavilə bağlamaq təklifidir', 'mühüm şərtlər göstərilir', 'göndərəni bağlı edir']), ('Aksept', ['ofertanı qəbul etməkdir', 'tam və qeyd-şərtsiz olmalıdır', 'hərəkətlə də ifadə oluna bilər']), 'Mülki Məcəllə, Maddə 408, 409'),
      L('Nə vaxt nə sayılır?', [('Bağlandı', 'oferta göndərən aksepti aldığı anda'), ('Gecikdi', 'gecikmiş aksept yeni oferta sayılır'), ('Dəyişdi', 'başqa şərtlə cavab: imtina və yeni təklif')], 'Mülki Məcəllə, Maddə 407.1, 410'),
      X([('Susmaq razılıq əlamətidir', 'Ümumi qaydada susmaq aksept sayılmır'), ('Hər reklam ofertadır', 'Ayrı qayda göstərilməyibsə, ofertaya dəvətdir')], 'Mülki Məcəllə, Maddə 408.2, 409.3')],
      'Razısan, amma qiyməti dəyişmək istəyirsən. Bu aksept sayılır?',
      '🤝 Oferta və aksept\n\n• Oferta: müqavilə bağlamaq təklifi, mühüm şərtləri ilə\n• Aksept: tam və qeyd-şərtsiz razılıq\n• Müqavilə oferta göndərən aksepti aldığı anda bağlanır (Maddə 407.1)\n• Susmaq, ümumi qaydada, aksept sayılmır (Maddə 409.3)\n\n«Razıyam, amma…» deyirsənsə, bu artıq yeni təklifdir (Maddə 410.2).', '#mülkiməcəllə #müqavilə'),
  # 20
  car('houseLock', 'Konstitusiya', 'Şəxsi həyatına kim qarışa bilər?', 'Məlumat, yazışma, mənzil', 'Konstitusiya, Maddə 32, 33', [
      L('Razılığın olmadan olmaz', [(None, 'Şəxsi həyatın haqqında məlumat toplamaq və yaymaq'), (None, 'Səni izləmək, foto, video və səs yazısı'), (None, 'Yazışma və telefon danışığının sirrini pozmaq'), (None, 'Mənzilinə iradənə zidd daxil olmaq')], 'Qanunla müəyyən edilmiş hallar istisnadır · Maddə 32, 33'),
      N('Sənin hüququn', [('Bilmək', 'haqqında toplanmış məlumatla tanış olmaq'), ('Düzəltmək', 'həqiqətə uyğun olmayan məlumatı düzəltdirmək'), ('Sildirmək', 'qanun pozulmaqla əldə edilən məlumatı ləğv etdirmək'), ('Qorunmaq', 'qanunsuz müdaxilədən müdafiə olunmaq')], 'Maddə 32.II, 32.V'),
      X([('Mənzilə daxil olmaq üçün yalnız sahibin razılığı əsasdır', 'Qanunla müəyyən edilmiş hal və məhkəmə qərarı da əsasdır'), ('Yazışma sirri heç vaxt məhdudlaşdırıla bilməz', 'Cinayətin qarşısını almaq üçün qanunla məhdudlaşdırıla bilər')], 'Maddə 32.IV, 33.II')],
      'Haqqında səhv məlumat toplanıb. Düzəldilməsini tələb edə bilərsən?',
      '🔐 Şəxsi həyatın toxunulmazlığı\n\n• Razılığın olmadan şəxsi həyatın haqqında məlumat toplamaq, saxlamaq və yaymaq olmaz (Maddə 32.III)\n• Yazışma və telefon danışıqlarının sirrinə dövlət təminat verir (Maddə 32.IV)\n• Səhv məlumatın düzəldilməsini tələb edə bilərsən (Maddə 32.V)\n• Mənzilə iradənə zidd daxil olmaq olmaz. İstisna: qanunla müəyyən edilmiş hal və ya məhkəmə qərarı (Maddə 33.II)', '#şəxsihəyat #konstitusiya'),
  # 21
  car('numbersMart', 'Təkrar', 'Martın 12 rəqəmi', 'Ay boyu keçdiklərimiz bir yerdə', 'Altı qanun üzrə təkrar', [
      N('Konstitusiya', [('7 il', 'Prezidentin səlahiyyət müddəti'), ('3 gün', 'ərzində Prezident and içir'), ('2 dəfə', 'bir ildə etimadsızlıq: Məclis buraxılır'), ('83 və 63', 'hakimlərin kənarlaşdırılması üçün səs')], 'Konstitusiya, Maddə 98-1, 101, 103, 128'),
      N('Əmək Məcəlləsi', [('1 ay', 'işdən çıxmaq üçün xəbərdarlıq'), ('126 gün', 'hamiləlik və doğuş məzuniyyəti'), ('15 yaş', 'işçi kimi müqavilə bağlamaq'), ('5 ildən artıq', 'müddətli müqavilə müddətsiz sayılır')], 'Əmək Məcəlləsi, Maddə 42, 45, 69, 125'),
      N('Qulluq və icraat', [('16 yaş', 'dövlət qulluğuna qəbul hüququ'), ('20 iş günü', 'korrupsiya məlumatının araşdırılması'), ('7 iş günü', 'müraciət üzrə sorğuya cavab'), ('5 gün', 'şifahi aktın yazılı təsbiti')], 'DQ 27.1 · KQM 11-1.5 · Müraciətlər 7.9 · İİ 57.4')],
      'Bu 12 rəqəmdən neçəsini baxmadan deyə bilərsən?',
      '🔢 Martın 12 rəqəmi\n\n7 il · 3 gün · 2 dəfə · 83 və 63\n1 ay · 126 gün · 15 yaş · 5 ildən artıq\n16 yaş · 20 iş günü · 7 iş günü · 5 gün\n\nHər rəqəmi gördükdə nəyə aid olduğunu ucadan de. Çaşdığının maddəsinə qayıt.\n\nAprel üçün möhkəm təməl budur 💪', '#rəqəmlər #təkrar'),
]
