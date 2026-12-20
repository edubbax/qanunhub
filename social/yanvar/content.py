# QanunHub Instagram: 21.12.2026 – 31.01.2027. Slide content and captions for every post in plan.json.
# Facts come from the law texts in the QanunHub content base (content/build/content.json).
# Slide kinds: cover, list, big, inst, feature, ranks, q, a, cta, special.

TAGS_BASE = '#qanunhub #dövlətqulluğu #dqmimtahan #imtahanahazırlıq #azərbaycan #hüquq'

# ---------------------------------------------------------------- Column 1: QanunHub + institutions
COL1 = [
  # 1 Tanış ol
  dict(slides=[dict(kind='feature', kicker='Tanış ol', title='QanunHub', sub='Dövlət qulluğu imtahanının qanunvericilik hissəsinə telefonda hazırlaş.',
        stats=[('18', 'qanun və məcəllə'), ('384', 'qısa dərs'), ('1 867', 'izah kartı'), ('3 700+', 'yoxlanılmış sual')])],
       cap='Dövlət qulluğu imtahanına hazırlaşırsan? 📚\n\nQanunHub-da qanunun öz mətni qısa kartlara bölünüb: öyrən → yoxla → yadda saxla.\n\n✅ 18 qanun və məcəllə\n✅ 384 qısa dərs\n✅ 1 867 izah kartı\n✅ 3 700+ yoxlanılmış sual\n\nGündə 10–20 dəqiqə kifayətdir. Hər səhv sualın izahı qanunun öz sözləri ilə verilir.\n\n🔗 Link bioda',
       tags='#qanunhub #dövlətqulluğu #dqmimtahan #imtahanahazırlıq #azərbaycan #hüquq #qanunvericilik'),
  # 2 Milli Məclis
  dict(slides=[dict(kind='inst', kicker='Qurum', title='Milli Məclis', sub='Qanunvericilik hakimiyyəti',
        facts=[('125', 'deputat', 'Maddə 82'), ('5 il', 'hər çağırışın səlahiyyət müddəti', 'Maddə 84.I'),
               ('Majoritar', 'seçki sistemi', 'Maddə 83'), ('Hesablama Palatası', 'Milli Məclis tərəfindən yaradılır', 'Maddə 92')])],
       cap='🏛 Milli Məclis — qısa və dəqiq\n\n• 125 deputatdan ibarətdir (Maddə 82)\n• Hər çağırışın səlahiyyət müddəti 5 ildir (Maddə 84.I)\n• Deputatlar majoritar seçki sistemi ilə seçilir (Maddə 83)\n• Hesablama Palatasını Milli Məclis yaradır (Maddə 92)\n\nİmtahanda tez-tez soruşulur: «125» və «5 il» rəqəmlərini qarışdırma.\n\nYadda saxla 📌 Dostunla paylaş.\n\n🔗 Link bioda',
       tags='#millimeclis #konstitusiya ' + TAGS_BASE),
  # 3 Rütbə sistemi
  dict(slides=[dict(kind='ranks', kicker='Rütbə sistemi', title='Gizirdən Ordu generalına', sub='13 rütbə. Hər biri öyrənməklə qazanılır.')],
       cap='🎖 QanunHub-da hər öyrənən bir rütbə daşıyır.\n\nGizir → Baş gizir → Kiçik leytenant → Leytenant → Baş leytenant → Kapitan → Mayor → Polkovnik-leytenant → Polkovnik → General-mayor → General-leytenant → General-polkovnik → Ordu generalı.\n\nPaqondakı ulduzlar sənin hazırlığını göstərir. Sən hansı rütbədəsən? Şərhdə yaz 👇\n\n🔗 Link bioda',
       tags='#rütbə #motivasiya ' + TAGS_BASE),
  # 4 Konstitusiya Məhkəməsi
  dict(slides=[dict(kind='inst', kicker='Qurum', title='Konstitusiya Məhkəməsi', sub='Konstitusiya nəzarəti orqanı',
        facts=[('9', 'hakim', 'Maddə 130.I'), ('Milli Məclis', 'hakimləri Prezidentin təqdimatı ilə təyin edir', 'Maddə 130.II'),
               ('Sorğu', 'Prezident, Milli Məclis, Nazirlər Kabineti, Ali Məhkəmə, Prokurorluq, Naxçıvan MR Ali Məclisi', 'Maddə 130.III'),
               ('Şikayət', 'hüququ pozulan hər kəs qanunla müəyyən qaydada verə bilər', 'Maddə 130.V')])],
       cap='⚖️ Konstitusiya Məhkəməsi\n\n• 9 hakimdən ibarətdir (Maddə 130.I)\n• Hakimlərini Prezidentin təqdimatı ilə Milli Məclis təyin edir (Maddə 130.II)\n• Sorğu verənlər: Prezident, Milli Məclis, Nazirlər Kabineti, Ali Məhkəmə, Prokurorluq, Naxçıvan MR Ali Məclisi (Maddə 130.III)\n• Hüquq və azadlıqları pozulan hər kəs qanunla müəyyən qaydada şikayət verə bilər (Maddə 130.V)\n\nSaxla, imtahandan əvvəl bir də bax 📌\n\n🔗 Link bioda',
       tags='#konstitusiyaməhkəməsi #konstitusiya ' + TAGS_BASE),
  # 5 Rütbə necə qazanılır
  dict(slides=[dict(kind='feature', kicker='Rütbə necə qazanılır', title='Xal + ardıcıllıq = rütbə', sub='Hər dərsdən qazandığın XP rütbə balına çevrilir. Ardıcıl günlər onu artırır.',
        stats=[('×2', '30 günlük ardıcıllıqda rütbə balı'), ('−40', 'dərsdə ulduzlar bitəndə'), ('−60', 'mətni oxumadan tələsik cavabda'), ('−5%', 'məşq etmədiyin hər gün')])],
       cap='Rütbə necə qazanılır? 🎖\n\n➕ Hər dərsdən qazandığın XP rütbə balına çevrilir\n🔥 Ardıcıl günlər çarpanı artırır: 30 günlük seriyada bal ×2\n➖ Dərsdə ulduzlar bitərsə −40, mətni oxumadan tələsik cavab verərsən −60\n📉 Məşq etmədiyin gün balın 5%-i (ən azı 80 bal) azalır\n\nYəni rütbə şansla yox, nizamlı məşqlə gəlir.\n\n🔗 Link bioda',
       tags='#rütbə #motivasiya ' + TAGS_BASE),
  # 6 Ombudsman
  dict(slides=[dict(kind='inst', kicker='Qurum', title='Ombudsman', sub='İnsan hüquqları üzrə müvəkkil',
        facts=[('83 səs', 'Milli Məclis Prezidentin təqdim etdiyi 3 namizəddən seçir', 'Maddə 2'), ('7 il', 'səlahiyyət müddəti, ən çoxu 2 dəfə', 'Maddə 4'),
               ('1 il', 'pozuntudan sonra şikayət vermə müddəti', 'Maddə 8.4'), ('Hər kəs', 'vətəndaş, əcnəbi, vətəndaşlığı olmayan şəxs, hüquqi şəxs', 'Maddə 8.1')])],
       cap='🛡 Ombudsman — İnsan hüquqları üzrə müvəkkil\n\n• Prezidentin təqdim etdiyi 3 namizəddən Milli Məclis 83 səs çoxluğu ilə seçir\n• Səlahiyyət müddəti 7 ildir, eyni şəxs ən çoxu 2 dəfə seçilə bilər\n• Şikayət pozuntudan sonra 1 il ərzində verilir\n• Müraciət edə bilənlər: vətəndaşlar, əcnəbilər, vətəndaşlığı olmayan şəxslər, hüquqi şəxslər\n\n(Ombudsman haqqında Konstitusiya Qanunu)\n\n🔗 Link bioda',
       tags='#ombudsman #insanhüquqları ' + TAGS_BASE),
  # 7 Prezident
  dict(slides=[dict(kind='inst', kicker='Qurum', title='Prezident', sub='Dövlətin başçısı və icra hakimiyyəti',
        facts=[('7 il', 'səlahiyyət müddəti', 'Maddə 101.I'), ('50%+', 'səsvermədə iştirak edənlərin yarısından çoxu', 'Maddə 101.II'),
               ('3 gün', 'nəticə elan ediləndən sonra and içmə müddəti', 'Maddə 103.I'), ('KM hakimləri', 'andiçmədə iştirak edirlər', 'Maddə 103.I')])],
       cap='🇦🇿 Prezident — Konstitusiyada nə yazılıb?\n\n• 7 il müddətinə seçilir (Maddə 101.I)\n• Səsvermədə iştirak edənlərin yarısından çoxunun səsi ilə seçilir (Maddə 101.II)\n• Seçki yekunları elan olunduğu gündən 3 gün ərzində and içir (Maddə 103.I)\n• And Konstitusiya Məhkəməsi hakimlərinin iştirakı ilə içilir\n\n«3 gün» imtahanda çox soruşulan rəqəmdir 📌\n\n🔗 Link bioda',
       tags='#prezident #konstitusiya ' + TAGS_BASE),
  # 8 Generallıq yolu
  dict(slides=[dict(kind='feature', kicker='Generallıq yolu', title='General olmaq üçün bal azdır', sub='General rütbələri üçün ardıcıl məşq günləri də tələb olunur.',
        stats=[('14 gün', 'General-mayor'), ('21 gün', 'General-leytenant'), ('30 gün', 'General-polkovnik'), ('45 gün', 'Ordu generalı')])],
       cap='⭐ Generallıq yolu\n\nPolkovnikə qədər rütbəni bal həll edir. Generallıqda isə ardıcıl günlər də lazımdır:\n\n• General-mayor — 14 gün ardıcıl\n• General-leytenant — 21 gün\n• General-polkovnik — 30 gün\n• Ordu generalı — 45 gün\n\nYeni ilə yeni seriya ilə başla 🔥\n\n🔗 Link bioda',
       tags='#rütbə #general #motivasiya ' + TAGS_BASE),
  # 9 Nazirlər Kabineti
  dict(slides=[dict(kind='inst', kicker='Qurum', title='Nazirlər Kabineti', sub='Prezidentin yuxarı icra orqanı',
        facts=[('Yaradır', 'Prezident, icra səlahiyyətlərinin təşkili üçün', 'Maddə 114.I'), ('Tabedir', 'Prezidentə və onun qarşısında cavabdehdir', 'Maddə 114.III'),
               ('İş qaydası', 'Prezident müəyyənləşdirir', 'Maddə 114.IV'), ('Baş nazir', 'Milli Məclisin razılığı ilə təyin edilir', 'Maddə 109.4')])],
       cap='🏢 Nazirlər Kabineti\n\n• Prezident icra səlahiyyətlərinin həyata keçirilməsinin təşkili üçün yaradır (Maddə 114.I)\n• Prezidentin yuxarı icra orqanıdır (Maddə 114.II)\n• Prezidentə tabedir və onun qarşısında cavabdehdir (Maddə 114.III)\n• İş qaydasını Prezident müəyyənləşdirir (Maddə 114.IV)\n• Baş nazir Milli Məclisin razılığı ilə təyin edilir (Maddə 109.4)\n\n🔗 Link bioda',
       tags='#nazirlərkabineti #konstitusiya ' + TAGS_BASE),
  # 10 Paqondakı ulduzlar
  dict(slides=[dict(kind='feature', kicker='Paqondakı ulduzlar', title='Ulduzlar rütbəni göstərir', sub='Kiçik zabitlərdə 1–4, böyük zabitlərdə 1–3, generallarda 1–3 ulduz.',
        stats=[('1–4', 'Kiçik leytenant → Kapitan'), ('1–3', 'Mayor → Polkovnik'), ('1–3', 'General-mayor → General-polkovnik'), ('1 böyük', 'Ordu generalı')])],
       cap='⭐ Paqondakı ulduzları oxumağı bilirsən?\n\n• Kiçik zabitlər: Kiçik leytenant 1, Leytenant 2, Baş leytenant 3, Kapitan 4 ulduz\n• Böyük zabitlər: Mayor 1, Polkovnik-leytenant 2, Polkovnik 3 ulduz\n• Generallar: General-mayor 1, General-leytenant 2, General-polkovnik 3 ulduz\n• Ordu generalı: 1 böyük ulduz\n\nQanunHub-da paqonun profilində görünür. Növbəti ulduz sənindir 💪\n\n🔗 Link bioda',
       tags='#rütbə #paqon #motivasiya ' + TAGS_BASE),
  # 11 Ali Məhkəmə
  dict(slides=[dict(kind='inst', kicker='Qurum', title='Ali Məhkəmə', sub='Ali məhkəmə orqanı',
        facts=[('Kassasiya', 'qaydasında ədalət mühakiməsini həyata keçirir', 'Maddə 131.I'), ('İzahat', 'məhkəmə praktikasına aid məsələlər üzrə verir', 'Maddə 131.I'),
               ('Milli Məclis', 'hakimləri Prezidentin təqdimatı ilə təyin edir', 'Maddə 131.II'), ('Ali kateqoriya', 'dövlət orqanıdır', 'DQ M.8.1.1')])],
       cap='⚖️ Ali Məhkəmə\n\n• Mülki, cinayət və digər işlər üzrə ali məhkəmə orqanıdır\n• Kassasiya qaydasında ədalət mühakiməsini həyata keçirir\n• Məhkəmə praktikasına aid məsələlər üzrə izahatlar verir (Maddə 131.I)\n• Hakimlərini Prezidentin təqdimatı ilə Milli Məclis təyin edir (Maddə 131.II)\n• Qərarları dərc edilməlidir (Maddə 131.III)\n• Dövlət qulluğu qanununa görə ali kateqoriya dövlət orqanıdır\n\n🔗 Link bioda',
       tags='#alimehkeme #məhkəmə ' + TAGS_BASE),
  # 12 Dəmir iradə
  dict(slides=[dict(kind='feature', kicker='Medal', title='«Dəmir iradə»', sub='Ardıcıl məşq günlərinə verilən medal.',
        stats=[('7 gün', 'I dərəcə'), ('30 gün', 'II dərəcə'), ('100 gün', 'III dərəcə'), ('2', 'ayda «dondurma» seriyanı qoruyur')])],
       cap='🔥 «Dəmir iradə» medalı\n\nArdıcıl məşq günlərinə görə verilir:\n• 7 gün\n• 30 gün\n• 100 gün\n\nBir gün qaçırsan? Ayda iki «dondurma» seriyanı qoruyur.\n\nSənin indiki seriyan neçə gündür? Şərhdə yaz 👇\n\n🔗 Link bioda',
       tags='#medal #ardıcıllıq #motivasiya ' + TAGS_BASE),
  # 13 Prokurorluq
  dict(slides=[dict(kind='inst', kicker='Qurum', title='Prokurorluq', sub='Vahid mərkəzləşdirilmiş orqan',
        facts=[('Nəzarət', 'qanunların icra və tətbiqinə', 'Maddə 133.I'), ('İttiham', 'məhkəmədə dövlət ittihamını müdafiə edir', 'Maddə 133.I'),
               ('Tabelik', 'ərazi və ixtisaslaşdırılmış prokurorlar Baş prokurora tabedir', 'Maddə 133.II'), ('1-ci kateqoriya', 'Baş Prokurorluq', 'DQ M.8.1.2')])],
       cap='⚖️ Prokurorluq\n\n• Qanunların icra və tətbiqinə nəzarət edir\n• Qanunla nəzərdə tutulmuş hallarda cinayət işi başlayır və istintaq aparır\n• Məhkəmədə dövlət ittihamını müdafiə edir, iddia qaldırır, protest verir (Maddə 133.I)\n• Ərazi və ixtisaslaşdırılmış prokurorların Baş prokurora tabeliyinə əsaslanan vahid mərkəzləşdirilmiş orqandır (Maddə 133.II)\n• Baş Prokurorluq 1-ci kateqoriya dövlət orqanıdır\n\n🔗 Link bioda',
       tags='#prokurorluq #konstitusiya ' + TAGS_BASE),
  # 14 Diqqətli göz
  dict(slides=[dict(kind='feature', kicker='Nişan', title='«Diqqətli göz»', sub='Sualda səhv gördün? Bildir. Təsdiqlənsə nişan sənindir.',
        stats=[('1', 'təsdiqlənmiş bildiriş — I dərəcə'), ('5', 'təsdiqlənmiş bildiriş — II dərəcə'), ('Hər sualda', '«Sualda səhv var» düyməsi'), ('Qanun', 'cavab açarları qanun mətni ilə yoxlanılır')])],
       cap='👁 «Diqqətli göz» nişanı\n\nQanunHub-da hər sualda «Sualda səhv var» düyməsi var. Cavab açarında və ya mətndə səhv görsən, bildir.\n\nBildirişin yoxlanılıb təsdiqlənsə:\n• 1 təsdiq — I dərəcə\n• 5 təsdiq — II dərəcə\n\nBirlikdə bazanı daha dəqiq edirik 🤝\n\n🔗 Link bioda',
       tags='#nişan #motivasiya ' + TAGS_BASE),
  # 15 Hesablama Palatası
  dict(slides=[dict(kind='inst', kicker='Qurum', title='Hesablama Palatası', sub='Dövlət maliyyə nəzarəti',
        facts=[('Milli Məclis', 'Hesablama Palatasını yaradır', 'Maddə 92'), ('1-ci kateqoriya', 'dövlət orqanıdır', 'DQ M.8.1.2'),
               ('Bir sırada', 'Baş Prokurorluq, Naxçıvan MR Ali Məclisi ilə', 'DQ M.8.1.2'), ('Sual', '«Hesablama Palatasını kim yaradır?»', 'İmtahan')])],
       cap='📊 Hesablama Palatası\n\n• Konstitusiyanın 92-ci maddəsinə görə Hesablama Palatasını Milli Məclis yaradır\n• Dövlət qulluğu qanununa görə 1-ci kateqoriya dövlət orqanıdır — Baş Prokurorluq, Naxçıvan MR Ali Məclisi ilə eyni sırada (Maddə 8.1.2)\n\nTələ sual: «Hesablama Palatasını Prezident yaradır» — YANLIŞDIR ❌\n\n🔗 Link bioda',
       tags='#hesablamapalatası #konstitusiya ' + TAGS_BASE),
  # 16 Mərkəzi Bank
  dict(slides=[dict(kind='inst', kicker='Qurum', title='Mərkəzi Bank', sub='Konstitusiyanın 19-cu maddəsi',
        facts=[('Manat', 'Azərbaycanın pul vahididir', 'Maddə 19.I'), ('Yalnız MB', 'pul nişanlarını tədavülə buraxır və çıxarır', 'Maddə 19.II'),
               ('Müstəsna', 'dövlət mülkiyyətindədir', 'Maddə 19.II'), ('Qadağan', 'manatdan başqa pul vahidi ilə ödəniş', 'Maddə 19.III')])],
       cap='🏦 Mərkəzi Bank — Konstitusiyada\n\n• Pul vahidi manatdır (Maddə 19.I)\n• Pul nişanlarını tədavülə buraxmaq və tədavüldən çıxarmaq hüququ yalnız Mərkəzi Banka mənsubdur\n• Mərkəzi Bank dövlətin müstəsna mülkiyyətindədir (Maddə 19.II)\n• Ölkə ərazisində manatdan başqa pul vahidinin ödəniş vasitəsi kimi işlədilməsi qadağandır (Maddə 19.III)\n\n🔗 Link bioda',
       tags='#mərkəzibank #manat #konstitusiya ' + TAGS_BASE),
  # 17 Yarışlar və sertifikat
  dict(slides=[dict(kind='feature', kicker='Yarışlar', title='Eyni suallar. Bir lövhə.', sub='Yarışda hamı eyni sualları cavablandırır. Qaliblər sertifikat alır.',
        stats=[('Top 3', 'yarış mükafatçısı'), ('PDF', 'yoxlanıla bilən sertifikat'), ('Həftəlik', 'və aylıq reytinq'), ('Medal', '«Yarış qalibi», «Yarış mükafatçısı»')])],
       cap='🏆 QanunHub yarışları\n\n• Bütün iştirakçılar eyni sualları cavablandırır\n• İlk üçlüyə düşənlər yoxlanıla bilən PDF sertifikat alır\n• «Yarış mükafatçısı» və «Yarış qalibi» medalları\n• Botvari sürətli cavablar sayılmır\n\nNövbəti yarışda görüşək 💪\n\n🔗 Link bioda',
       tags='#yarış #sertifikat ' + TAGS_BASE),
  # 18 Bələdiyyələr
  dict(slides=[dict(kind='inst', kicker='Qurum', title='Bələdiyyələr', sub='Yerli özünüidarəetmə',
        facts=[('Seçki', 'bələdiyyələr seçkilər əsasında yaradılır', 'Maddə 142'), ('Özünüidarə', 'yerli özünüidarəetməni həyata keçirir', 'Maddə 142'),
               ('IV bölmə', 'Konstitusiyada ayrıca bölmədir', 'Konstitusiya'), ('KM', 'bələdiyyə aktlarının uyğunluğunu yoxlaya bilər', 'Maddə 130.III.5')])],
       cap='🏘 Bələdiyyələr\n\n• Yerli özünüidarəetməni bələdiyyələr həyata keçirir\n• Bələdiyyələr seçkilər əsasında yaradılır (Maddə 142)\n• Konstitusiyada «Yerli özünüidarəetmə» ayrıca — IV bölmədir\n• Bələdiyyə aktlarının Konstitusiyaya və qanunlara uyğunluğunu Konstitusiya Məhkəməsi yoxlaya bilər (Maddə 130.III)\n\n🔗 Link bioda',
       tags='#bələdiyyə #konstitusiya ' + TAGS_BASE),
  # 19 Sınaq imtahanı
  dict(slides=[dict(kind='feature', kicker='Sınaq imtahanı', title='İmtahan gününü əvvəlcədən yaşa', sub='Real formatda, vaxt sayğacı ilə, öz keçid balına görə.',
        stats=[('40', 'tapşırıq'), ('50 dəq', 'vaxt'), ('Keçid balı', 'alt qrupuna uyğun'), ('Medal', '«Sınaq qəhrəmanı», «Qızıl sınaq»')])],
       cap='📝 Sınaq imtahanı\n\n• 40 tapşırıq\n• 50 dəqiqə, vaxt sayğacı ilə\n• Keçid balı alt qrupuna uyğun hesablanır\n• Sonda hər səhvin izahı\n\nSınaqdan keçdikcə «Sınaq qəhrəmanı», 90%-dən yuxarı nəticələr üçün «Qızıl sınaq» medalı 🥇\n\n🔗 Link bioda',
       tags='#sınaqimtahanı #test ' + TAGS_BASE),
  # 20 Naxçıvan MR
  dict(slides=[dict(kind='inst', kicker='Qurum', title='Naxçıvan MR Ali Məclisi', sub='Muxtar respublikanın qanunvericilik orqanı',
        facts=[('Muxtar dövlət', 'Naxçıvan MR Azərbaycanın tərkibindədir', 'Maddə 134'), ('1-ci kateqoriya', 'dövlət orqanıdır', 'DQ M.8.1.2'),
               ('KM-yə sorğu', 'verə bilən orqanlardandır', 'Maddə 130.III'), ('Tələ', 'ali kateqoriya deyil', 'DQ M.8.1')])],
       cap='🏛 Naxçıvan Muxtar Respublikasının Ali Məclisi\n\n• Naxçıvan MR Azərbaycan Respublikasının tərkibində muxtar dövlətdir (Maddə 134)\n• Ali Məclis dövlət qulluğu qanununa görə 1-ci kateqoriya dövlət orqanıdır (Maddə 8.1.2)\n• Konstitusiya Məhkəməsinə sorğu verə bilən orqanlardandır (Maddə 130.III)\n\nTələ: Ali Məclis «ali kateqoriya» deyil — 1-ci kateqoriyadır ❗\n\n🔗 Link bioda',
       tags='#naxçıvan #konstitusiya ' + TAGS_BASE),
  # 21 Gündəlik təkrar
  dict(slides=[dict(kind='feature', kicker='Aralıqlı təkrar', title='Unutmağa qoymayan sistem', sub='Sual unudulmağa başlayanda yenidən qarşına çıxır.',
        stats=[('10 dəq', 'ilk təkrar'), ('1 gün', 'sonra'), ('3 gün', 'sonra'), ('7+ gün', 'və daha uzun aralıqlar')])],
       cap='🔁 Aralıqlı təkrar\n\nOxuduğunun çoxunu bir həftəyə unuduruq. QanunHub sualı unutmağa başladığın anda geri gətirir:\n\n10 dəqiqə → 1 gün → 3 gün → 7 gün → ...\n\nİmtahan tarixini yazsan, plan ona uyğunlaşır. Səhv etdiyin suallar isə daha tez qayıdır.\n\n🔗 Link bioda',
       tags='#təkrar #yaddaş ' + TAGS_BASE),
  # 22 Korrupsiya Komissiyası
  dict(slides=[dict(kind='inst', kicker='Qurum', title='Korrupsiyaya qarşı mübarizə üzrə Komissiya', sub='İxtisaslaşdırılmış qarşısıalma orqanı',
        facts=[('3 hakimiyyət', 'üzvlərini icra, qanunvericilik və məhkəmə hakimiyyəti təyin edir', 'Korr. M.4.3'), ('Hüquq mühafizə', 'inzibati və cinayət məsuliyyəti olan hallarda mübarizə aparır', 'Korr. M.4.1'),
               ('İxtisaslaşmış', 'korrupsiyanın qarşısının alınması sahəsində', 'Korr. M.4.2'), ('4 növ', 'məsuliyyət: intizam, mülki, inzibati, cinayət', 'Korr. M.10')])],
       cap='🛑 Korrupsiyaya qarşı mübarizə üzrə Komissiya\n\n• Korrupsiyanın qarşısının alınması üzrə ixtisaslaşdırılmış orqandır\n• Üzvlərini icra, qanunvericilik və məhkəmə hakimiyyəti orqanları təyin edir (Maddə 4.3)\n• Səlahiyyətləri qanunla təsdiq edilən Əsasnamə ilə müəyyən olunur\n• İnzibati və cinayət məsuliyyəti olan hallarda mübarizəni hüquq mühafizə orqanları aparır (Maddə 4.1)\n• Korrupsiya hüquqpozmasına görə intizam, mülki, inzibati və cinayət məsuliyyəti yaranır (Maddə 10)\n\n(Korrupsiyaya qarşı mübarizə haqqında Qanun)\n\n🔗 Link bioda',
       tags='#korrupsiya #şəffaflıq ' + TAGS_BASE),
  # 23 Rəqəm məşqi
  dict(slides=[dict(kind='feature', kicker='Rəqəm məşqi', title='«14 gün», «83 səs», «24 saat»', sub='İmtahanda ən çox çaşdıran rəqəmlərə ayrıca məşq.',
        stats=[('10', 'sual hər məşqdə'), ('Qanunun', 'öz cümləsindən'), ('Müddətlər', 'səs sayları, faizlər'), ('0', 'ulduz xərcləmir')])],
       cap='🔢 Rəqəm məşqi\n\nİmtahanda ən çox səhv rəqəmlərdə olur: 15 iş günü, yoxsa 30? 83 səs, yoxsa 63?\n\nRəqəm məşqində qanunun öz cümləsi verilir, rəqəmi sən tamamlayırsan:\n• hər məşqdə 10 sual\n• müddətlər, səs sayları, faizlər\n• ulduz xərcləmir\n\n🔗 Link bioda',
       tags='#rəqəmlər #yaddaş ' + TAGS_BASE),
  # 24 Apellyasiya Şurası
  dict(slides=[dict(kind='inst', kicker='Qurum', title='Apellyasiya Şurası', sub='İnzibati icraat haqqında Qanun',
        facts=[('Mübahisə', 'inzibati orqanlar arasında aidiyyət və səlahiyyət mübahisələri', 'İİ M.4.3'), ('Prezident yanında', 'yaradılmış komissiya həll edir', 'İİ M.4.3'),
               ('İnzibati icraat', 'müddəti 30 gün, ən çoxu 90 gün', 'İİ M.52'), ('Şikayət', '30 gün ərzində verilir', 'İİ M.73')])],
       cap='📂 Apellyasiya Şurası\n\nİnzibati orqanlar arasında aidiyyət və ya səlahiyyətlə bağlı mübahisələri tabelik üzrə yuxarı orqan və ya Prezident yanında yaradılmış komissiya — Apellyasiya Şurası həll edir (İnzibati icraat haqqında Qanun, Maddə 4.3).\n\nBu qanundan daha 2 rəqəm:\n• İnzibati icraatın müddəti 30 gün, uzadılmaqla ən çoxu 90 gün (Maddə 52)\n• İnzibati şikayət akt qüvvəyə mindiyi gündən 30 gün ərzində verilir (Maddə 73)\n\n🔗 Link bioda',
       tags='#inzibatiicraat #apellyasiyaşurası ' + TAGS_BASE),
  # 25 Hakimləri kim təyin edir (MSK replaced: no law text in the base)
  dict(slides=[dict(kind='inst', kicker='Qurum', title='Hakimləri kim təyin edir?', sub='Ali məhkəmələrin hakimləri',
        facts=[('Konstitusiya Məhkəməsi', 'Prezidentin təqdimatı ilə Milli Məclis', 'Maddə 130.II'), ('Ali Məhkəmə', 'Prezidentin təqdimatı ilə Milli Məclis', 'Maddə 131.II'),
               ('Apellyasiya məhkəmələri', 'Prezidentin təqdimatı ilə Milli Məclis', 'Maddə 132.II'), ('Tələb', 'ali hüquq təhsili + 5 ildən artıq staj', 'Maddə 126.I')])],
       cap='👨‍⚖️ Hakimləri kim təyin edir?\n\nÜç məhkəmənin hakimlərini eyni qaydada — Prezidentin təqdimatı ilə Milli Məclis təyin edir:\n• Konstitusiya Məhkəməsi (Maddə 130.II)\n• Ali Məhkəmə (Maddə 131.II)\n• Apellyasiya məhkəmələri (Maddə 132.II)\n\nHakim ola bilmək üçün: seçkilərdə iştirak hüququ, ali hüquq təhsili və hüquqşünas ixtisası üzrə 5 ildən artıq iş stajı (Maddə 126.I).\n\n🔗 Link bioda',
       tags='#hakim #məhkəmə #konstitusiya ' + TAGS_BASE),
  # 26 Reytinq
  dict(slides=[dict(kind='feature', kicker='Reytinq', title='Öz yerini gör', sub='Həftəlik və aylıq lövhə: ümumi və öz kateqoriyan üzrə.',
        stats=[('Həftəlik', 'lövhə'), ('Aylıq', 'lövhə'), ('Kateqoriya', 'üzrə ayrıca sıralama'), ('Ədalətli', 'botvari cavablar sayılmır')])],
       cap='📈 QanunHub reytinqi\n\n• Həftəlik və aylıq lövhə\n• Ümumi və öz kateqoriyan üzrə sıralama\n• Botvari sürətli cavablar sayılmır, ona görə yarış ədalətlidir\n\nBu həftə neçənci yerdəsən? 👀\n\n🔗 Link bioda',
       tags='#reytinq #yarış ' + TAGS_BASE),
  # 27 Yanvarın yekunu
  dict(slides=[dict(kind='feature', kicker='Yanvarın yekunu', title='Bu ay nələri öyrəndik', sub='Qurumlar haqqında 6 əsas rəqəm.',
        stats=[('125', 'Milli Məclisin deputatları'), ('9', 'Konstitusiya Məhkəməsinin hakimləri'), ('7 il', 'Prezident və Ombudsmanın müddəti'), ('83 səs', 'Ombudsmanın seçilməsi')])],
       cap='📅 Yanvarın yekunu\n\nBu ay qurumlar haqqında danışdıq. Ən vacib rəqəmlər:\n\n• 125 — Milli Məclisin deputatları\n• 5 il — Milli Məclisin çağırışı\n• 9 — Konstitusiya Məhkəməsinin hakimləri\n• 7 il — Prezidentin səlahiyyət müddəti\n• 7 il — Ombudsmanın səlahiyyət müddəti\n• 83 səs — Ombudsmanın seçilməsi\n\nHamısını bilirdin? Şərhdə yaz: neçəsini 👇\nFevralda yeni mövzularla davam edirik.\n\n🔗 Link bioda',
       tags='#yekun ' + TAGS_BASE),
]

SPECIALS = {
  '2026-12-31 12:00': dict(slides=[dict(kind='special', kicker='31 Dekabr', title='Dünya Azərbaycanlılarının Həmrəyliyi Günü', sub='və Yeni iliniz mübarək!', note='Yeni ildə hədəflərinizə çatmağınızı arzulayırıq.')],
       cap='🇦🇿 31 Dekabr — Dünya Azərbaycanlılarının Həmrəyliyi Günü və Yeni il bayramınız mübarək!\n\nYeni ildə hər kəsə sağlamlıq, uğur və arzuladığı vəzifəyə çatmağı arzulayırıq. 2027-ci il imtahanda uğur ili olsun! 🎉\n\nQanunHub komandası',
       tags='#31dekabr #həmrəylikgünü #yeniil #qanunhub #azərbaycan'),
  '2027-01-20 12:00': dict(slides=[dict(kind='memorial', kicker='20 Yanvar', title='Ümumxalq Hüzn Günü', sub='Allah bütün şəhidlərimizə rəhmət eləsin.')],
       cap='20 Yanvar — Ümumxalq Hüzn Günü.\n\nAzərbaycanın azadlığı və müstəqilliyi uğrunda canını qurban vermiş şəhidlərimizin xatirəsini dərin hörmətlə anırıq.\n\nAllah bütün şəhidlərimizə rəhmət eləsin. 🥀',
       tags='#20yanvar #ümumxalqhüzngünü #şəhidlərimiz #azərbaycan'),
}

# ---------------------------------------------------------------- Column 2: carousels
def C(title, sub, ref, slides, cap, tags, kicker='Karusel'):
    return dict(cover=dict(kind='cover', kicker=kicker, title=title, sub=sub, ref=ref), slides=slides, cap=cap, tags=tags)

L = lambda title, items, ref=None: dict(kind='list', title=title, items=items, ref=ref)
B = lambda number, text, ref=None, title=None: dict(kind='big', number=number, text=text, ref=ref, title=title)

COL2 = [
  C('Konstitusiyanın quruluşu', '5 bölmə · 12 fəsil · 158 maddə', 'Azərbaycan Respublikasının Konstitusiyası', [
    B('5 · 12 · 158', 'Konstitusiya 5 bölmədən, 12 fəsildən və 158 maddədən ibarətdir.'),
    L('5 bölmə', [('I', 'Ümumi müddəalar'), ('II', 'Əsas hüquqlar, azadlıqlar və vəzifələr'), ('III', 'Dövlət hakimiyyəti'), ('IV', 'Yerli özünüidarəetmə'), ('V', 'Hüquq və qanun')]),
    L('Yadda saxla', [('Maddə 23', 'Dövlət rəmzləri'), ('Maddə 82–84', 'Milli Məclis: 125 deputat, 5 il'), ('Maddə 101', 'Prezident: 7 il'), ('Maddə 130', 'Konstitusiya Məhkəməsi: 9 hakim'), ('Maddə 148', 'Qanunvericilik sistemi')]),
  ], '📖 Konstitusiyanın quruluşu — 1 dəqiqəyə\n\n5 bölmə, 12 fəsil, 158 maddə.\n\nI. Ümumi müddəalar\nII. Əsas hüquqlar, azadlıqlar və vəzifələr\nIII. Dövlət hakimiyyəti\nIV. Yerli özünüidarəetmə\nV. Hüquq və qanun\n\nKarusel sürüşdür 👉 Yadda saxla 📌\n\n🔗 Link bioda', '#konstitusiya ' + TAGS_BASE),

  C('Dövlət orqanlarının kateqoriyaları', 'Hansı orqan hansı kateqoriyadadır?', 'Dövlət qulluğu haqqında Qanun, Maddə 8', [
    L('Ali kateqoriya', [('', 'Prezident Administrasiyası'), ('', 'Milli Məclis'), ('', 'Konstitusiya Məhkəməsi'), ('', 'Ali Məhkəmə')], 'Maddə 8.1.1'),
    L('1-ci kateqoriya', [('', 'Naxçıvan MR Ali Məclisi'), ('', 'Baş Prokurorluq'), ('', 'Hesablama Palatası'), ('', 'Məhkəmə-Hüquq Şurasının Aparatı'), ('', 'Ombudsman Aparatı')], 'Maddə 8.1.2'),
    L('2-ci kateqoriya', [('', 'Naxçıvan MR Ali Məhkəməsi'), ('', 'Hərbi Prokurorluq'), ('', 'Naxçıvan MR Prokurorluğu'), ('', 'Apellyasiya məhkəmələri')], 'Maddə 8.1.3'),
    L('3-cü kateqoriya', [('', 'Nazirliklər yanında dövlət agentlikləri və xidmətləri'), ('', 'Xarici ölkələrdə ticarət nümayəndəliklərinin aparatları'), ('', 'Ombudsmanın regional mərkəzləri')], 'Maddə 8.1.4'),
  ], '🏛 Dövlət orqanlarının kateqoriyaları\n\nİmtahanın ən çox çaşdıran mövzularından biri. Qısaca:\n\n🔹 Ali: Prezident Administrasiyası, Milli Məclis, Konstitusiya Məhkəməsi, Ali Məhkəmə\n🔹 1-ci: Naxçıvan MR Ali Məclisi, Baş Prokurorluq, Hesablama Palatası...\n🔹 2-ci: Apellyasiya məhkəmələri, Hərbi Prokurorluq...\n🔹 3-cü: Dövlət agentlikləri və xidmətləri...\n\n(Dövlət qulluğu haqqında Qanun, Maddə 8)\n\nSaxla 📌\n\n🔗 Link bioda', '#dövlətqulluğu #kateqoriya ' + TAGS_BASE),

  C('Dövlət qulluqçusunun məzuniyyəti', 'Əsas məzuniyyət + staja görə əlavə günlər', 'Dövlət qulluğu haqqında Qanun, Maddə 30', [
    B('30', 'təqvim günü — dövlət qulluqçusunun əsas məzuniyyəti.', 'Maddə 30.3'),
    L('Staja görə əlavə günlər', [('+2 gün', '5 ildən 10 ilədək staj'), ('+4 gün', '10 ildən 15 ilədək staj'), ('+6 gün', '15 ildən artıq staj')], 'Maddə 30.3'),
    L('İş vaxtı', [('40 saat', 'həftəlik iş vaxtı'), ('5 saat', 'ayda ödənişsiz əlavə iş, ən çoxu'), ('', 'Dövlət orqanının rəhbəri tapşırığı ilə')], 'Maddə 30.2'),
  ], '🌴 Dövlət qulluqçusunun məzuniyyəti\n\n• Əsas məzuniyyət: 30 təqvim günü\n• Staja görə əlavə:\n   5–10 il → +2 gün\n   10–15 il → +4 gün\n   15 ildən çox → +6 gün\n\n⏱ Həftəlik iş vaxtı 40 saat. Ayda ən çoxu 5 saat əlavə iş ödənişsiz ola bilər.\n\n(Dövlət qulluğu haqqında Qanun, Maddə 30)\n\n🔗 Link bioda', '#məzuniyyət #dövlətqulluğu ' + TAGS_BASE),

  C('Etik davranış qaydaları', 'Dövlət qulluqçusu üçün əsas tələblər', 'Dövlət qulluqçularının etik davranış qaydaları haqqında Qanun', [
    L('Əsas qaydalar', [('Maddə 8', 'Vətəndaşlara və həmkarlara hörmət'), ('Maddə 11', 'Qərəzsizlik və siyasi neytrallıq'), ('Maddə 13', 'Qanunsuz fayda təklifindən imtina'), ('Maddə 14', 'Hədiyyələrə dair məhdudiyyətlər')]),
    L('Qanunsuz əmr verilərsə', [('1', 'Rəhbərə yazılı əsaslandırma təqdim edir'), ('2', 'Əmrin yazılı təsdiqini tələb edir'), ('3', 'Yenə də qanuna zidd olduğuna inanırsa, icradan imtina edə bilər')], 'Maddə 10'),
    L('Fayda təklif edilərsə', [('1', 'Təklifdən imtina edir'), ('2', 'Rəhbərə məlumat verir'), ('3', 'Nemət dövlət orqanına akt üzrə təhvil verilir')], 'Maddə 13'),
  ], '🤝 Etik davranış qaydaları — əsas tələblər\n\n• Hörmət (Maddə 8)\n• Qərəzsizlik və siyasi neytrallıq (Maddə 11)\n• Qanunsuz faydadan imtina (Maddə 13)\n• Hədiyyə məhdudiyyətləri (Maddə 14)\n\nƏmr qanuna ziddirsə? Yazılı əsaslandırma → yazılı təsdiq tələbi → yenə ziddirsə, icradan imtina (Maddə 10).\n\nKaruseli sürüşdür 👉\n\n🔗 Link bioda', '#etikdavranış #dövlətqulluğu ' + TAGS_BASE),

  C('Korrupsiya hüquqpozmaları', 'Nə hüquqpozmadır, hansı məsuliyyət var?', 'Korrupsiyaya qarşı mübarizə haqqında Qanun', [
    L('Korrupsiya hüquqpozmaları', [('9.2.1', 'Vəzifəli şəxsin xidməti hərəkət müqabilində nemət, imtiyaz, güzəşt tələb etməsi, əldə etməsi, təklifi qəbul etməsi'), ('9.2.2', 'Vəzifəli şəxsə belə nemətlərin təklif olunması, vəd edilməsi və ya verilməsi'), ('9.2.4', 'Nemətləri pulsuz və ya bazar qiymətindən aşağı əldə etmək')], 'Maddə 9.2'),
    L('4 növ məsuliyyət', [('1', 'İntizam'), ('2', 'Mülki-hüquqi'), ('3', 'İnzibati'), ('4', 'Cinayət')], 'Maddə 10'),
    L('Korrupsiyaya şərait yaradan', [('9.3.1', 'Elmi, pedaqoji, yaradıcılıqdan başqa ödənişli fəaliyyət'), ('9.3.3', 'Sahibkarlıq fəaliyyəti ilə məşğul olmaq'), ('9.3.12', 'Şəxslərin hüquqlarının həyata keçirilməsində süni maneələr yaratmaq')], 'Maddə 9.3'),
  ], '🛑 Korrupsiya hüquqpozmaları\n\nXidməti hərəkət müqabilində nemət, imtiyaz və güzəştin tələb edilməsi, əldə edilməsi, təklif olunması, vəd edilməsi və verilməsi — korrupsiya hüquqpozmasıdır (Maddə 9.2).\nElmi, pedaqoji, yaradıcılıqdan başqa ödənişli fəaliyyət, sahibkarlıq, süni maneələr — korrupsiyaya şərait yaradan hüquqpozmalardır (Maddə 9.3).\n\nMəsuliyyət 4 növdür: intizam, mülki-hüquqi, inzibati, cinayət (Maddə 10).\n\n(Korrupsiyaya qarşı mübarizə haqqında Qanun)\n\n🔗 Link bioda', '#korrupsiya ' + TAGS_BASE),

  C('Vəzifəli şəxsin maliyyə məlumatları', 'Nəyi bəyan etməlidir?', 'Korrupsiyaya qarşı mübarizə haqqında Qanun, Maddə 5', [
    L('Bəyan edilir', [('1', 'Hər il gəlirləri: mənbəyi, növü, məbləği'), ('2', 'Vergitutma obyekti olan əmlak'), ('3', 'Kredit təşkilatlarındakı əmanətlər, qiymətli kağızlar'), ('4', 'Şirkətlərdə səhmdar və ya təsisçi kimi iştirak')], 'Maddə 5.1'),
    L('Borclar və öhdəliklər', [('5 500 ₼', 'dan yuxarı olan borc'), ('1 100 ₼', 'dan yuxarı maliyyə və əmlak xarakterli digər öhdəliklər')], 'Maddə 5.1'),
    B('Hər il', 'Gəlirlər haqqında məlumat illik təqdim edilir.', 'Maddə 5.1'),
  ], '💼 Vəzifəli şəxsin maliyyə məlumatları\n\nBəyan edilir:\n• İllik gəlirlər\n• Vergiyə cəlb edilən əmlak\n• Bank depozitləri, qiymətli kağızlar\n• Hüquqi şəxslərdəki paylar\n• 5 500 manatdan çox borclar\n• 1 100 manatdan çox digər öhdəliklər\n\nRəqəmləri qarışdırma: 5 500 və 1 100 📌\n\n(Korrupsiyaya qarşı mübarizə haqqında Qanun, Maddə 5)\n\n🔗 Link bioda', '#korrupsiya #bəyannamə ' + TAGS_BASE),

  C('Vətəndaş müraciətləri', 'Növləri və baxılma müddətləri', 'Vətəndaşların müraciətləri haqqında Qanun', [
    L('Müraciətin növləri', [('1', 'Təklif'), ('2', 'Ərizə'), ('3', 'Şikayət'), ('Forma', 'şifahi, yazılı və elektron')], 'Maddə 3'),
    L('Baxılma müddətləri', [('15 iş günü', 'əsas müddət'), ('30 iş günü', 'əlavə öyrənmə tələb olunarsa'), ('+30', 'müddət ən çoxu bu qədər uzadıla bilər'), ('24 saat', 'məlumat əhəmiyyətini itirə bilərsə — dərhal, ən geci')], 'Maddə 10'),
    B('15', 'iş günü — hərbi qulluqçuların və ailə üzvlərinin müraciətlərinə ən geci baxılma müddəti.', 'Maddə 10'),
  ], '✉️ Vətəndaş müraciətləri\n\nNövləri: təklif, ərizə, şikayət — şifahi, yazılı və ya elektron (Maddə 3).\n\nBaxılma müddəti (Maddə 10):\n• 15 iş günü — əsas müddət\n• 30 iş günü — əlavə öyrənmə lazım olarsa\n• Ən çoxu 30 iş günü uzadıla bilər\n• Məlumat əhəmiyyətini itirə bilərsə — dərhal, ən geci 24 saat\n\n(Vətəndaşların müraciətləri haqqında Qanun)\n\n🔗 Link bioda', '#müraciət ' + TAGS_BASE),

  C('İnformasiya sorğusu', 'Neçə günə cavab verilməlidir?', 'İnformasiya əldə etmək haqqında Qanun', [
    B('7', 'iş günü — informasiya sorğusunun icra müddəti.', 'Maddə 24.1'),
    L('Təcili hallar', [('24 saat', 'təcili cavab tələb olunan informasiya'), ('48 saat', 'insanın həyatı və azadlığı üçün təhlükə olduqda')], 'Maddə 24'),
    L('Natamam sorğu və uzadılma', [('5 iş günü', 'natamamlıq barədə bildiriş'), ('+7 iş günü', 'müddət uzadıla bilər'), ('5 iş günü', 'ərzində sorğuçuya uzadılma barədə məlumat verilir')], 'Maddə 25'),
  ], 'ℹ️ İnformasiya sorğusu\n\n• Əsas müddət: 7 iş günü (Maddə 24.1)\n• Təcili: 24 saat\n• Həyat və azadlıq üçün təhlükə: 48 saat\n• Natamam sorğu barədə bildiriş: 5 iş günü\n• Uzadılma: +7 iş günü, sorğuçuya 5 iş günü ərzində bildirilir (Maddə 25)\n\n(İnformasiya əldə etmək haqqında Qanun)\n\n🔗 Link bioda', '#informasiya ' + TAGS_BASE),

  C('Dövlət sirri', 'Məxfilik dərəcələri', 'Dövlət sirri haqqında Qanun', [
    L('3 məxfilik dərəcəsi', [('1', '«Xüsusi əhəmiyyətli»'), ('2', '«Tam məxfi»'), ('3', '«Məxfi»')], 'Maddə 8.2'),
    B('3', 'dərəcə — ən yüksəkdən aşağıya: «xüsusi əhəmiyyətli», «tam məxfi», «məxfi».', 'Maddə 8.2'),
    L('Tələ', [('❌', '«Çox məxfi» qrifi yoxdur'), ('❌', '«Gizli» qrifi yoxdur'), ('✅', 'Yalnız qanunda sadalanan 3 dərəcə')]),
  ], '🔒 Dövlət sirri — məxfilik dərəcələri\n\nQanunda 3 dərəcə var (Maddə 8.2):\n1️⃣ «Xüsusi əhəmiyyətli»\n2️⃣ «Tam məxfi»\n3️⃣ «Məxfi»\n\nTələ variantlar: «çox məxfi», «gizli» — qanunda belə dərəcə yoxdur ❌\n\n(Dövlət sirri haqqında Qanun)\n\n🔗 Link bioda', '#dövlətsirri ' + TAGS_BASE),

  C('Normativ hüquqi aktların iyerarxiyası', 'Konstitusiyadan aşağıya doğru', 'Konstitusiya, Maddə 148', [
    L('Qanunvericilik sistemi', [('1', 'Konstitusiya'), ('2', 'Referendumla qəbul edilmiş aktlar'), ('3', 'Qanunlar'), ('4', 'Fərmanlar')], 'Maddə 148.I'),
    L('Davamı', [('5', 'Nazirlər Kabinetinin qərarları'), ('6', 'Mərkəzi icra hakimiyyəti orqanlarının normativ aktları'), ('+', 'Yerli icra hakimiyyəti orqanları normativ xarakterli aktlar qəbul edə bilər')], 'Maddə 148'),
    B('Beynəlxalq müqavilələr', 'Azərbaycanın tərəfdar çıxdığı beynəlxalq müqavilələr qanunvericilik sisteminin ayrılmaz tərkib hissəsidir.', 'Maddə 148.II'),
  ], '📚 NHA iyerarxiyası (Konstitusiya, Maddə 148)\n\n1. Konstitusiya\n2. Referendumla qəbul edilmiş aktlar\n3. Qanunlar\n4. Fərmanlar\n5. Nazirlər Kabinetinin qərarları\n6. Mərkəzi icra hakimiyyəti orqanlarının normativ aktları\n\nAzərbaycanın tərəfdar çıxdığı beynəlxalq müqavilələr qanunvericilik sisteminin ayrılmaz tərkib hissəsidir (Maddə 148.II).\n\nSıranı əzbərlə, imtahanda mütləq düşür 📌\n\n🔗 Link bioda', '#normativhüquqiakt #konstitusiya ' + TAGS_BASE),

  C('Dövlət dili', 'Harada mütləq Azərbaycan dili işlənir?', 'Dövlət dili haqqında Qanun', [
    L('Təhsil', [('', 'Təhsil dövlət dilində həyata keçirilir'), ('', 'Təhsil müəssisəsinə qəbulda Azərbaycan dili imtahanı')], 'Maddə 5'),
    L('Media', [('', 'Dövlət dilində yayımlanan kanalların aparıcıları dövlət dilini mükəmməl bilməlidir'), ('', 'Dublyaj olunan filmlər dövlətin dil normalarına uyğun olmalıdır')], 'Maddə 6'),
    L('Xidmət və reklam', [('', 'Bütün xidmət sahələrində, reklam və elanlarda dövlət dili'), ('', 'Başqa dildə mətn dövlət dilindəki mətndən sonra gəlir və ondan böyük olmamalıdır')], 'Maddə 7'),
  ], '🇦🇿 Dövlət dili — harada mütləqdir?\n\n🎓 Təhsil: dövlət dilində; qəbulda Azərbaycan dili imtahanı (Maddə 5)\n📺 Media: aparıcılar dövlət dilini mükəmməl bilməlidir (Maddə 6)\n🛍 Xidmət, reklam və elanlar: dövlət dilində; başqa dildə mətn ondan sonra gəlir və ondan böyük ola bilməz (Maddə 7)\n\n(Dövlət dili haqqında Qanun)\n\n🔗 Link bioda', '#dövlətdili #azərbaycandili ' + TAGS_BASE),

  C('İnzibati icraatın müddətləri', '30 gün, uzadılma, ən çoxu 90 gün', 'İnzibati icraat haqqında Qanun', [
    B('30', 'gün — inzibati icraatın əsas müddəti.', 'Maddə 52'),
    L('Uzadılma', [('2 dəfə', 'hər dəfə 30 günədək uzadıla bilər'), ('90 gün', 'ümumi müddət ən çoxu')], 'Maddə 52'),
    L('Şikayət müddətləri', [('30 gün', 'inzibati şikayət vermə müddəti'), ('6 ay', 'şikayət yolları göstərilməyibsə'), ('1 ay', 'şikayətə baxılma müddəti')], 'Maddə 73, 78'),
  ], '⏳ İnzibati icraatın müddətləri\n\n• Əsas müddət: 30 gün\n• 2 dəfə, hər dəfə 30 günədək uzadıla bilər\n• Ən çoxu: 90 gün (Maddə 52)\n\nŞikayət:\n• 30 gün ərzində verilir\n• Şikayət qaydası göstərilməyibsə — 6 ay (Maddə 73)\n• 1 ay ərzində baxılır (Maddə 78)\n\n🔗 Link bioda', '#inzibatiicraat ' + TAGS_BASE),

  C('İnzibati şikayət', 'Nə vaxt, necə, nə qədər müddətə?', 'İnzibati icraat haqqında Qanun', [
    L('Şikayət vermə', [('30 gün', 'inzibati aktın qüvvəyə mindiyi gündən'), ('6 ay', 'aktda şikayət qaydası və müddəti göstərilməyibsə')], 'Maddə 73'),
    B('1 ay', 'İnzibati şikayətə baxılma müddəti.', 'Maddə 78'),
    L('Yadda saxla', [('Maddə 74', 'İnzibati şikayət yazılı formada tərtib edilir'), ('Maddə 78.2', '1 ayda qərar qəbul edilməsə və ya qərarla razı olmasan — məhkəməyə şikayət')]),
  ], '📝 İnzibati şikayət\n\n• Akt qüvvəyə mindiyi gündən 30 gün ərzində verilir\n• Yazılı formada tərtib edilir (Maddə 74)\n• Aktda şikayət qaydası göstərilməyibsə — 6 ay (Maddə 73)\n• Şikayətə 1 ay ərzində baxılır (Maddə 78)\n\n1 ayda qərar verilməsə və ya qərarla razı deyilsənsə — məhkəməyə şikayət vermək olar (Maddə 78.2).\n\n(İnzibati icraat haqqında Qanun)\n\n🔗 Link bioda', '#inzibatişikayət #inzibatiicraat ' + TAGS_BASE),

  C('Ombudsmana müraciət', 'Kim, hansı müddətdə, necə?', 'İnsan hüquqları üzrə müvəkkil (ombudsman) haqqında Konstitusiya Qanunu', [
    L('Kim müraciət edə bilər?', [('', 'Azərbaycan vətəndaşları'), ('', 'Əcnəbilər'), ('', 'Vətəndaşlığı olmayan şəxslər'), ('', 'Hüquqi şəxslər')], 'Maddə 8.1'),
    B('1 il', 'Şikayət hüquq pozuntusundan sonra 1 il ərzində verilir.', 'Maddə 8.4'),
    L('Ombudsman haqqında', [('7 il', 'səlahiyyət müddəti'), ('2 dəfə', 'eyni şəxs ən çoxu'), ('83 səs', 'Milli Məclisdə seçilmə')], 'Maddə 2, 4'),
  ], '🛡 Ombudsmana müraciət\n\nKim? Vətəndaşlar, əcnəbilər, vətəndaşlığı olmayan şəxslər və hüquqi şəxslər (Maddə 8.1).\nNə vaxt? Pozuntudan sonra 1 il ərzində (Maddə 8.4).\n\nOmbudsman: 7 il müddətinə, 83 səslə seçilir, ən çoxu 2 dəfə.\n\n🔗 Link bioda', '#ombudsman ' + TAGS_BASE),

  C('Məhkəmə sistemi', '3 instansiya', 'Məhkəmələr və hakimlər haqqında Qanun', [
    L('İşlərə baxılır', [('1', 'Birinci instansiya'), ('2', 'Apellyasiya instansiyası'), ('3', 'Kassasiya instansiyası')], 'Maddə 4'),
    L('Tərkib', [('1 və ya 3', 'hakim — birinci instansiyada'), ('3 və daha çox', 'hakim — apellyasiya və kassasiya instansiyasında')], 'Maddə 4'),
    L('Prinsiplər', [('Maddə 7', 'Qanun və məhkəmə qarşısında bərabərlik'), ('Maddə 8', 'Hakimlərin müstəqilliyi'), ('Maddə 11', 'Təqsirsizlik prezumpsiyası')]),
  ], '⚖️ Məhkəmə sistemi\n\nİşlərə 3 instansiyada baxılır (Maddə 4):\n1️⃣ Birinci instansiya\n2️⃣ Apellyasiya\n3️⃣ Kassasiya — Ali Məhkəmə\n\nPrinsiplər: bərabərlik (M.7), hakimlərin müstəqilliyi (M.8), təqsirsizlik prezumpsiyası (M.11).\n\n(Məhkəmələr və hakimlər haqqında Qanun)\n\n🔗 Link bioda', '#məhkəmə ' + TAGS_BASE),

  C('Hakim kim ola bilər?', 'Tələblər və məhdudiyyətlər', 'Konstitusiya, Maddə 126', [
    L('Tələblər', [('1', 'Azərbaycan vətəndaşı'), ('2', 'Seçkilərdə iştirak hüququ'), ('3', 'Ali hüquq təhsili'), ('4', 'Hüquqşünas ixtisası üzrə 5 ildən artıq iş stajı')], 'Maddə 126.I'),
    L('Hakim edə bilməz', [('❌', 'Başqa seçkili və təyinatlı vəzifə tutmaq'), ('❌', 'Sahibkarlıq, kommersiya fəaliyyəti'), ('❌', 'Siyasi fəaliyyət, partiya üzvlüyü')], 'Maddə 126.II'),
    B('İstisna', 'Elmi, pedaqoji və yaradıcılıq fəaliyyəti hakimə qadağan deyil.', 'Maddə 126.II'),
  ], '👨‍⚖️ Hakim kim ola bilər? (Konstitusiya, Maddə 126)\n\n✅ Seçkilərdə iştirak hüququ olan Azərbaycan vətəndaşı\n✅ Ali hüquq təhsili\n✅ Hüquqşünas ixtisası üzrə 5 ildən artıq staj\n\n❌ Başqa vəzifə, sahibkarlıq, siyasi fəaliyyət, partiya üzvlüyü\n✅ İstisna: elmi, pedaqoji, yaradıcılıq fəaliyyəti\n\n🔗 Link bioda', '#hakim #konstitusiya ' + TAGS_BASE),

  C('Elektron imza və elektron sənəd', 'Hüquqi qüvvəsi', 'Elektron imza və elektron sənəd haqqında Qanun', [
    B('= əl imzası', 'Gücləndirilmiş elektron imza (kvalifikasiyalı sertifikatla) əl imzası ilə eyni hüquqi qüvvəyə malikdir.', 'Maddə 3'),
    B('= kağız sənəd', 'Elektron sənəd kağız sənədlə bərabər tutulur.', 'Maddə 3'),
    L('İstisna', [('', 'Notariat qaydasında təsdiq tələb olunan sənədlər'), ('', 'Dövlət qeydiyyatı tələb olunan sənədlər')], 'Maddə 3'),
  ], '✍️ Elektron imza və elektron sənəd\n\n• Kvalifikasiyalı sertifikatlı gücləndirilmiş elektron imza = əl imzası\n• Elektron sənəd = kağız sənəd\n• İstisna: notariat təsdiqi və ya dövlət qeydiyyatı tələb olunan sənədlər\n\n(Elektron imza və elektron sənəd haqqında Qanun, Maddə 3)\n\n🔗 Link bioda', '#elektronimza ' + TAGS_BASE),

  # replaces «Dövlət satınalmaları» (no law text in the base)
  C('Məlumat azadlığı', 'Hər kəsin hüququ', 'Məlumat azadlığı haqqında Qanun', [
    L('Hər kəs məlumatı qanuni yolla', [('1', 'axtara'), ('2', 'əldə edə'), ('3', 'ötürə'), ('4', 'hazırlaya və yaya bilər')], 'Maddə 1'),
    L('Əsas prinsiplər', [('', 'Məlumatın açıqlığı və mübadiləsinin azadlığı'), ('', 'Obyektivlik, tamlıq və həqiqilik'), ('', 'Şəxsi və ailə həyatının sirrinin saxlanması'), ('', 'Şəxsiyyətin, cəmiyyətin və dövlətin təhlükəsizliyi')], 'Maddə 5'),
    B('Yalnız Konstitusiya', 'Məlumat azadlığı yalnız Konstitusiyada nəzərdə tutulmuş hallarda məhdudlaşdırıla bilər.', 'Maddə 2'),
  ], '📰 Məlumat azadlığı\n\nHər kəs məlumatı qanuni yolla axtara, əldə edə, ötürə, hazırlaya və yaya bilər (Maddə 1).\n\nBu azadlıq yalnız Konstitusiyada nəzərdə tutulmuş hallarda məhdudlaşdırıla bilər (Maddə 2).\n\nSubyektlər: fiziki və hüquqi şəxslər (Maddə 4).\n\n(Məlumat azadlığı haqqında Qanun)\n\n🔗 Link bioda', '#məlumatazadlığı ' + TAGS_BASE),

  # replaces «Büdcə sistemi» (no law text in the base)
  C('Dövlət qulluğu kimlərə şamil olunmur?', 'Qanunun tətbiq dairəsi', 'Dövlət qulluğu haqqında Qanun, Maddə 2.2', [
    L('Qanun şamil olunmur', [('', 'Prezident, Birinci vitse-prezident və vitse-prezidentlər'), ('', 'Baş nazir və onun müavinləri'), ('', 'Milli Məclisin deputatları'), ('', 'Məhkəmələrin hakimləri')], 'Maddə 2.2'),
    L('Həmçinin', [('', 'İnsan hüquqları üzrə müvəkkil (ombudsman)'), ('', 'Mərkəzi icra hakimiyyəti orqanlarının rəhbərləri və müavinləri')], 'Maddə 2.2'),
    B('Tələ', '«Hakim dövlət qulluqçusudur» — bu qanunun mənasında YANLIŞDIR.', 'Maddə 2.2'),
  ], '❓ Dövlət qulluğu haqqında Qanun kimlərə şamil olunmur?\n\nBaşqa hal nəzərdə tutulmayıbsa (Maddə 2.2):\n• Prezident, vitse-prezidentlər\n• Baş nazir və müavinləri\n• Milli Məclisin deputatları\n• Hakimlər\n• Ombudsman\n• Mərkəzi icra hakimiyyəti orqanlarının rəhbərləri və müavinləri\n\n🔗 Link bioda', '#dövlətqulluğu ' + TAGS_BASE),

  C('Hüquq və fəaliyyət qabiliyyəti', 'Neçə yaşdan nə hüququn var?', 'Mülki Məcəllə, Maddə 28', [
    L('Fəaliyyət qabiliyyəti', [('7 yaşadək', 'fəaliyyət qabiliyyəti yoxdur'), ('7–18', 'məhdud fəaliyyət qabiliyyəti'), ('18 yaş', 'tam fəaliyyət qabiliyyəti')], 'Maddə 28'),
    B('16', 'yaşdan: əmək müqaviləsi ilə işləyən və ya razılıqla sahibkarlıqla məşğul olan şəxs tam fəaliyyət qabiliyyətli sayıla bilər (emansipasiya).', 'Maddə 28'),
    L('Emansipasiyadan sonra', [('Qərar', 'qəyyumluq orqanı (razılıqla) və ya məhkəmə'), ('Məsuliyyət', 'valideynlər onun öhdəlikləri üçün məsuliyyət daşımır')], 'Maddə 28.4–28.5'),
  ], '👶➡️🧑 Fəaliyyət qabiliyyəti (Mülki Məcəllə, Maddə 28)\n\n• 7 yaşadək — fəaliyyət qabiliyyəti yoxdur\n• 7–18 yaş — məhdud\n• 18 yaş — tam\n• 16 yaşdan emansipasiya mümkündür; bundan sonra valideynlər onun öhdəliklərinə cavabdeh deyil\n\n🔗 Link bioda', '#mülkiməcəllə ' + TAGS_BASE),

  C('Əmək müqaviləsinə xitam', 'Hansı əsaslarla?', 'Əmək Məcəlləsi, Maddə 68', [
    L('Xitam əsasları', [('a', 'Tərəflərdən birinin təşəbbüsü'), ('b', 'Müqavilə müddətinin qurtarması'), ('c', 'Əmək şəraitinin şərtlərinin dəyişdirilməsi'), ('ç', 'Müəssisənin mülkiyyətçisinin dəyişməsi')], 'Maddə 68.2'),
    L('Davamı', [('d', 'Tərəflərin iradəsindən asılı olmayan hallar'), ('e', 'Tərəflərin əmək müqaviləsində müəyyən etdiyi hallar')], 'Maddə 68.2'),
    B('Əmr', 'Xitam işəgötürənin əmri ilə rəsmiləşdirilir. Əmrin surəti son iş günü işçiyə verilir.'),
  ], '📄 Əmək müqaviləsinə xitam (Əmək Məcəlləsi, Maddə 68)\n\nYalnız Məcəllədəki əsaslarla:\na) tərəflərdən birinin təşəbbüsü\nb) müddətin qurtarması\nc) əmək şəraitinin dəyişdirilməsi\nç) mülkiyyətçinin dəyişməsi\nd) tərəflərin iradəsindən asılı olmayan hallar\ne) müqavilədə müəyyən edilmiş hallar\n\n🔗 Link bioda', '#əməkməcəlləsi ' + TAGS_BASE),

  C('İntizam tənbehləri', 'Növləri və 6 aylıq müddət', 'Əmək Məcəlləsi', [
    L('İntizam tənbehləri', [('a', 'Töhmət'), ('b', 'Sonuncu xəbərdarlıqla şiddətli töhmət'), ('c', 'Aylıq əmək haqqının 1/4-dən çox olmayan cərimə (kollektiv müqavilədə varsa)'), ('ç', 'Əmək müqaviləsinin ləğvi (M.70 «ç»)')], 'Maddə 186.2'),
    B('6 ay', 'İntizam tənbehi verildiyi gündən 6 ay müddətində qüvvədə olur.', 'Maddə 190.1'),
    L('Tələ', [('❌', 'Xəbərdarlıq intizam tənbehi sayılmır (M.186.3)'), ('✅', 'İşəgötürən tənbehi vaxtından əvvəl ləğv edə bilər (M.190.2)')]),
  ], '⚠️ İntizam tənbehləri (Əmək Məcəlləsi)\n\n• Töhmət\n• Sonuncu xəbərdarlıqla şiddətli töhmət\n• Kollektiv müqavilədə nəzərdə tutulubsa, aylıq əmək haqqının 1/4-dən çox olmayan cərimə\n• Əmək müqaviləsinin ləğvi (Maddə 186.2)\n\nXəbərdarlıq tənbeh sayılmır. Tənbeh 6 ay qüvvədə olur və vaxtından əvvəl ləğv edilə bilər (Maddə 190).\n\n🔗 Link bioda', '#əməkməcəlləsi #intizam ' + TAGS_BASE),

  C('Sənəd blankının rekvizitləri', 'Kargüzarlıq qaydaları', 'Kargüzarlığa dair Təlimat', [
    L('Blankda çap edilir', [('1', 'Dövlət Gerbi'), ('2', 'Azərbaycan Respublikasının (Naxçıvan MR-in) adı'), ('3', 'Təşkilatın tam adı'), ('4', 'Poçt indeksi, ünvan, telefon, faks, e-poçt')], 'bənd 11'),
    L('Ünvan sahibi', [('Təşkilata', 'adı yönlük halda: «... Nazirliyinə»'), ('Vəzifəli şəxsə', 'təşkilat yiyəlik, şəxs yönlük halda')], 'bənd 17'),
    B('Blanksız', 'İki və ya daha çox təşkilat adından sənəd blanksız tərtib edilir, rəhbərlərin imzası və gerbli möhürlə təsdiqlənir.', 'bənd 9'),
  ], '🗂 Sənəd blankının rekvizitləri (Kargüzarlıq)\n\n• Dövlət Gerbi\n• Azərbaycan Respublikasının adı\n• Təşkilatın tam adı\n• Poçt indeksi, ünvan, telefon, faks, e-poçt (bənd 11)\n\nİki və ya daha çox təşkilat adından sənəd blanksız tərtib edilir (bənd 9).\n\n🔗 Link bioda', '#kargüzarlıq ' + TAGS_BASE),

  C('Dövlət rəmzləri', 'Bayraq, gerb, himn', 'Konstitusiya, Maddə 23 və dövlət rəmzləri haqqında qanunlar', [
    L('Dövlət rəmzləri', [('1', 'Dövlət bayrağı'), ('2', 'Dövlət gerbi'), ('3', 'Dövlət himni')], 'Maddə 23.I'),
    dict(kind='flag', title='Dövlət bayrağı', text='Bərabər enli 3 üfüqi zolaq: mavi, qırmızı, yaşıl. Qırmızı zolağın ortasında ağ aypara və səkkizguşəli ulduz. En : uzunluq = 1 : 2.', ref='Maddə 23.II'),
    L('Bayraq qaydaları', [('3 m', 'parçanın aşağı tərəfi yerdən azı'), ('Böyük olmaz', 'birgə qaldırılan digər bayraqlar dövlət bayrağından'), ('Bütöv', 'və solğun görünməməlidir')], 'Bayraq qanunu, M.8, 9'),
  ], '🇦🇿 Dövlət rəmzləri\n\nBayraq, gerb, himn (Konstitusiya, Maddə 23).\n\nBayraq: bərabər enli 3 üfüqi zolaq — mavi, qırmızı, yaşıl; qırmızının ortasında ağ aypara və səkkizguşəli ulduz; nisbət 1:2.\n\n• Bayraq parçasının aşağı tərəfi yerdən azı 3 metr hündürlükdə olmalıdır\n• Birgə qaldırılan bayraqlar dövlət bayrağından böyük ola bilməz\n\n🔗 Link bioda', '#dövlətrəmzləri #bayraq ' + TAGS_BASE),

  C('Ən çox səhv salınan 10 rəqəm', 'İmtahandan əvvəl bir də bax', 'QanunHub rəqəm məşqi', [
    L('1–5', [('125', 'Milli Məclisin deputatları (M.82)'), ('5 il', 'Milli Məclisin çağırışı (M.84)'), ('7 il', 'Prezidentin müddəti (M.101)'), ('9', 'Konstitusiya Məhkəməsinin hakimləri (M.130)'), ('3 gün', 'Prezidentin andiçmə müddəti (M.103)')]),
    L('6–10', [('15 iş günü', 'müraciətə baxılma'), ('7 iş günü', 'informasiya sorğusu'), ('30 gün', 'inzibati icraat'), ('1 il', 'ombudsmana şikayət'), ('6 ay', 'intizam tənbehinin müddəti')]),
    B('?', 'Hansında səhv edirsən? Rəqəm məşqi məhz bunun üçündür.'),
  ], '🔢 Ən çox səhv salınan 10 rəqəm\n\n1. 125 — deputatlar\n2. 5 il — Milli Məclisin çağırışı\n3. 7 il — Prezident\n4. 9 — Konstitusiya Məhkəməsi hakimləri\n5. 3 gün — andiçmə\n6. 15 iş günü — müraciət\n7. 7 iş günü — informasiya sorğusu\n8. 30 gün — inzibati icraat\n9. 1 il — ombudsmana şikayət\n10. 6 ay — intizam tənbehi\n\nNeçəsini bilirdin? 👇\n\n🔗 Link bioda', '#rəqəmlər ' + TAGS_BASE),

  C('Ən çox sual olan mövzular', 'QanunHub sual bazasına görə', 'QanunHub sual bazası', [
    L('Top 5 mövzu', [('1 365', 'Konstitusiya'), ('380', 'Dövlət qulluğu'), ('360', 'Kargüzarlıq'), ('194', 'İnzibati icraat'), ('172', 'Dövlət dili')]),
    L('Daha sonra', [('163', 'Müraciətlər'), ('155', 'Elektron imza'), ('150', 'Əmək Məcəlləsi'), ('137', 'Korrupsiya'), ('120', 'Məlumat azadlığı')]),
    B('1/3', 'Bazadakı sualların təxminən üçdə biri Konstitusiyadandır. Hazırlığa ondan başla.'),
  ], '📊 Ən çox sual olan mövzular (QanunHub sual bazası)\n\n1. Konstitusiya — 1 365\n2. Dövlət qulluğu — 380\n3. Kargüzarlıq — 360\n4. İnzibati icraat — 194\n5. Dövlət dili — 172\n\nSualların təxminən üçdə biri Konstitusiyadandır. Hazırlığa ondan başla 📌\n\n🔗 Link bioda', '#konstitusiya ' + TAGS_BASE),

  C('Konstitusiya: əsas hüquqlar', 'II bölmədən seçmələr', 'Konstitusiya, Maddə 24–32', [
    L('Əsas prinsip', [('Maddə 24', 'İnsan ləyaqəti qorunur; hüquqlar doğulduğu andan toxunulmaz, pozulmaz və ayrılmazdır'), ('Maddə 25', 'Hamı qanun və məhkəmə qarşısında bərabərdir'), ('Maddə 26', 'Hər kəs hüququnu qanunla qadağan olunmayan üsullarla müdafiə edə bilər')]),
    L('Hüquqlar', [('Maddə 27', 'Yaşamaq hüququ'), ('Maddə 28', 'Azadlıq hüququ'), ('Maddə 29', 'Mülkiyyət hüququ'), ('Maddə 31', 'Təhlükəsiz yaşamaq hüququ'), ('Maddə 32', 'Şəxsi toxunulmazlıq hüququ')]),
    B('Maddə 29', 'Mülkiyyətin heç bir növünə üstünlük verilmir. Dövlət vərəsəlik hüququna təminat verir.'),
  ], '📜 Konstitusiya: əsas hüquqlar\n\n• M.24 — İnsan ləyaqəti qorunur\n• M.25 — Bərabərlik hüququ\n• M.26 — Hüquqların müdafiəsi\n• M.27 — Yaşamaq hüququ\n• M.28 — Azadlıq hüququ\n• M.29 — Mülkiyyət hüququ\n• M.31 — Təhlükəsiz yaşamaq hüququ\n• M.32 — Şəxsi toxunulmazlıq hüququ\n\nMaddə nömrəsi ilə hüququ birlikdə yadda saxla 📌\n\n🔗 Link bioda', '#konstitusiya #insanhüquqları ' + TAGS_BASE),

  C('30 günlük hazırlıq planı', 'Qanunvericilik hissəsi üçün', 'QanunHub', [
    L('1–10-cu günlər', [('', 'Konstitusiya: hər gün 2–3 dərs'), ('', 'Hər dərsdən sonra rəqəm məşqi'), ('', 'Səhvləri təkrar siyahısına burax')]),
    L('11–20-ci günlər', [('', 'Dövlət qulluğu, Etik davranış, Korrupsiya'), ('', 'Müraciətlər, İnformasiya, İnzibati icraat'), ('', 'Hər gün aralıqlı təkrar')]),
    L('21–30-cu günlər', [('', 'Qalan mövzular: Kargüzarlıq, Dövlət dili, rəmzlər...'), ('', 'Həftədə 2 sınaq imtahanı (40 sual, 50 dəqiqə)'), ('', 'Zəif mövzulara qayıt')]),
  ], '🗓 30 günlük hazırlıq planı\n\n1–10: Konstitusiya + rəqəm məşqi\n11–20: Dövlət qulluğu, Etik davranış, Korrupsiya, Müraciətlər, İnformasiya, İnzibati icraat\n21–30: qalan mövzular + həftədə 2 sınaq imtahanı + zəif mövzular\n\nHər gün 20 dəqiqə. Fevralda başlamağa hazırsan? 💪\n\nSaxla 📌\n\n🔗 Link bioda', '#hazırlıqplanı ' + TAGS_BASE),
]
