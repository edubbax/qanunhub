# QanunHub: 21.01 – 28.02.2027. Slide content and captions: Reels → carousel → Reels (explained question), so two Reels for every carousel.
# Facts come from the law texts in the QanunHub content base (content/build/content.json).
from datetime import date, timedelta

from base import B, F, I, L, N, Q, S, T, V, X, car, one

SCHEDULE = [((date(2027, 1, 21) + timedelta(s // 2)).isoformat(), '18:00' if s % 2 else '12:00') for s in range(78)]
SPECIAL_SLOTS = {24: '2027-02-02 12:00', 72: '2027-02-26 12:00'}
# 26 February belongs to the memorial post alone: the evening carousel moves to the next day, which gets three posts.
SCHEDULE[73:76] = [('2027-02-27', '12:00'), ('2027-02-27', '18:00'), ('2027-02-27', '21:00')]
# How far ahead each app lets you schedule: Instagram at least 29 days, TikTok 10 days. Each part fits in one sitting.
IG_PARTS = ['2027-01-21', '2027-02-10', '2027-03-01']
TT_PARTS = ['2027-01-21', '2027-01-31', '2027-02-10', '2027-02-20', '2027-03-01']
AWAY_NOTE = 'İki tarix bu plana daxil deyil və həmin gün ayrıca paylaşılır (BAYRAM-GUNLERI.md): 02.02 saat 12:00 və 26.02 saat 12:00. 26 fevralda başqa paylaşım yoxdur, ona görə 27 fevralda üç paylaşım var (12:00, 18:00, 21:00).'

# ---------------------------------------------------------------- Column 1: QanunHub + institutions, in turn (Reels)
# The opening line of each Reel, also written on its cover; same order as COL1.
HOOKS = [
  'Gizirdən generala neçə xal var?', 'Baş naziri kim təyin edir?', 'Hansı medal sənin olacaq?', 'Bu 18 nəfəri kim təyin edir?', 'Qanunu əzbərləmədən öyrənmək olar?',
  'Prezident vaxtından əvvəl getsə, kim əvəz edir?', '28 gün davam edə bilərsən?', '42 deputat nəyi tələb edə bilər?', 'Ali Baş Komandan kimdir?', 'Hazırlığa haradan başlamalısan?',
  'Apellyasiya, yoxsa kassasiya?', 'Bu həftə neçənci olacaqsan?', 'Yerli icra başçısını kim təyin edir?', '80% yığa bilərsən?', 'Naxçıvanın Ali Məclisində neçə üzv var?',
  'Sən hansı kateqoriyadansan?', 'Müsahibədə qarşında kim oturacaq?', 'QanunHub-u telefona necə quraşdırmalı?', 'Valideynlərdən biri vətəndaşdırsa?', 'Sertifikatın əsl olduğunu necə bilək?',
  'Dövlət dilini bilmək borcdur?', 'Hazır olduğunu haradan bilirsən?', 'Himn səslənəndə nə etməlisən?', 'Etik qaydalara orqanda kim baxır?',
]
COL1 = [
  # 1 · 21.01
  one(dict(kind='ranks', art='boards', kicker='Rütbələr', title='13 rütbə hamıya açıqdır', sub='Gizirdən başlayırsan. Hər dərs səni növbəti ulduza yaxınlaşdırır.'),
      '🎖 QanunHub-da bütün rütbələr hamıya açıqdır.\n\nGizirdən başlayırsan və hər dərslə xal toplayırsan:\n\n• Baş gizir: 50 xal\n• Leytenant: 200 xal\n• Kapitan: 1 000 xal\n• Polkovnik: 5 500 xal\n• Ordu generalı: 22 000 xal və 45 gün ardıcıl məşq\n\nHər rütbənin öz 3D paqonu var. Sən hansı rütbədəsən? Şərhdə yaz 👇', '#rütbə #motivasiya'),
  # 2 · 22.01
  one(I('briefcase', 'Baş nazir', 'Nazirlər Kabinetinin rəhbəri', [
        ('Prezident', 'Milli Məclisin razılığı ilə təyin edir', 'Maddə 109.4'), ('1 həftə', 'Milli Məclis namizədə dair qərar qəbul edir', 'Maddə 118.III'),
        ('3 dəfə', 'razılıq verilməsə, Prezident razılıqsız təyin edə bilər', 'Maddə 118.III'), ('Sədr', 'bir qayda olaraq iclaslara Baş nazir sədrlik edir', 'Maddə 117')]),
      '💼 Baş nazir: bilməli olduğun 4 fakt\n\n• Prezident Milli Məclisin razılığı ilə təyin edir (Maddə 109.4)\n• Milli Məclis namizədə dair qərarı ən geci 1 həftəyə qəbul edir (Maddə 118.III)\n• Üç dəfə razılıq verilməsə, Prezident onu razılıqsız təyin edə bilər (Maddə 118.III)\n• Nazirlər Kabinetinin iclaslarına, bir qayda olaraq, Baş nazir sədrlik edir (Maddə 117)\n\nYadda saxla 📌', '#başnazir #konstitusiya'),
  # 3 · 24.01
  one(dict(kind='awards', art='awards', kicker='Təltiflər', title='12 təltif. Hamısı 3D.', sub='Dərslə, dəqiqliklə, ardıcıllıqla və yarışda qazanılır.'),
      '🏅 QanunHub-da 12 təltif var, hər biri 3D medal və ya nişandır.\n\n• Təlim nişanı: 1, 25 və 100 dərs\n• Dəqiq atıcı: səhvsiz dərslər üçün\n• Dəmir iradə: 7, 30 və 100 gün ardıcıl məşq\n• Yarış qalibi: 1-ci yer üçün\n• Diqqətli göz: sualda səhv tapana\n\nDərəcələrlə birlikdə qazana biləcəyin 31 təltif var. İlk hansını alacaqsan? 👇', '#medal #təltif #motivasiya'),
  # 4 · 25.01
  one(I('laurelStar', 'Dövlət Qulluğunu İdarəetmə Şurası', 'Qanunun tətbiqinə nəzarət edir', [
        ('18', 'üzv', 'DQ, Maddə 5.1'), ('6 + 6 + 6', 'Prezident, Milli Məclisin sədri, Konstitusiya Məhkəməsinin sədri təyin edir', 'Maddə 5.1'),
        ('Orqan deyil', 'üzvlər ictimai əsaslarla çalışır', 'Maddə 5.2'), ('3 iş günü', 'qərarlar dövlət orqanlarına göndərilir', 'Maddə 5.4')]),
      '⭐ Dövlət Qulluğunu İdarəetmə Şurası\n\n• 18 üzvdən ibarətdir\n• 6 üzvü Prezident, 6-nı Milli Məclisin sədri, 6-nı Konstitusiya Məhkəməsinin sədri təyin edir (Maddə 5.1)\n• Dövlət orqanı deyil, üzvləri ictimai əsaslarla fəaliyyət göstərir (Maddə 5.2)\n• Qərarları 3 iş günü müddətində göndərilir, icra hesabatı 30 gün müddətində verilir (Maddə 5.4)\n\nTələ: «Şura dövlət orqanıdır» variantı yanlışdır 📌', '#dövlətqulluğuşurası'),
  # 5 · 27.01
  one(F('book', 'Dərs necə keçir', 'Bir dərs. Üç addım.', 'Qanunun mətnini oxu, sualla yoxla, səhvini izahla düzəlt.', [
        ('1. Oxu', 'maddə qısa kartda, qanunun öz sözləri ilə'), ('2. Yoxla', 'həmin mətnə aid suallar'),
        ('3. Anla', 'hər cavabın izahı və maddə nömrəsi'), ('384', 'dərs, 18 qanun və məcəllə üzrə')]),
      '📖 QanunHub-da bir dərs belə keçir:\n\n1️⃣ Oxu: maddə qısa kartda, qanunun öz sözləri ilə\n2️⃣ Yoxla: həmin mətnə aid suallar\n3️⃣ Anla: hər cavabın izahı və maddə nömrəsi\n\nMövzunu əzbərləmirsən, mətnlə tanış olursan. İmtahanda variantlar oxşar olanda fərqi bu yaradır.\n\nBu gün bir dərs keç 👇', '#dərs #qanunvericilik'),
  # 6 · 28.01
  one(I('seal', 'Birinci vitse-prezident', 'Konstitusiya, Maddə 103-1 və 105', [
        ('Prezident', 'vəzifəyə təyin edir və azad edir', 'Maddə 103-1'), ('Ali təhsil', 'və seçki hüququ olan vətəndaş', 'Maddə 103-1'),
        ('1-ci sırada', 'Prezident vaxtından əvvəl getdikdə səlahiyyətləri icra edir', 'Maddə 105.I'), ('60 gün', 'müddətində növbədənkənar seçki keçirilir', 'Maddə 105.I')]),
      '⭐ Birinci vitse-prezident\n\n• Prezident tərəfindən təyin edilir və azad edilir (Maddə 103-1)\n• Seçki hüququ və ali təhsili olan, başqa dövlət qarşısında öhdəliyi olmayan vətəndaş təyin oluna bilər\n• Prezident vaxtından əvvəl vəzifədən getdikdə, yeni Prezident seçilənədək səlahiyyətləri o icra edir (Maddə 105.I)\n• Növbədənkənar seçki 60 gün müddətində keçirilir\n\nTələ: ilk sırada Baş nazir deyil, Birinci vitse-prezidentdir 📌', '#vitseprezident #konstitusiya'),
  # 7 · 30.01
  one(F('calendar28', 'Fevral çağırışı', '28 gün. 28 dərs.', '1 fevralda başla, gündə bir dərs keç. Seriyanı qırma.', [
        ('7 gün', '«Dəmir iradə» I dərəcə'), ('14 gün', 'yarısı arxada'), ('21 gün', 'vərdiş oturur'), ('28 gün', 'çağırış tamamlandı')]),
      '🔥 Fevral çağırışı: 28 gün, 28 dərs\n\nŞərt sadədir: 1 fevraldan başla və hər gün ən azı bir dərs keç.\n\n• 7-ci gün: «Dəmir iradə» medalının I dərəcəsi\n• 14-cü gün: yarısı arxada\n• 28-ci gün: çağırış tamamlandı\n\nVarsan? Şərhdə «Mən varam» yaz və birlikdə hazırlaşdığın dostu qeyd et 👇', '#fevralçağırışı #ardıcıllıq #motivasiya'),
  # 8 · 31.01
  one(I('capitol', 'Milli Məclis necə işləyir?', 'Sessiyalar və iclaslar', [
        ('2 sessiya', 'yaz və payız', 'Maddə 88.I'), ('83', 'deputatın səlahiyyəti təsdiqlənəndə Məclis səlahiyyətlidir', 'Maddə 87.III'),
        ('42 deputat', 'növbədənkənar sessiya tələb edə bilər', 'Maddə 88.II'), ('Açıq', 'iclaslar açıq keçirilir', 'Maddə 88')]),
      '🏛 Milli Məclis necə işləyir?\n\n• Hər il iki növbəti sessiya: yaz və payız (Maddə 88.I)\n• 83 deputatın səlahiyyəti təsdiq olunduqda səlahiyyətlidir (Maddə 87.III)\n• Növbədənkənar sessiyanı sədr Prezidentin və ya 42 deputatın tələbi ilə çağırır (Maddə 88.II)\n• İclaslar açıqdır. Qapalı iclas üçün 83 deputatın tələbi və ya Prezidentin təklifi lazımdır\n\n«42» və «83» rəqəmlərini qarışdırma 📌', '#millimeclis #konstitusiya'),
  # 9 · 03.02
  one(I('arms', 'Silahlı Qüvvələr', 'Konstitusiya, Maddə 9 və 109', [
        ('Prezident', 'Ali Baş Komandandır', 'Maddə 9.III'), ('Tərkibi', 'Azərbaycan Ordusu və başqa silahlı birləşmələr', 'Maddə 9.I'),
        ('Doktrina', 'hərbi doktrinanı Milli Məclis təsdiq edir', 'Maddə 95.7'), ('Müharibə', 'Prezident Milli Məclisin razılığı ilə elan edir', 'Maddə 109.30')]),
      '🛡 Silahlı Qüvvələr: Konstitusiyada nə yazılıb?\n\n• Azərbaycan Ordusundan və başqa silahlı birləşmələrdən ibarətdir (Maddə 9.I)\n• Ali Baş Komandan Prezidentdir (Maddə 9.III)\n• Hərbi doktrinanı Prezidentin təqdimatı ilə Milli Məclis təsdiq edir (Maddə 95.7)\n• Müharibə elan edilməsinə və sülh bağlanmasına Milli Məclis razılıq verir (Maddə 109.30)\n\nYadda saxla 📌', '#silahlıqüvvələr #konstitusiya'),
  # 10 · 05.02
  one(F('constitution', 'Konstitusiya', 'Konstitusiya mövzusu tam açıqdır', 'İmtahanın təməli olan mövzunu əvvəldən axıra keç.', [
        ('54', 'dərs'), ('335', 'izah kartı'), ('7', 'bölmə, hər birinin öz testi'), ('1 300+', 'yoxlanılmış sual')]),
      '📕 QanunHub-da Konstitusiya mövzusu tam açıqdır.\n\n✅ 54 qısa dərs\n✅ 335 izah kartı\n✅ 7 bölmə, hər birinin öz testi\n✅ 1 300-dən çox yoxlanılmış sual\n✅ Mövzunun sonunda final testi\n\nHaradan başlayacağını bilmirsənsə, buradan başla. Digər qanunların çoxu Konstitusiyaya söykənir.', '#konstitusiya'),
  # 11 · 06.02
  one(I('scales', 'Apellyasiya məhkəmələri', 'Konstitusiya, Maddə 132', [
        ('Yuxarı instansiya', 'qanunla aid edilmiş işlər üzrə', 'Maddə 132.I'), ('Milli Məclis', 'hakimləri Prezidentin təqdimatı ilə təyin edir', 'Maddə 132.II'),
        ('83 səs', 'hakimin işdən kənarlaşdırılması haqqında qərar üçün', 'Maddə 128.V'), ('Kassasiya', 'onların yox, Ali Məhkəmənin işidir', 'Maddə 131.I')]),
      '⚖️ Apellyasiya məhkəmələri\n\n• Qanunla onların səlahiyyətinə aid edilmiş işlər üzrə yuxarı instansiya məhkəmələridir (Maddə 132.I)\n• Hakimlərini Prezidentin təqdimatı ilə Milli Məclis təyin edir (Maddə 132.II)\n• Hakimin kənarlaşdırılması haqqında qərar 83 səs çoxluğu ilə qəbul edilir (Maddə 128.V)\n• Kassasiya Ali Məhkəmənin işidir (Maddə 131.I)\n\nApellyasiya və kassasiyanı qarışdırma 📌', '#məhkəmə #konstitusiya'),
  # 12 · 08.02
  one(F('cup', 'Reytinq', 'Yeni həftə. Yeni lövhə.', 'Həftəlik reytinq hər bazar ertəsi sıfırdan başlayır.', [
        ('Həftəlik', 'hər bazar ertəsi yenilənir'), ('Aylıq', 'ayın 1-dən sayılır'), ('Ümumi', 'bütün istifadəçilər arasında'), ('Kateqoriya', 'öz kateqoriyan üzrə')]),
      '🏆 Bu gün bazar ertəsidir: həftəlik reytinq sıfırdan başlayır.\n\nHamı eyni xəttdədir. Keçən həftə geridə idinsə, bu həftə öndə ola bilərsən.\n\n• Həftəlik və aylıq lövhə\n• Ümumi və öz kateqoriyan üzrə\n• Hər dərs yerini yuxarı qaldırır\n\nHədəfin neçənci yerdir? Şərhdə yaz 👇', '#reytinq #motivasiya'),
  # 13 · 09.02
  one(I('podium', 'Yerli icra hakimiyyəti', 'Konstitusiya, Maddə 124', [
        ('Başçılar', 'yerlərdə icra hakimiyyətini həyata keçirir', 'Maddə 124.I'), ('Prezident', 'vəzifəyə təyin və vəzifədən azad edir', 'Maddə 124.II'),
        ('Səlahiyyət', 'hüdudlarını Prezident müəyyən edir', 'Maddə 124.III'), ('Naxçıvan', 'Ali Məclis sədrinin təqdimatı ilə təyin olunur', 'Maddə 141')]),
      '📍 Yerli icra hakimiyyəti\n\n• Yerlərdə icra hakimiyyətini yerli icra hakimiyyətlərinin başçıları həyata keçirir (Maddə 124.I)\n• Başçıları Prezident təyin edir və azad edir (Maddə 124.II)\n• Səlahiyyətlərini Prezident müəyyən edir (Maddə 124.III)\n• Naxçıvanda başçıları Ali Məclis sədrinin təqdimatı ilə Prezident təyin edir (Maddə 141)\n\nTələ: bələdiyyə yerli icra hakimiyyəti deyil 📌', '#yerliicra #konstitusiya'),
  # 14 · 11.02
  one(F('testDone', 'Bölmə testi', 'Bölməni bağla', 'Bölmənin dərslərini bitir, testdən keç, növbətiyə addımla.', [
        ('80%', 'keçid nəticəsi'), ('1', '«Bölmə nişanı» ilk testdən sonra'), ('10', 'II dərəcə üçün keçilmiş bölmə'), ('30', 'III dərəcə üçün keçilmiş bölmə')]),
      '✅ Hər bölmənin sonunda test var.\n\nKeçid nəticəsi 80%-dir. Yəni bölməni «təxminən bilirəm» ilə yox, möhkəm biliklə bağlayırsan.\n\n🎖 «Bölmə nişanı» 1, 10 və 30 keçilmiş bölməyə görə verilir.\n\nKeçmədin? Səhvlərin izahını oxu və yenidən yoxla. İmtahanda yox, burada səhv etmək yaxşıdır.', '#test #motivasiya'),
  # 15 · 12.02
  one(I('milli', 'Naxçıvan Muxtar Respublikası', 'Azərbaycanın tərkibində muxtar dövlət', [
        ('45 üzv', 'Ali Məclisin tərkibi', 'Maddə 137.I'), ('5 il', 'Ali Məclisin səlahiyyət müddəti', 'Maddə 137.II'),
        ('Ali vəzifəli şəxs', 'Ali Məclisin sədridir', 'Maddə 136'), ('Baş nazir', 'Prezidentin təqdimatı ilə Ali Məclis təyin edir', 'Maddə 140.II')]),
      '🏔 Naxçıvan Muxtar Respublikası\n\n• Azərbaycan Respublikasının tərkibində muxtar dövlətdir (Maddə 134)\n• Ali Məclis 45 üzvdən ibarətdir, səlahiyyət müddəti 5 ildir (Maddə 137)\n• Ali vəzifəli şəxsi Ali Məclisin sədridir (Maddə 136)\n• Baş nazirini Azərbaycan Prezidentinin təqdimatı ilə Ali Məclis təyin edir (Maddə 140.II)\n\nYadda saxla 📌', '#naxçıvan #konstitusiya'),
  # 16 · 14.02
  one(F('clipboardDone', 'İmtahan formatı', 'Kateqoriyan hansıdır?', 'Qanunvericilik hamısında 40 tapşırıqdır. Fərq ballardadır.', [
        ('AB · 120 bal', 'rəhbər vəzifələr, 20 açıq tapşırıq'), ('AC · 100 bal', 'rəhbər vəzifələr, hamısı qapalı'),
        ('BA · 120 bal', 'icraçı vəzifələr, 20 açıq tapşırıq'), ('BB · 100 bal', 'icraçı vəzifələr, hamısı qapalı')]),
      '📝 AB, AC, BA yoxsa BB?\n\nHər kateqoriyada 100 tapşırıq var, 40-ı qanunvericilikdir.\n\n• AB və AC: inzibati rəhbər vəzifələr\n• BA və BB: inzibati icraçı vəzifələr\n• AB və BA: 20 açıq tapşırıq, cəmi 120 bal\n• AC və BB: hamısı qapalı tapşırıq, cəmi 100 bal\n\nAçıq tapşırıq 2 baldır, qapalı 1 bal.\n\nSən hansına hazırlaşırsan? Şərhdə yaz 👇', '#imtahan #dimimtahan'),
  # 17 · 15.02
  one(I('idbadge', 'Müsahibə komissiyası', 'Dövlət qulluğuna qəbulun 2-ci mərhələsi', [
        ('3 nəfər', 'komissiyanın tərkibi', 'DQ, Maddə 28.6'), ('1 + 1', 'imtahan qurumunun nümayəndəsi və müstəqil ekspert', 'Maddə 28.6'),
        ('30 gün', 'sənəd qəbulu bitəndən sonra müsahibə keçirilir', 'Maddə 28.6'), ('5 iş günü', 'uğurlu namizədlər rəhbərə təqdim olunur', 'Maddə 28.7')]),
      '👥 Müsahibə komissiyası\n\n• 3 nəfərdən ibarətdir\n• Tərkibində imtahan qurumunun 1 nümayəndəsi və 1 müstəqil ekspert olur\n• Müsahibə sənədlərin qəbulu başa çatandan sonra 30 gün ərzində keçirilir (Maddə 28.6)\n• Uğurlu namizədlər 5 iş günü müddətində orqanın rəhbərinə təqdim olunur (Maddə 28.7)\n\nMüsahibəni imtahan mərkəzi yox, vəzifənin aid olduğu dövlət orqanı təşkil edir 📌', '#müsahibə #vakansiya'),
  # 18 · 17.02
  one(F('phone', 'Telefonda', 'Tətbiq kimi işləyir', 'Brauzerdə aç, əsas ekrana əlavə et. Mağazaya girməyə ehtiyac yoxdur.', [
        ('iPhone', 'Safari → Paylaş → Əsas ekrana əlavə et'), ('Android', 'Chrome → menyu → Əsas ekrana əlavə et'),
        ('Eyni hesab', 'telefonda və kompüterdə davam edir'), ('Saytdan', 'yeniləmələr özü gəlir')]),
      '📱 QanunHub-u telefonunun əsas ekranına əlavə et.\n\niPhone: Safari-də aç → Paylaş → «Əsas ekrana əlavə et»\nAndroid: Chrome-da aç → menyu (⋮) → «Əsas ekrana əlavə et»\n\nSonra adi tətbiq kimi açılır. Yolda, növbədə, çay fasiləsində bir dərs keçmək üçün 5 dəqiqə bəs edir.', '#telefon #tətbiq'),
  # 19 · 18.02
  one(I('passport', 'Vətəndaşlıq', 'Konstitusiya, Maddə 52 və 53', [
        ('Doğum', 'ölkə ərazisində və ya vətəndaşlardan doğulan şəxs vətəndaşdır', 'Maddə 52'), ('1 valideyn', 'vətəndaşdırsa, övlad da vətəndaşdır', 'Maddə 52'),
        ('Heç bir halda', 'ölkədən qovula və xarici dövlətə verilə bilməz', 'Maddə 53.II'), ('Prezident', 'vətəndaşlıq məsələlərini həll edir', 'Maddə 109.20')]),
      '🛂 Vətəndaşlıq: Konstitusiya nə deyir?\n\n• Azərbaycan ərazisində və ya Azərbaycan vətəndaşlarından doğulmuş şəxs vətəndaşdır (Maddə 52)\n• Valideynlərindən biri vətəndaş olan şəxs də vətəndaşdır (Maddə 52)\n• Vətəndaş heç bir halda ölkədən qovula və ya xarici dövlətə verilə bilməz (Maddə 53.II)\n• Vətəndaşlıq məsələlərini Prezident həll edir (Maddə 109.20)\n\nYadda saxla 📌', '#vətəndaşlıq #konstitusiya'),
  # 20 · 20.02
  one(F('diploma', 'Sertifikat', 'Yoxlanıla bilən sertifikat', 'Yarış qalibləri PDF sertifikat alır. Hər birinin öz kodu var.', [
        ('1–3-cü yer', 'yarışın qalibləri sertifikat alır'), ('PDF', 'yüklə, çap et, paylaş'), ('QH-kod', 'hər sertifikatda təkrarsız kod'), ('Yoxla', 'kodu yazan hər kəs sertifikatı görə bilər')]),
      '📜 QanunHub yarışlarının qalibləri PDF sertifikat alır.\n\nHər sertifikatın təkrarsız kodu var. Kodu yazan hər kəs sertifikatın həqiqi olduğunu yoxlaya bilər.\n\nYarışda hamı eyni sualları cavablandırır. Bərabər nəticədə daha tez bitirən öndə olur.\n\nNövbəti yarışa hazırsan? 💪', '#sertifikat #yarış'),
  # 21 · 21.02
  one(I('speech', 'Dövlət dili', '21 fevral: Beynəlxalq Ana Dili Günü', [
        ('Hər vətəndaş', 'dövlət dilini bilməyə borcludur', 'Dövlət dili, Maddə 1'), ('Latın', 'qrafikalı Azərbaycan əlifbası', 'Maddə 14'),
        ('5 ildə 1', 'orfoqrafiya lüğəti azı bir dəfə nəşr olunur', 'Maddə 13.2'), ('Reklam', 'xarici mətn dövlət dilindəkindən böyük ola bilməz', 'Maddə 7.2')]),
      '🗣 21 fevral: Beynəlxalq Ana Dili Günü\n\nDövlət dili haqqında Qanundan 4 fakt:\n\n• Dövlət dilini bilmək hər bir vətəndaşın borcudur (Maddə 1)\n• Azərbaycan dilinin əlifbası latın qrafikalıdır (Maddə 14)\n• Orfoqrafiya lüğəti 5 ildə azı bir dəfə nəşr olunur (Maddə 13.2)\n• Reklamda xarici dildə mətn dövlət dilindəki mətndən böyük ola bilməz (Maddə 7.2)\n\nƏn sevdiyin Azərbaycan sözünü şərhdə yaz 👇', '#anadili #azərbaycandili #21fevral'),
  # 22 · 23.02
  one(F('gauge', 'Hazırlıq', 'Neçə faiz hazırsan?', 'Ana səhifə hazırlıq faizini və hədəfini göstərir.', [
        ('Faiz', 'nə qədər öyrəndiyini və yadda saxladığını göstərir'), ('Hədəf', 'alt qrupunun keçid balına görə'),
        ('Növbəti addım', 'hansı dərsi açmalı olduğunu göstərir'), ('Hər gün', 'bir dərs faizi yuxarı aparır')]),
      '📊 «Hazıram» hiss deyil, rəqəmdir.\n\nQanunHub-un ana səhifəsi iki şeyi göstərir: hazırlıq faizin və hədəfin. Hədəf seçdiyin alt qrupun keçid balına görə müəyyən olunur.\n\nMəsələn, BB4 üçün keçid 65%, AB1 üçün 85%-dir.\n\nSənin faizin indi neçədir? 👇', '#hazırlıq #hədəf #motivasiya'),
  # 23 · 24.02
  one(I('note', 'Dövlət himni', 'Himn haqqında Qanun', [
        ('Ayaq üstə', 'və farağat vəziyyətində dinlənilir', 'Maddə 6.3'), ('Yalnız', 'Azərbaycan dilində oxunur', 'Maddə 8.1'),
        ('Hər səhər', 'televiziya və radio yayımının əvvəlində səslənir', 'Maddə 7.5'), ('Tam', 'ifa edilir, qısaldılmır', 'Maddə 6.2')]),
      '🎼 Dövlət himni\n\n• İfa zamanı iştirak edənlər ayaq üstə, farağat vəziyyətində dinləyir (Maddə 6.3)\n• Başqa dildə oxuna bilməz (Maddə 8.1)\n• Televiziya və radio yayımının əvvəlində hər səhər səslənir (Maddə 7.5)\n\nHimnin musiqisi Üzeyir Hacıbəyliyə, sözləri Əhməd Cavada məxsusdur 🇦🇿\n\nYadda saxla 📌', '#himn #dövlətrəmzləri'),
  # 24 · 27.02
  one(I('shield', 'Etik davranış üzrə müvəkkil', 'Etik davranış qaydaları haqqında Qanun', [
        ('Hər orqanda', 'etik qaydaların tətbiqinə məsul müvəkkil təyin edilir', 'Maddə 20.1-1'), ('5 ildən çox', 'inzibati vəzifələrdə qulluq tələb olunur', 'Maddə 21-1.1'),
        ('3 il', 'bunun azı 3 ili rəhbər vəzifədə olmalıdır', 'Maddə 21-1.1'), ('Müraciət', 'etik pozuntu barədə müraciətlərə baxır', 'Maddə 21-1.2.2')]),
      '🛡 Etik davranış üzrə müvəkkil kimdir?\n\n• Dövlət orqanlarında etik davranış qaydalarının tətbiqinə məsul şəxsdir (Maddə 20.1-1)\n• İnzibati vəzifələrdə 5 ildən çox, o cümlədən rəhbər vəzifədə azı 3 il qulluq tələb olunur (Maddə 21-1.1)\n• Etik qaydaların pozulması ilə bağlı müraciətlərə baxır (Maddə 21-1.2.2)\n• Təlim təşkil edir, rəhbərə təklif və tövsiyə verir\n\nYadda saxla 📌', '#etikdavranış'),
]

# ---------------------------------------------------------------- Special days (published on the day itself)
SPECIALS = {
  '2027-02-02 12:00': dict(kind='Bayram', slides=[dict(kind='special', art='rocket', kicker='2 fevral', title='Azərbaycan Gəncləri Günü', sub='Bayramınız mübarək!', note='Gələcəyi bu gün oxuyanlar qurur.')],
      cap='🇦🇿 2 fevral: Azərbaycan Gəncləri Günü!\n\nOxuyan, çalışan və ölkəsinə xidmət etməyə hazırlaşan hər bir gəncə uğur arzulayırıq. Qoy bu il qazandığın vəzifə sənin zəhmətinin nəticəsi olsun! 🚀\n\nQanunHub komandası',
      tags='#2fevral #gənclərgünü #qanunhub #azərbaycan'),
  '2027-02-26 12:00': dict(kind='Anma', slides=[dict(kind='memorial', art='candle', kicker='26 fevral 1992', title='Xocalı soyqırımı', sub='35 il. Unutmuruq.')],
      cap='26 fevral 1992-ci il. Xocalı soyqırımı.\n\nHəmin gecə 613 nəfər dinc sakin, o cümlədən 63 uşaq, 106 qadın və 70 qoca qətlə yetirildi.\n\nXocalı faciəsinin 35-ci ildönümündə qurbanların xatirəsini dərin hörmətlə anırıq. Allah rəhmət eləsin. 🥀',
      tags='#xocalı #xocalısoyqırımı #26fevral #azərbaycan'),
}

# ---------------------------------------------------------------- Column 2: carousels (cover + 3 + closing slide)
COL2 = [
  # 1
  car('law', 'Konstitusiya', 'Qanun necə doğulur?', 'Təşəbbüsdən imzaya qədər 4 addım', 'Konstitusiya, Maddə 96–98, 110', [
      S('Qanunun yolu', [('Təşəbbüs', 'layihə Milli Məclisə təqdim olunur'), ('Səsvermə', '2 ay ərzində, təcili elan edilibsə 20 gün'),
                         ('Təqdim', '14 gün müddətində Prezidentə, təcili olduqda 24 saat'), ('İmza', 'Prezident 56 gün ərzində imzalayır')], 'Maddə 96, 97, 110'),
      L('Təşəbbüs hüququ kimdədir?', [('1', 'Milli Məclisin deputatları'), ('2', 'Prezident'), ('3', 'Ali Məhkəmə və Prokurorluq'), ('4', 'Naxçıvan Ali Məclisi'), ('5', 'Seçki hüququ olan 40 min vətəndaş')], 'Maddə 96.I'),
      X([('Nazirlər Kabineti qanunvericilik təşəbbüsü hüququna malikdir', 'Nazirlər Kabineti bu siyahıda yoxdur'), ('Qanun imzalandığı gün qüvvəyə minir', 'Başqa qayda yoxdursa, dərc edildiyi gündən')], 'Maddə 96.I, 98')],
      'Prezident qanunu neçə gün ərzində imzalayır?',
      '📜 Qanun necə doğulur?\n\n1️⃣ Təşəbbüs: 6 subyektdən biri təqdim edir\n2️⃣ Səsvermə: 2 ay ərzində, təcili olduqda 20 gün\n3️⃣ Prezidentə təqdim: 14 gün, təcili olduqda 24 saat\n4️⃣ İmza: 56 gün ərzində\n\nBu 4 rəqəmi bir dəfə öyrən, imtahanda vaxt itirmə.', '#konstitusiya #qanun'),
  # 2
  car('ballots', 'Konstitusiya', '63, 83 və ya 95?', 'Milli Məclisin üç səs çoxluğu', 'Konstitusiya, Maddə 94, 95, 107, 110, 156', [
      T('Hansı qərara neçə səs?', [('63', 'qanunların çoxu, qərarlar və büdcə'), ('83', 'seçki, deputat statusu və referendum qanunları'), ('95', 'Konstitusiya qanunları və impiçment')], 'Maddə 94.II, 95.II, 107, 156'),
      T('Prezident etiraz etdikdə', [('63 → 83', '63 səslə qəbul olunmuş qanun təkrar səsvermədə 83 səs tələb edir'), ('83 → 95', '83 səslə qəbul olunmuş qanun təkrar səsvermədə 95 səs tələb edir')], 'Maddə 110.II'),
      B('83', '94-cü maddənin 2, 3 və 4-cü bəndləri: Prezident seçkiləri, Milli Məclisə seçkilər və deputat statusu, referendum.', 'Maddə 94.II')],
      'Büdcə neçə səs çoxluğu ilə təsdiq olunur?',
      '🔢 63, 83, 95: hansı nə vaxt?\n\n• 63 səs: qanunların çoxu, qərarlar, dövlət büdcəsi\n• 83 səs: seçkilər, deputat statusu, referendum haqqında qanunlar\n• 95 səs: Konstitusiya qanunları və impiçment\n\nPrezidentin etirazından sonra hədd bir pillə qalxır: 63 → 83, 83 → 95.', '#konstitusiya #millimeclis'),
  # 3
  car('stairs', 'Dövlət qulluğu', 'Dövlət qulluğuna 5 addım', 'Test imtahanından daimi qulluğa', 'Dövlət qulluğu haqqında Qanun, Maddə 28', [
      S('Yol xəritəsi', [('Test imtahanı', 'ayda azı bir dəfə keçirilir'), ('Müsahibə', 'vəzifənin aid olduğu orqan təşkil edir'), ('Staj', '6 ay, kuratorla'), ('Sınaq müddəti', '3 ay, əmək müqaviləsi ilə'), ('Daimi qulluq', 'rəhbərin əmri ilə')], 'Maddə 28.1–28.7'),
      N('Rəqəmlər', [('5 il', 'sertifikatın qüvvəsi'), ('5', 'ildə ödənişsiz müsahibə'), ('30 gün', 'müsahibəyə müraciət müddəti'), ('2 il', 'ehtiyat kadr siyahısı')], 'Maddə 28.3, 28.5, 28.11'),
      L('Seçimdə üstünlük sırası', [('1', 'Müsabiqədə daha yüksək nəticə'), ('2', 'Nəticə bərabərdirsə, ali təhsilin daha yüksək pilləsi'), ('3', 'Səviyyə eynidirsə, fərqlənmə diplomu və xarici dil bilikləri')], 'Maddə 28.7-1')],
      'Sertifikat neçə il qüvvədədir?',
      '🪜 Dövlət qulluğuna 5 addım\n\n1️⃣ Test imtahanı\n2️⃣ Müsahibə\n3️⃣ Staj: 6 ay\n4️⃣ Sınaq müddəti: 3 ay\n5️⃣ Daimi qulluq\n\nSertifikat 5 il qüvvədədir. Hər il 5 müsahibəyə ödənişsiz müraciət edə bilərsən.', '#vakansiya #karyera'),
  # 4
  car('pawns', 'Konstitusiya', 'Prezident kimi özü təyin edir?', 'Özü, razılıqla və təqdimatla', 'Konstitusiya, Maddə 95, 109', [
      L('Özü təyin edir', [(None, 'Nazirlər Kabinetinin üzvlərini'), (None, 'Vitse-prezidentləri'), (None, 'Yerli icra hakimiyyəti başçılarını'), (None, 'Silahlı Qüvvələrin ali komanda heyətini')], 'Maddə 103-1, 109, 124'),
      V('Milli Məclis nə edir?', ('Razılıq verir', ['Baş nazir', 'Baş prokuror']), ('Özü təyin edir', ['Konstitusiya Məhkəməsi, Ali Məhkəmə, apellyasiya hakimləri', 'Mərkəzi Bankın İdarə Heyəti']), 'Maddə 95.9–95.11, 95.15'),
      X([('Baş prokuroru Milli Məclis təyin edir', 'Prezident Milli Məclisin razılığı ilə təyin edir'), ('Ali Məhkəmənin hakimlərini Prezident təyin edir', 'Milli Məclis Prezidentin təqdimatı ilə təyin edir')], 'Maddə 109.9, 131.II')],
      'Baş naziri kim, kimin razılığı ilə təyin edir?',
      '♟ Kim kimi təyin edir?\n\n• Prezident özü: Nazirlər Kabinetinin üzvləri, vitse-prezidentlər, yerli icra başçıları\n• Milli Məclisin razılığı ilə: Baş nazir, Baş prokuror\n• Milli Məclis, Prezidentin təqdimatı ilə: Konstitusiya Məhkəməsi, Ali Məhkəmə və apellyasiya məhkəmələrinin hakimləri, Mərkəzi Bankın İdarə Heyəti\n\n«Razılıq» və «təqdimat» sözlərinə diqqət et.', '#prezident #konstitusiya'),
  # 5
  car('ballot', 'Konstitusiya', 'Referendum', 'Nə olar, nə olmaz, nə yalnız referendumla olar', 'Konstitusiya, Maddə 3, 152–155', [
      L('Yalnız referendumla', [('1', 'Konstitusiyanın qəbulu və ona dəyişikliklər edilməsi'), ('2', 'Dövlət sərhədlərinin dəyişdirilməsi')], 'Maddə 3.II'),
      L('Referendum keçirilə bilməz', [('1', 'Vergilər və dövlət büdcəsi'), ('2', 'Amnistiya və əfvetmə'), ('3', 'Seçilməsi və ya təyini qanunvericilik və icra hakimiyyətinə aid olan vəzifəli şəxslər')], 'Maddə 3.III'),
      X([('Vergi məsələsi referenduma çıxarıla bilər', 'Vergi və büdcə üzrə referendum olmaz'), ('Konstitusiyaya dəyişikliyi Milli Məclis qəbul edir', 'Dəyişiklik yalnız referendumla qəbul olunur')], 'Maddə 3, 152')],
      'Amnistiya referenduma çıxarıla bilər? Hə və ya yox?',
      '🗳 Referendum: 3 siyahı\n\n✅ Yalnız referendumla: Konstitusiyanın qəbulu və dəyişdirilməsi, dövlət sərhədlərinin dəyişdirilməsi\n🚫 Olmaz: vergi və büdcə, amnistiya və əfv, vəzifəli şəxslərin seçilməsi və təyini\n\nAzərbaycan xalqı hüquq və mənafelərinə toxunan digər məsələləri referendumla həll edə bilər.', '#referendum #konstitusiya'),
  # 6
  car('siren', 'Konstitusiya', 'Hərbi, yoxsa fövqəladə vəziyyət?', 'İki oxşar maddə arasında fərq', 'Konstitusiya, Maddə 111, 112', [
      V('Nə vaxt elan olunur?', ('Hərbi vəziyyət', ['ərazinin işğalı', 'müharibə elanı', 'silahlı hücum təhlükəsi', 'blokada']), ('Fövqəladə vəziyyət', ['təbii fəlakət', 'epidemiya, epizootiya', 'böyük ekoloji və başqa qəza', 'kütləvi iğtişaşlar']), 'Maddə 111, 112'),
      V('Harada?', ('Hərbi vəziyyət', ['bütün ərazidə', 'və ya ayrı-ayrı yerlərdə']), ('Fövqəladə vəziyyət', ['ayrı-ayrı yerlərdə']), 'Maddə 111, 112'),
      B('24 saat', 'Hər iki halda Prezident qəbul etdiyi fərmanı 24 saat ərzində Milli Məclisin təsdiqinə verir.', 'Maddə 111, 112')],
      'Epidemiya zamanı hansı vəziyyət tətbiq olunur?',
      '🚨 Hərbi vəziyyət və fövqəladə vəziyyət\n\nHərbi (Maddə 111): işğal, müharibə, silahlı hücum təhlükəsi, blokada\nFövqəladə (Maddə 112): təbii fəlakət, epidemiya, böyük qəza, kütləvi iğtişaş\n\nOrtaq cəhət: fərman 24 saat ərzində Milli Məclisin təsdiqinə verilir.\n\nAçar söz: xarici təhdid 111, daxili fəlakət və iğtişaş 112.', '#konstitusiya #fövqəladəvəziyyət'),
  # 7
  car('calendar9', 'Dövlət qulluğu', 'Staj, sonra sınaq', '6 ay + 3 ay: daimi qulluğa qədər', 'Dövlət qulluğu haqqında Qanun, Maddə 28', [
      V('İkisini ayır', ('Staj', ['6 ay', 'kurator rəhbərlik edir', 'sonunda kurator tövsiyə verir']), ('Sınaq', ['3 ay', 'əmək müqaviləsi bağlanır', 'sonunda daimi qulluğa əmr']), 'Maddə 28.7'),
      L('Yeni müsabiqə keçsən', [('Staj', 'əvvəlki vəzifədəki staj müddəti nəzərə alınır'), ('Sınaq', 'əvvəlki sınaq müddəti nəzərə alınmır, yenidən başlayır')], 'Maddə 28.8'),
      X([('Sınaq müddəti 6 aydır', 'Staj 6 ay, sınaq 3 aydır'), ('Stajçıya kuratoru Şura təyin edir', 'Kuratoru dövlət orqanının rəhbəri təyin edir')], 'Maddə 28.7')],
      'Staj neçə ay, sınaq neçə aydır?',
      '🎓 Staj və sınaq: iki fərqli mərhələ\n\n• Staj: 6 ay, kuratorla\n• Sınaq: 3 ay, əmək müqaviləsi ilə\n• Sonra: daimi dövlət qulluğu\n\nİncə məqam: yenidən müsabiqə keçsən, əvvəlki staj nəzərə alınır, əvvəlki sınaq isə alınmır (Maddə 28.8).', '#staj #karyera'),
  # 8
  car('gift', 'Korrupsiyaya qarşı mübarizə', 'Hədiyyə: 55 manat həddi', 'Dövlət qulluqçusu nəyi qəbul edə bilər?', 'Korrupsiyaya qarşı mübarizə haqqında Qanun, Maddə 8', [
      B('55 ₼', 'Bir il ərzində bir şəxsdən alınan hədiyyələrin ümumi dəyəri bu məbləği keçə bilməz. Həddən yuxarı hədiyyələr dövlət orqanına məxsusdur.', 'Maddə 8'),
      L('Nə etməlisən?', [('1', 'Vəzifənə təsir edə bilən hədiyyədən imtina et'), ('2', 'Qərara gələ bilmirsənsə, birbaşa rəhbərinin rəyini öyrən'), ('3', 'Səndən asılı olmadan verilibsə, məlumat ver və akt üzrə təhvil ver')], 'Korrupsiya, Maddə 8 · Etik qaydalar, Maddə 14.2'),
      X([('Hər hədiyyə ayrıca 55 manata qədər ola bilər', 'Hədd bir il ərzində bir şəxsdən alınanların cəminə aiddir'), ('Həddən yuxarı hədiyyə qulluqçuda qalır', 'Həmin hədiyyə dövlət orqanına məxsusdur')], 'Maddə 8')],
      'Bir şəxsdən ildə 40 və 30 manatlıq iki hədiyyə. Olar?',
      '🎁 Hədiyyədə hədd: 55 manat\n\n• Bir il ərzində bir şəxsdən alınanların cəmi 55 manatdan çox ola bilməz\n• Həddən yuxarı hədiyyələr dövlət orqanına məxsusdur\n• Qərara gələ bilmirsənsə, birbaşa rəhbərinin rəyini öyrən\n\nDiqqət: hədd hər hədiyyəyə yox, illik cəmə aiddir.', '#korrupsiya #etikdavranış'),
  # 9
  car('envelope', 'Müraciətlər', 'Müraciətə nə vaxt baxılmır?', 'Səbəblər və bildiriş müddəti', 'Vətəndaşların müraciətləri haqqında Qanun, Maddə 8', [
      L('Baxılmamış saxlanılır', [('1', 'Müraciət qanunun tələblərinə uyğun deyil'), ('2', 'Məsələ üzrə məhkəmə qərarı var'), ('3', 'İl ərzində 3 dəfə cavab verilib və yeni məlumat yoxdur'), ('4', 'Şəxs müraciətini geri götürüb')], 'Maddə 8'),
      B('5 iş günü', 'Müraciətin baxılmamış saxlanıldığı və səbəbi bu müddət ərzində bildirilir. Şifahi müraciətdə bu məlumat dərhal verilir.', 'Maddə 8'),
      T('Baxılma müddətləri', [('15 iş günü', 'ümumi müddət'), ('30 iş günü', 'əlavə öyrənilmə və yoxlama tələb edəndə'), ('+30 iş günü', 'əlavə məlumat və ya sorğu lazım olanda'), ('24 saat', 'məlumat əhəmiyyətini itirə bilərsə')], 'Maddə 10')],
      'Hərbi qulluqçunun müraciətinə neçə iş günü ərzində baxılır?',
      '✉️ Müraciət nə vaxt baxılmamış qalır?\n\n• Qanunun tələblərinə uyğun deyilsə\n• Məsələ üzrə məhkəmə qərarı varsa\n• İl ərzində 3 dəfə cavab verilibsə və yeni məlumat yoxdursa\n• Müraciət geri götürülübsə\n\nBu barədə 5 iş günü ərzində məlumat verilir. Səbəb aradan qalxsa, müraciətə baxılır.', '#müraciət'),
  # 10
  car('star', 'Konstitusiya', 'Vətəndaşın 7 vəzifəsi', 'Hüquqları hamı bilir. Bəs vəzifələri?', 'Konstitusiya, Maddə 72–79', [
      L('Vəzifələr · 1', [('72', 'Konstitusiyaya və qanunlara əməl etmək'), ('73', 'Vergi və dövlət ödənişlərini vaxtında ödəmək'), ('74', 'Vətənə sədaqətli olmaq'), ('75', 'Dövlət rəmzlərinə hörmət etmək')], 'Soldakı rəqəm maddə nömrəsidir'),
      L('Vəzifələr · 2', [('76', 'Vətəni müdafiə etmək'), ('77', 'Tarix və mədəniyyət abidələrini qorumaq'), ('78', 'Ətraf mühiti mühafizə etmək'), ('79', 'Heç kəs qanuna zidd vəzifələrin icrasına məcbur edilə bilməz')], 'Soldakı rəqəm maddə nömrəsidir'),
      Q('Qanunu bilməmək məsuliyyətdən azad etmir.', 'Maddə nömrəsi ilə birlikdə yadda saxla.', 'Konstitusiya, Maddə 72.III')],
      '«Vətənə sədaqət» neçənci maddədir?',
      '🇦🇿 Vətəndaşın əsas vəzifələri\n\n72. Qanunlara əməl etmək\n73. Vergilər və dövlət ödənişləri\n74. Vətənə sədaqət\n75. Dövlət rəmzlərinə hörmət\n76. Vətəni müdafiə\n77. Abidələrin qorunması\n78. Ətraf mühitin mühafizəsi\n\nVə qızıl qayda: «Qanunu bilməmək məsuliyyətdən azad etmir» (Maddə 72.III).', '#konstitusiya #vətəndaş'),
  # 11
  car('bookLock', 'Konstitusiya', 'Konstitusiya necə dəyişir?', '«Dəyişiklik» və «əlavə» eyni deyil', 'Konstitusiya, Maddə 152–158', [
      V('Fərqi gör', ('Dəyişiklik', ['yalnız referendumla', 'Milli Məclis və ya Prezident təklif edir', 'əvvəlcə Konstitusiya Məhkəməsinin rəyi alınır']), ('Əlavə', ['Milli Məclisdə 95 səslə', 'Prezident və ya azı 63 deputat təklif edir', 'Konstitusiya qanunu şəklində']), 'Maddə 152–157'),
      S('Əlavənin yolu', [('1-ci səsvermə', '95 səs çoxluğu ilə'), ('6 ay', 'iki səsvermə arasındakı müddət'), ('2-ci səsvermə', 'yenə 95 səs çoxluğu ilə'), ('İmza', 'ikinci səsvermədən sonra imzalanınca qüvvəyə minir')], 'Maddə 156'),
      B('1·2·6·7·8·21', 'Bu maddələrin dəyişdirilməsi və ya ləğvi haqqında təklif referenduma çıxarıla bilməz.', 'Maddə 155')],
      'Əlavələr üçün iki səsvermə arasında neçə ay olur?',
      '🔐 Konstitusiya necə dəyişir?\n\nDəyişiklik: yalnız referendumla, əvvəlcə Konstitusiya Məhkəməsinin rəyi alınır\nƏlavə: Milli Məclisdə 95 səslə, iki dəfə, 6 ay ara ilə\n\nToxunulmaz maddələr: 1, 2, 6, 7, 8, 21.\n\n«Dəyişiklik» və «əlavə» sözlərini sualda diqqətlə oxu.', '#konstitusiya #referendum'),
  # 12
  car('podium', 'Konstitusiya', 'Deputat mandatı', 'Kim seçilə bilməz və mandat nə vaxt itir?', 'Konstitusiya, Maddə 85, 89, 90', [
      L('Kim seçilə bilməz?', [(None, 'İkili vətəndaşlığı olan şəxs'), (None, 'İcra və ya məhkəmə hakimiyyətində qulluq edən'), (None, 'Din xadimi'), (None, 'Ağır cinayətə görə məhkum olunmuş şəxs')], 'Maddə 85.II · siyahı tam deyil'),
      L('Mandat nə vaxt itir?', [(None, 'Səslərin düzgün hesablanmadığı aşkar olunduqda'), (None, 'Vətəndaşlıqdan çıxdıqda'), (None, 'Dövlət orqanında vəzifə tutduqda'), (None, 'Özü imtina etdikdə')], 'Maddə 89.I · siyahı tam deyil'),
      X([('Deputat müəllimlik edə bilməz', 'Elmi, pedaqoji və yaradıcılıq fəaliyyəti olar'), ('Toxunulmazlığa Baş prokuror xitam verir', 'Baş prokurorun təqdimatı ilə Milli Məclis xitam verir')], 'Maddə 85, 90')],
      'Deputat universitetdə dərs deyə bilər?',
      '🎤 Deputat mandatı\n\nSeçilə bilməz: ikili vətəndaşlığı olan, icra və ya məhkəmə hakimiyyətində qulluq edən, din xadimi, ağır cinayətə görə məhkum olunmuş şəxs.\n\nOla bilər: elmi, pedaqoji və yaradıcılıq fəaliyyəti ilə məşğul olmaq.\n\nToxunulmazlığa Baş prokurorun təqdimatı ilə Milli Məclis xitam verir.', '#deputat #millimeclis'),
  # 13
  car('stop', 'İnzibati icraat', 'Etibarsız inzibati akt', 'Qanunda sadalanan 6 hal', 'İnzibati icraat haqqında Qanun, Maddə 65', [
      L('Etibarsızdır · 1', [('1', 'Hansı orqanın qəbul etdiyi bilinməyən yazılı akt'), ('2', 'Səlahiyyəti olmayan orqanın qəbul etdiyi akt'), ('3', 'Məcburi rəsmi sənəd formasına uyğun olmayan akt')], 'Maddə 65.1.1–65.1.3'),
      L('Etibarsızdır · 2', [('4', 'Cinayət və ya inzibati məsuliyyət yaradan hərəkət tələb edən akt'), ('5', 'İcrası faktiki mümkün olmayan akt'), ('6', 'Kimə ünvanlandığı aydın olmayan akt')], 'Maddə 65.1.4–65.1.6'),
      B('0', 'Etibarsız akt qəbul edildiyi andan yararsızdır və heç bir hüquqi nəticə yaratmır.', 'Maddə 65.2')],
      'Etibarsız akt hansı andan yararsız sayılır?',
      '⛔ İnzibati akt nə vaxt etibarsızdır?\n\n1. Hansı orqanın qəbul etdiyi bilinmir\n2. Orqanın səlahiyyəti yoxdur\n3. Məcburi rəsmi sənəd forması gözlənilməyib\n4. Məsuliyyət yaradan hərəkət tələb edir\n5. İcrası mümkün deyil\n6. Kimə ünvanlandığı aydın deyil\n\nBelə akt qəbul edildiyi andan heç bir hüquqi nəticə yaratmır (Maddə 65.2).', '#inzibatiicraat'),
  # 14
  car('chain', 'Korrupsiyaya qarşı mübarizə', 'Qohumla bir yerdə işləmək', 'Nə qadağandır, nə olar?', 'Korrupsiyaya qarşı mübarizə haqqında Qanun, Maddə 7', [
      Q('Vəzifəli şəxsin yaxın qohumu bilavasitə onun tabeliyində vəzifə tuta bilməz.', 'İstisna: seçkili vəzifələr və qanunvericilikdə nəzərdə tutulan digər hallar.', 'Korrupsiyaya qarşı mübarizə, Maddə 7 · qısaldılmış mətn'),
      S('Pozuntu varsa', [('30 gün', 'şəxs halı könüllü aradan qaldırır'), ('Başqa vəzifə', 'qaldırılmasa, tabeliyi istisna edən vəzifəyə keçirilir'), ('Azad edilmə', 'keçirmək mümkün deyilsə, biri vəzifədən azad olunur')], 'Maddə 7'),
      L('Maraqların toqquşması', [('Qəbulda', 'şəxsi maraqların xarakteri barədə məlumat verirsən'), ('Sonra', 'qulluq dövründə də məlumat vermək borcun var'), ('Təklif', 'yeni iş təklifi toqquşma yaradırsa, rəhbərinə bildirirsən')], 'Etik davranış qaydaları, Maddə 15')],
      'Eyni orqanda, amma tabelikdə olmadan işləmək olar?',
      '🔗 Yaxın qohumlar və maraqların toqquşması\n\n• Yaxın qohum bilavasitə tabelikdə işləyə bilməz\n• Pozuntunu könüllü aradan qaldırmaq üçün 30 gün verilir\n• Seçkili vəzifələr istisnadır\n• Şəxsi maraqlar barədə qulluğa qəbulda və sonra məlumat verilir\n\nAçar söz: «bilavasitə tabeliyində».', '#korrupsiya #maraqlarıntoqquşması'),
  # 15
  car('clock', 'Əmək Məcəlləsi', 'İş vaxtı: 40, 36, 24', 'Kim həftədə neçə saat işləyir?', 'Əmək Məcəlləsi, Maddə 89–93', [
      T('Həftəlik norma', [('40 saat', 'normal iş vaxtı, gündə 8 saat'), ('36 saat', '16–18 yaş, hamilə qadın, 61–100% əlillik'), ('24 saat', '16 yaşadək işçi')], 'Maddə 89, 91'),
      N('Yaddaş üçün', [('12 saat', 'iş günləri arasında azı istirahət'), ('1 saat', 'bayramqabağı gün qısalır'), ('7 saat', 'altıgünlük həftədə gündəlik norma'), ('≤ 36', 'həkim və müəllimlər üçün həftəlik saat')], 'Maddə 90, 93, 103, 108'),
      X([('17 yaşlı işçi həftədə 24 saat işləyir', '16–18 yaş üçün 36 saat, 16 yaşadək 24 saat'), ('Həkim və müəllim üçün norma 40 saatdır', 'Onların həftəlik iş vaxtı 36 saatdan çox ola bilməz')], 'Maddə 91, 93')],
      '15 yaşlı işçi həftədə ən çoxu neçə saat işləyir?',
      '⏰ Həftəlik iş vaxtı\n\n• 40 saat: normal norma, gündə 8 saat\n• 36 saat: 16–18 yaş, hamilə qadınlar, 61–100% əlilliyi olan işçilər\n• 24 saat: 16 yaşadək işçilər\n\nBayramqabağı iş günü 1 saat qısalır (Maddə 108).', '#əməkməcəlləsi #işvaxtı'),
  # 16
  car('calendarH', 'Əmək Məcəlləsi', 'Bayramdır. İş günüdürmü?', 'Üç bayram iş günüdür', 'Əmək Məcəlləsi, Maddə 105, 106', [
      T('Bayramdır, amma iş günüdür', [('18 oktyabr', 'Müstəqilliyin Bərpası Günü'), ('12 noyabr', 'Konstitusiya günü'), ('17 noyabr', 'Milli Dirçəliş günü')], 'Maddə 105'),
      T('İş günü olmayan bayramlar', [('2 gün', 'Yeni il, Qurban, Ramazan'), ('5 gün', 'Novruz'), ('1 gün', '8 mart, 9 may, 28 may, 15 iyun, 26 iyun'), ('1 gün', '8 noyabr, 9 noyabr, 31 dekabr')], 'Maddə 105'),
      L('Diqqət et', [('20.01', 'Ümumxalq hüzn günü bayram deyil, amma iş günü də deyil'), ('Üst-üstə', 'bayram istirahət gününə düşərsə, istirahət növbəti iş gününə keçir')], 'Maddə 105, 106')],
      '12 noyabr iş günüdür, yoxsa istirahət günü?',
      '📅 Bu üç bayram iş günüdür:\n\n• 18 oktyabr: Müstəqilliyin Bərpası Günü\n• 12 noyabr: Konstitusiya günü\n• 17 noyabr: Milli Dirçəliş günü\n\nQalan bayramlar iş günü sayılmır. Fərqi yadda saxla.', '#əməkməcəlləsi #bayram'),
  # 17
  car('key', 'Dövlət sirri', 'Dövlət sirrinə buraxılış', '3 forma, 5 şərt, yoxlamasız buraxılanlar', 'Dövlət sirri haqqında Qanun, Maddə 21–23', [
      T('Buraxılışın 3 forması', [('1', 'xüsusi əhəmiyyətli məlumatlar'), ('2', 'tam məxfi məlumatlar'), ('3', 'məxfi məlumatlar')], 'Maddə 21.7 · yuxarı forma aşağını əhatə edir (21.8)'),
      L('Buraxılış nəyi tələb edir?', [('1', 'Sirri yaymamaq öhdəliyi'), ('2', 'Məsuliyyət barədə qanunvericiliklə tanışlıq'), ('3', 'Məhdudiyyətlərə yazılı razılıq'), ('4', 'Yoxlamaya yazılı razılıq'), ('5', 'Rəhbərin qərarı')], 'Maddə 21.4'),
      L('Yoxlamasız buraxılanlar', [(None, 'Milli Məclisin deputatları'), (None, 'Hesablama Palatasının üzvləri'), (None, 'Vəzifələrinin icrası zamanı hakimlər'), (None, 'Konstitusiyanın 109-cu maddəsi üzrə təyin olunanlar')], 'Maddə 22.1')],
      'Deputat yoxlamadan keçirilir? Hə və ya yox?',
      '🔑 Dövlət sirri ilə işləməyə buraxılış\n\n• Könüllüdür\n• 3 forması var: xüsusi əhəmiyyətli, tam məxfi, məxfi\n• Yuxarı forma aşağını da əhatə edir\n• Deputatlar, hakimlər və Hesablama Palatasının üzvləri yoxlama tədbirləri olmadan buraxılır, amma məsuliyyət eynidir\n\n(Dövlət sirri haqqında Qanun, Maddə 21, 22)', '#dövlətsirri'),
  # 18
  car('hourglass', 'Normativ hüquqi aktlar', 'Akt nə vaxt qüvvəyə minir?', 'Dərc müddətləri və geriyə qüvvə', 'Normativ hüquqi aktlar haqqında Konstitusiya Qanunu, Maddə 83–87', [
      T('Dərc müddəti', [('72 saat', 'qanunlar və Prezidentin fərmanları'), ('24 saat', 'Milli Məclisin təsdiq etdiyi fərmanlar, təsdiqdən sonra'), ('72 saat', 'Nazirlər Kabinetinin qərarları')], 'Maddə 83'),
      B('Dərc günü', 'Aktda daha gec müddət göstərilməyibsə, o, dərc edildiyi gündən qüvvəyə minir.', 'Maddə 85'),
      V('Geriyə qüvvə', ('Var', ['vəziyyəti yaxşılaşdıran', 'məsuliyyəti aradan qaldıran və ya yüngülləşdirən']), ('Yoxdur', ['vəziyyəti ağırlaşdıran', 'yeni məsuliyyət yaradan']), 'Maddə 87')],
      'Məsuliyyəti ağırlaşdıran akt geriyə qüvvəyə malikdir?',
      '⏳ Normativ hüquqi akt nə vaxt qüvvəyə minir?\n\n• Qanun və fərman 72 saat ərzində dərc olunur\n• Milli Məclisin təsdiq etdiyi fərman: təsdiqdən sonra 24 saat\n• Daha gec müddət yazılmayıbsa, dərc günündən qüvvəyə minir\n• Vəziyyəti yaxşılaşdıran aktın geriyə qüvvəsi var, ağırlaşdıranın yoxdur', '#normativhüquqiaktlar'),
  # 19
  car('padlock', 'Dövlət qulluğu', 'Dövlət qulluqçusuna nə olmaz?', 'Qanunun 20-ci maddəsi sadə dildə', 'Dövlət qulluğu haqqında Qanun, Maddə 20', [
      L('Qadağandır', [(None, 'Əlavə ödənişli vəzifə tutmaq'), (None, 'Tətildə iştirak etmək'), (None, 'Dövlət orqanının işləri üzrə üçüncü şəxsin nümayəndəsi olmaq'), (None, 'Vəzifəsini icra edərkən partiya fəaliyyətində iştirak etmək')], 'Maddə 20.1'),
      V('İcazə lazımdırmı?', ('Lazım deyil', ['elmi fəaliyyət', 'yaradıcılıq fəaliyyəti']), ('Rəhbərin icazəsi lazımdır', ['pedaqoji fəaliyyət']), 'Maddə 20.1.2'),
      B('30 gün', 'Pozuntu barədə xəbərdarlıqdan sonra qulluqçu bu müddətdə seçim edir: dövlət qulluğu, yoxsa başqa fəaliyyət.', 'Maddə 20.3')],
      'Müəllimlik etmək üçün rəhbərin icazəsi lazımdır?',
      '🔒 Dövlət qulluqçusuna nə olmaz?\n\n🚫 Əlavə ödənişli vəzifə\n🚫 Tətildə iştirak\n🚫 Üçüncü şəxsin nümayəndəsi olmaq\n🚫 Qulluq vəzifəsini icra edərkən partiya fəaliyyəti\n\n✅ Elmi və yaradıcılıq fəaliyyəti\n☑️ Pedaqoji fəaliyyət: rəhbərin icazəsi ilə\n\nXəbərdarlıqdan sonra seçim üçün 30 gün verilir.', '#dövlətqulluqçusu'),
  # 20
  car('gauge', 'Dövlət qulluğu', 'Qiymətləndirmə: 50 / 40 / 10', 'İllik qiymət nədən yığılır?', 'Dövlət qulluğu haqqında Qanun, Maddə 30-1', [
      dict(kind='bars', title='Yekun qiymətin tərkibi', rows=[(50, 'tapşırıqların (hədəflərin) icrası'), (40, 'meyarlar üzrə qiymət'), (10, 'əmək intizamı')], ref='Maddə 30-1.9'),
      L('Kim və nə vaxt?', [('Nə vaxt', 'hər təqvim ilinin sonunda'), ('Kim', 'bilavasitə rəhbər'), ('Kimi yox', 'stajçını, sınaq müddətində olanı və 6 aydan az qulluq edəni')], 'Maddə 30-1.1–30-1.3'),
      L('Nəticə çıxandan sonra', [('4', 'qiymət var: əla, yaxşı, kafi, qeyri-kafi'), ('Söhbət', 'yekun qiymətdən sonra qulluqçu ilə müsahibə keçirilir'), ('Şikayət', 'razılaşmasan, inzibati qaydada və məhkəməyə müraciət edə bilərsən')], 'Maddə 30-1.8, 30-1.11, 30-1.14')],
      'Əmək intizamı yekun qiymətin neçə faizidir?',
      '📊 Dövlət qulluqçusu necə qiymətləndirilir?\n\n• 50% tapşırıqların icrası\n• 40% meyarlar\n• 10% əmək intizamı\n\nHər ilin sonunda, bilavasitə rəhbər tərəfindən. Qiymətlər: əla, yaxşı, kafi, qeyri-kafi.\n\nVəzifədə 6 aydan az qulluq edən qiymətləndirilmir.', '#dövlətqulluqçusu #qiymətləndirmə'),
  # 21
  car('awards', 'Dövlət qulluğu', 'İxtisas dərəcələri', 'Kim verir, neçə ildən bir, nə vaxt azalır?', 'Dövlət qulluğu haqqında Qanun, Maddə 16, 17', [
      V('Kim verir?', ('Prezident', ['3-cü dərəcə dövlət müşaviri və yuxarı']), ('Orqanın rəhbəri', ['baş dövlət qulluğu müşaviri və aşağı']), 'Maddə 17'),
      T('Dərəcədə qulluq müddəti', [('3 il', '3–5-ci təsnifat vəzifələr'), ('2 il', '6–7-ci təsnifat vəzifələr')], 'Maddə 17 · inzibati vəzifələr'),
      L('İncə məqamlar', [('İlk dəfə', 'həmin təsnifat üzrə ən kiçik dərəcə verilir'), ('Tez', 'nümunəvi qulluğa görə, müddətin azı yarısı keçəndən sonra'), ('Aşağı', 'intizam tənbehi ilə ildə 1 dəfə, 1 pillə')], 'Maddə 17')],
      '3-cü dərəcə dövlət müşavirini kim verir?',
      '🎖 Dövlət qulluğunda ixtisas dərəcələri\n\n• 3-cü dərəcə dövlət müşaviri və yuxarı: Prezident\n• Ondan aşağı: dövlət orqanının rəhbəri\n• Müddət: 3–5-ci təsnifatda 3 il, 6–7-ci təsnifatda 2 il\n• İlk dəfə ən kiçik dərəcə verilir\n\nYadda saxla: «vaxtından əvvəl» üçün müddətin azı yarısı keçməlidir.', '#ixtisasdərəcəsi'),
  # 22
  car('calendar65', 'Dövlət qulluğu', '65 yaş həddi', 'Müddət nə vaxt və neçə il uzadılır?', 'Dövlət qulluğu haqqında Qanun, Maddə 32-1', [
      B('65', 'Dövlət qulluğunda olmanın yaş həddi. Sonrakı uzadılma yalnız qulluqçunun razılığı ilə mümkündür.', 'Maddə 32-1.1, 32-1.7'),
      N('Uzadılma', [('1 il', 'hər dəfə ən çoxu'), ('5 il', 'cəmi ən çoxu'), ('Rəhbər', 'orqanın rəhbəri uzadır'), ('Razılıq', 'qulluqçunun razılığı şərtdir')], 'Maddə 32-1.2, 32-1.7'),
      X([('Müddət birdəfəlik 5 il uzadılır', 'Hər dəfə 1 ildən çox olmayaraq'), ('Yaş həddi 60-dır', 'Yaş həddi 65-dir')], 'Maddə 32-1')],
      'Yaş həddindən sonra müddət cəmi neçə il uzadıla bilər?',
      '📅 Dövlət qulluğunda yaş həddi: 65\n\n• Hər dəfə ən çoxu 1 il uzadılır\n• Cəmi ən çoxu 5 il\n• Yalnız qulluqçunun razılığı ilə\n• Uzadan: dövlət orqanının rəhbəri\n\n«1 il» və «5 il» rəqəmlərini qarışdırma.', '#yaşhəddi'),
  # 23
  car('capitol', 'Konstitusiya', 'Prezident vəzifədən getdikdə', 'Səlahiyyəti kim icra edir? İmpiçment necə olur?', 'Konstitusiya, Maddə 104, 105, 107', [
      S('Səlahiyyətlərin icra sırası', [('Birinci vitse-prezident', 'ilk sırada'), ('Vitse-prezident', 'Prezidentin müəyyən etdiyi ardıcıllıqla'), ('Baş nazir', 'vitse-prezidentlər icra edə bilmədikdə'), ('Milli Məclisin sədri', 'Baş nazir də icra edə bilmədikdə')], 'Maddə 105'),
      T('Yaddaş üçün rəqəmlər', [('60 gün', 'növbədənkənar seçki'), ('95 səs', 'vəzifədən kənarlaşdırma qərarı'), ('30 gün', 'Ali Məhkəmənin rəyi'), ('2 ay', 'qərar bu müddətdə qəbul olunmalıdır')], 'Maddə 105, 107'),
      X([('İmpiçment təşəbbüsü Milli Məclisindir', 'Təşəbbüs Konstitusiya Məhkəməsinindir'), ('Səlahiyyəti əvvəlcə Baş nazir icra edir', 'Əvvəlcə Birinci vitse-prezident')], 'Maddə 105, 107')],
      'İmpiçment üçün neçə səs çoxluğu lazımdır?',
      '🏛 Prezident vaxtından əvvəl vəzifədən getdikdə\n\nSıra: Birinci vitse-prezident → vitse-prezident → Baş nazir → Milli Məclisin sədri\n\n• 60 gün müddətində növbədənkənar seçki\n• Vəzifədən kənarlaşdırma: Konstitusiya Məhkəməsinin təşəbbüsü, Ali Məhkəmənin rəyi, Milli Məclisin 95 səsi\n\n(Maddə 104, 105, 107)', '#prezident #konstitusiya'),
  # 24
  car('folder', 'İnformasiya', 'Məxfi, yoxsa konfidensial?', 'Məhdud məlumatın iki növü', 'İnformasiya əldə etmək haqqında Qanun, Maddə 34', [
      V('Məhdud məlumat', ('Məxfi', ['dövlət sirri']), ('Konfidensial', ['peşə sirri', 'kommersiya sirri', 'istintaq və məhkəmə sirri']), 'Maddə 34'),
      L('Fərdi məlumat üzrə hüquqların', [('1', 'Özün haqqında məlumatla tanış olmaq'), ('2', 'Hansı məqsədlə istifadə edildiyini bilmək'), ('3', 'Dəqiqləşdirilməsini tələb etmək')], 'Məlumat azadlığı haqqında Qanun, Maddə 14'),
      X([('Kommersiya sirri məxfi məlumatdır', 'Kommersiya sirri konfidensialdır'), ('Dövlət sirri konfidensial məlumatdır', 'Dövlət sirri məxfi məlumatdır')], 'İnformasiya əldə etmək haqqında Qanun, Maddə 34')],
      'Kommersiya sirri: məxfi, yoxsa konfidensial?',
      '🗂 Məxfi və konfidensial eyni deyil\n\n• Məxfi: dövlət sirri\n• Konfidensial: peşə, kommersiya, istintaq və məhkəmə sirri\n\nYadda saxlamaq üçün: dövlətinki məxfidir, peşənin və işinki konfidensial.\n\nÖzün haqqında məlumatla tanış olmaq və onun dəqiqləşdirilməsini tələb etmək hüququn var.', '#informasiya #fərdiməlumat'),
  # 25
  car('puzzle', 'Müqayisə', 'Qarışdırılan 6 anlayış', 'Bir sözün fərqi bir baldır', 'Bir neçə qanundan seçmə', [
      V('Fərman, yoxsa sərəncam?', ('Fərman', ['ümumi qayda müəyyən edir']), ('Sərəncam', ['başqa məsələlər üzrə']), 'Konstitusiya, Maddə 113'),
      V('Amnistiya, yoxsa əfv?', ('Amnistiya', ['Milli Məclis həll edir']), ('Əfvetmə', ['Prezident həyata keçirir']), 'Konstitusiya, Maddə 95.19, 109'),
      V('Apellyasiya, yoxsa kassasiya?', ('Apellyasiya', ['apellyasiya məhkəmələri', 'yuxarı instansiya']), ('Kassasiya', ['Ali Məhkəmə', 'ali məhkəmə orqanı']), 'Konstitusiya, Maddə 131, 132')],
      'Ən çox hansı iki anlayışı qarışdırırsan?',
      '🧩 Asan qarışdırılan anlayışlar\n\n• Fərman ümumi qayda müəyyən edir, sərəncam başqa məsələlər üzrədir (Maddə 113)\n• Amnistiyanı Milli Məclis, əfvi Prezident həll edir\n• Kassasiya Ali Məhkəmənin, apellyasiya apellyasiya məhkəmələrinin işidir\n\nSən ən çox hansını qarışdırırsan? Şərhdə yaz 👇', '#konstitusiya #müqayisə'),
  # 26
  car('numbers', 'Təkrar', 'İmtahan həftəsi: 12 rəqəm', 'Son gecə bir dəfə bax', 'Konstitusiya və Dövlət qulluğu haqqında Qanun', [
      N('Səslər və üzvlər', [('125', 'Milli Məclisin deputatı'), ('9', 'Konstitusiya Məhkəməsinin hakimi'), ('95', 'Konstitusiya qanunu üçün səs'), ('40 min', 'vətəndaşın qanun təşəbbüsü')], 'Konstitusiya, Maddə 82, 96, 130, 156'),
      N('Müddətlər', [('7 il', 'Prezidentin səlahiyyəti'), ('5 il', 'Milli Məclisin səlahiyyəti'), ('56 gün', 'qanunun imzalanması'), ('24 saat', 'fərman Milli Məclisin təsdiqinə')], 'Konstitusiya, Maddə 84, 101, 110–112'),
      N('Dövlət qulluğu', [('6 + 3 ay', 'staj və sınaq'), ('5 il', 'sertifikatın qüvvəsi'), ('65', 'yaş həddi'), ('55 ₼', 'hədiyyə həddi')], 'Dövlət qulluğu, Maddə 28, 32-1 · Korrupsiya, Maddə 8')],
      'Bu 12 rəqəmdən hansını səhv salırsan?',
      '🔢 İmtahandan əvvəl 12 rəqəm\n\n125 · 9 · 95 · 40 min\n7 il · 5 il · 56 gün · 24 saat\n6+3 ay · 5 il · 65 · 55 ₼\n\nHər birini gördükdə nəyə aid olduğunu ucadan de. Çaşdığın rəqəmin maddəsinə qayıt.\n\nMart imtahanlarına girən hər kəsə uğurlar! 💪', '#rəqəmlər #imtahan'),
]
