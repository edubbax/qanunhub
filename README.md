# QanunHub

Dövlət qulluğu test imtahanının **«Qanunvericilik»** fənninə (AC, BA, BB kateqoriyaları; **AB tezliklə**) Duolingo modelində hazırlıq: alt mövzulara (bölmələrə) bölünmüş qısa dərslər, aralıqlı təkrar (SRS), can yerinə paqonda 3 ulduz, XP, ardıcıl günlər, Gizirdən Ordu generalına qədər hərbi rütbələr, təltiflər, həftəlik/aylıq reytinq, PDF sertifikatlı yarışlar, bölmə testləri, mövzu final testləri və real formatda sınaq imtahanı. Abunə modeli: pulsuz plan (Konstitusiya mövzusu) + Premium. **Premium hazırda bağlıdır** (`premiumSettings.available = false`, `packages/core/src/gamification.ts`): hamı Gizir rütbəsində Konstitusiya mövzusunu tam keçə bilir, Premium imkanlarına (digər mövzular, sınaq imtahanı, zəif mövzular, tükənməyən ulduzlar, zabit rütbələri) basanda «Tezliklə» pəncərəsi açılır.

Bu repozitoriya istifadəçi tətbiqi, redaktor/admin paneli, server API, Postgres sxemi və PDF materiallardan məzmun yaradan pipeline-dan ibarətdir. Hesablar və verilənlər bazası **Supabase** üzərindədir (Auth + Postgres). **Onlayn ödəniş hələ qoşulmayıb** (növbəti mərhələ, aşağıya bax).

## Tərkib

```
packages/core      Domen mühərriki (TypeScript): SRS, ulduzlar, XP, ardıcıllıq, hərbi rütbələr və təltiflər, reytinq,
                   yarışlar, imtahan formatı, dərs/təkrar/bölmə/final/sınaq sessiyaları. Server və brauzer demosu eyni kodu işlədir.
apps/server        Hono + Postgres API: Supabase access token-lərinin yoxlanması, öyrənmə API-si, admin API-si,
                   məzmun idxalı, miqrasiyalar. İstehsalda veb tətbiqi də bu server verir.
apps/web           React PWA (mobil-birinci). Supabase Auth (@supabase/supabase-js) + server API; demo rejimində hər şey brauzerdə.
supabase/          profiles.sql: profiles cədvəli, qeydiyyat triggeri, RLS; api-role.sql: serverin verilənlər bazası rolu.
tools/content      Python pipeline: PDF → qanun maddələri, testlər, sual-cavab → mövzu/dərs/kart/sual; mətn təmizləmə və yoxlama alətləri.
tools/insignia     Paqon, təltif və işarələrin 3D şəkilləri: `node tools/insignia/render.mjs` apps/web/src/three modellərindən WebP yaradır.
content/fixes      Hüquqi yoxlamadan keçmiş düzəlişlər: cavab açarları, sual mətnləri, kartlar, yazı səhvləri.
content/build      Hazır məzmun paketi (content.json) və keyfiyyət hesabatı (report.md).
scripts/           dev-db.sh: Docker-siz lokal Postgres 16; supabase-stub.sql: lokal testlər üçün auth sxeminin minimal əvəzi;
                   vercel-output.mjs: Vercel üçün hazır yayım qovluğu (.vercel/output).
```

## Supabase qurulumu

1. **Layihə**: supabase.com-da yeni layihə yaradın.
2. **SQL**: Dashboard → SQL Editor → `supabase/profiles.sql` faylının məzmununu yapışdırıb işə salın. Skript təkrar işə salına bilər. Nə qurur:
   - `public.profiles` (`id` → `auth.users.id`, `first_name`, `last_name`, `username` — unikal, kiçik hərflərlə, `updated_at`);
   - `on_auth_user_created` triggeri: qeydiyyatdan keçən kimi boş profil sətri yaranır;
   - RLS: hər kəs yalnız öz sətrini oxuyur və dəyişir, `anon` girişi yoxdur;
   - `username_available(text)`: «Profilini tamamla» ekranında istifadəçi adını yoxlamaq üçün (yalnız daxil olmuş istifadəçilərə);
   - `account_email_confirmed(uuid)`: server üçün e-poçtun təsdiqləndiyini bildirir (`auth` sxemi başqa rollara bağlıdır).
   Sonra `supabase/api-role.sql` (parolu dəyişib): server `qanunhub_api` rolu ilə qoşulur, öz cədvəllərinin sahibidir, `profiles`-i yalnız oxuyur.
3. **Auth**: Authentication → Sign In / Providers → Email aktiv, **Confirm email** açıq. Authentication → URL Configuration: *Site URL* = tətbiqin ünvanı (məs. `https://qanunhub.az`), *Redirect URLs*-ə `https://qanunhub.az/**` əlavə edin (təsdiq və şifrə bərpası linkləri `/` və `/sifre-yenile` ünvanlarına qayıdır). Email şablonlarını Azərbaycan dilinə çevirmək tövsiyə olunur; istehsalda öz SMTP provayderinizi qoşun.
4. **Server**: `.env.example` → `.env`: `SUPABASE_URL`, `SUPABASE_PUBLISHABLE_KEY` (Project Settings → API) və `DATABASE_URL` = `postgres://qanunhub_api.<ref>:<parol>@aws-0-<region>.pooler.supabase.com:6543/postgres` (transaction pooler, `DATABASE_PREPARE=false`). Server ilk başlanğıcda öz cədvəllərini (`users`, irəliləyiş, reytinq, məzmun …) eyni bazada yaradır və hamısında RLS-i açır — Data API onlara çata bilmir, server isə cədvəllərin sahibi kimi qoşulur.
5. **Admin**: `ADMIN_EMAIL`-dəki hesab ilk girişində admin olur; sonradan: `npm run cli -w @qanunhub/server -- set-role <email> admin`.

Token-lər yeni layihələrdə asimmetrik açarla imzalanır və server onları `https://<ref>.supabase.co/auth/v1/.well-known/jwks.json` ilə yoxlayır (issuer `…/auth/v1`, audience `authenticated`, anonim sessiyalar qəbul edilmir). Köhnə HS256 «JWT secret»-lə işləyən layihədə `SUPABASE_JWT_SECRET` təyin edin.

**İstifadəçi axını**: e-poçt + şifrə ilə giriş/qeydiyyat → (təsdiq linki) → **Profilini tamamla** (ad, soyad, unikal istifadəçi adı; tamamlanmayana qədər server bütün öyrənmə API-sini `428 PROFILE_REQUIRED` ilə bağlayır) → kateqoriya seçimi → əsas panel. Sessiyanı `supabase-js` saxlayır və yeniləyir; tətbiq `onAuthStateChange`-ə bağlıdır (`apps/web/src/app.tsx`). Ad, soyad və istifadəçi adı `profiles`-də saxlanılır, server hər sorğuda onları `users.nickname` / `full_name`-ə köçürür (reytinq və sertifikatlar üçün).

## Tez başla (Docker)

```bash
cp .env.example .env
```

```bash
docker compose up --build
```

Tətbiq: http://localhost:8080. İlk açılışda miqrasiyalar tətbiq olunur və `content/build/content.json` bazaya yüklənir.

## Lokal inkişaf

Tələblər: Node.js 20+, Postgres 16 (və ya `scripts/dev-db.sh`), məzmun pipeline-ı üçün Python 3 və `pdftotext` (poppler-utils).

```bash
npm install
```

Supabase-siz lokal baza (auth sxeminin əvəzi ilə):

```bash
scripts/dev-db.sh start          # postgres://postgres@localhost:55432/qanunhub
```

```bash
psql -h /tmp -p 55432 -U postgres -d qanunhub -f scripts/supabase-stub.sql -f supabase/profiles.sql
```

```bash
cp .env.example .env             # DATABASE_URL-i yuxarıdakı ünvana, SUPABASE_* dəyərlərini öz layihənizə dəyişin
set -a; . ./.env; set +a
npm run db:migrate
npm run content:import           # content/build/content.json → baza
```

```bash
npm run dev:server               # API: http://localhost:8080
```

```bash
npm run dev:web                  # Veb: http://localhost:5173 (/api serverə proksilənir)
```

İstehsal quruluşu: `npm run build`, sonra `WEB_DIST=apps/web/dist npm start`.

### Brauzer demosu

```bash
npm run build:demo               # apps/web/dist-demo/index.html
```

Tək HTML fayl, serversiz işləyir: bütün məzmun içindədir; Supabase əvəzinə hesablar, profillər və irəliləyiş brauzerin `localStorage`-ında saxlanılır, ödəniş simulyasiya olunur. Giriş, qeydiyyat, «Profilini tamamla» və şifrə bərpası istehsaldakı kimi işləyir (bərpa linki əvəzinə dərhal «Yeni şifrə» ekranı açılır). Giriş səhifəsində «Demo hesabla bax» bir kliklə hazır hesaba daxil edir. Profil səhifəsində «admin hüququ ver» ilə redaktor panelini də yoxlamaq olar.

### Testlər

```bash
scripts/dev-db.sh start && npm test      # core: 33 test, server API: 19 inteqrasiya testi (qanunhub_test bazası, Supabase əvəzi + profiles.sql)
```

```bash
npm run typecheck
```

## Mühit dəyişənləri

| Dəyişən | Təyinat | Standart |
|---|---|---|
| `SUPABASE_URL` | `https://<ref>.supabase.co` | — |
| `SUPABASE_PUBLISHABLE_KEY` | Publishable (və ya köhnə anon) açar; brauzerə `/api/config` ilə verilir | — |
| `SUPABASE_JWT_SECRET` | Yalnız HS256 ilə imzalayan köhnə layihələr üçün | boş |
| `DATABASE_URL` | Supabase Postgres bağlantısı | — |
| `DATABASE_PREPARE` | Transaction pooler (6543) üçün `false` | `true` |
| `PORT` | Server portu | `8080` |
| `APP_ORIGIN` | Tətbiqin ictimai ünvanı | `http://localhost:5173` |
| `TRUST_PROXY` | Reverse proxy arxasında (`X-Forwarded-For`) | `false` |
| `ADMIN_EMAIL` | Bu e-poçtlu hesab ilk girişində admin olur | — |
| `CATEGORY_CHANGE_LIMIT` | Kateqoriyanı 30 gündə bir dəfə dəyişmək | `true` |
| `WEB_DIST` | Serverin verəcəyi veb quruluşu (Docker təyin edir) | boş |
| `CONTENT_SEED` | Baza boşdursa, başlanğıcda idxal olunan content.json (Docker təyin edir) | boş |
| `MIGRATIONS_DIR` | Miqrasiya qovluğu | `apps/server/migrations` |

Statik hostinqdə (server olmadan) veb tətbiq Supabase ayarlarını `VITE_SUPABASE_URL` və `VITE_SUPABASE_PUBLISHABLE_KEY` build dəyişənlərindən götürür.

## Əsas qaydalar (kodda)

- **İmtahan formatı** (`packages/core/src/exam.ts`): 100 tapşırıqdan 40-ı qanunvericilik. AB/BA: 32 qapalı + 8 açıq (2 bal), maks. 48 bal; AC/BB: 40 qapalı, maks. 40 bal. Alt qrupların keçid faizləri və vəzifələri DİM cədvəlindən (AB1 85% … BB4 65%).
- **Təkrar (SRS)**: SM-2 hibridi. Yeni sual 10 dəq → 1 gün → 3 gün → 7 gün; səhv cavab 10 dəqiqəyə qaytarır. İmtahan tarixi bilinirsə interval qalan günlərin yarısından uzun olmur. 4 dəfə səhv edilən sual «inadkar» sayılır.
- **Paqonda 3 ulduz** (can, pulsuz plan): gündə 3; səhv cavabda biri sönür; bitəndə yeni dərslər 4 saat bağlanır; təkrarlar ulduz xərcləmir; 10 sualdan 8 düz → +1 ulduz (gündə ən çox 2). Premium-da ulduzlar tükənmir.
- **XP**: dərs 10 + ilk cəhddə hər düz cavab 1 (ən çox 8) + səhvsiz dərsə 5; 7 gün ərzində ikinci dəfə keçilən dərs yarım, üçüncü dəfə 0 XP (dərsdə ən azı 3 yeni sual varsa, tam XP); təkrar 5 + hər düz cavab 1. Reytinqə gündə ən çox 600 XP; çox sürətli cavablar (botvari) reytinqə sayılmır.
- **Reytinq**: həftəlik və aylıq, ümumi və kateqoriya üzrə, Bakı vaxtı ilə. Təsdiqlənmiş e-poçtu olan hər öyrənən XP qazandıqca cədvələ düşür. Boş cədvəl görünməsin deyə hər dövr üçün 8 **nümunə istifadəçi** yaradılır (`apps/server/src/samples.ts`; ləqəblərində defis var, real istifadəçi adı ilə toqquşmur; UI-da «nümunə» kimi işarələnir; admin statistikasına daxil deyil).
- **Hərbi rütbələr** (`packages/core/src/military.ts`): bütün rütbələr hamıya açıqdır, Premium-dan asılı deyil. Hamı **Gizir**dən başlayır və «xidmət balı» ilə yüksəlir: Baş gizir 50, Kiçik leytenant 120, Leytenant 200, Baş leytenant 400, Kapitan 1000, Mayor 2000, Polkovnik-leytenant 3500, Polkovnik 5500; general rütbələri həm də ardıcıl gün tələb edir: General-mayor 8000 + 14 gün, General-leytenant 11500 + 21 gün, General-polkovnik 16000 + 30 gün, **Ordu generalı** (paqonda dövlət gerbi) 22000 + 45 gün. Xidmət balı = qazanılan XP × seriya əmsalı (30 günlük seriyada x2). Məşq edilməyən hər gün balın 5%-i silinir (ən azı 80, 400 baldan aşağıda ən azı 20), ulduzların bitməsi (−40) və mətni oxumadan cavablamaq (−60) «məsuliyyətsizlik» sayılır; bal sıfırdan aşağı düşmür, zabit olmuş öyrənən isə **Kiçik leytenant**dan aşağı enmir. Rütbə adı profildə və reytinqdə ləqəbin yanında görünür.
- **Təltiflər**: 12 nişan, medal və orden, hər biri I–III dərəcəli (dərslər, səhvsiz dərslər, bölmə və final testləri, 100% final, sınaqda keçid və 90%+, seriya, düzgün cavablar, yarışda ilk üçlük və qələbə, təsdiqlənən səhv bildirişi). Yeni təltif nəticə ekranında göstərilir.
- **Yarışlar**: admin yaradır (ad, kateqoriya, başlanğıc və bitmə vaxtı, sual sayı, vaxt limiti). Eyni kateqoriyada hamıya eyni suallar düşür (mənbə və redaksiya suallarının qarışığı), bir cəhd verilir; bal bərabər olduqda tez bitirən irəlidə olur. Yarış bitəndə ilk üç yerə avtomatik **PDF sertifikat** (ad-soyad profildən, `QH-XXXX-XXXX` kodu ilə) və təltif verilir; sertifikatın həqiqiliyi giriş səhifəsində «Sertifikatı yoxla» ilə yoxlanılır.
- **Qeydiyyatdan əvvəl rəqəm yoxdur**: giriş və qeydiyyat səhifələri sual, dərs və tapşırıq saylarını göstərmir; imtahan formatı, sual bankının həcmi və proqram yalnız daxil olduqdan sonra görünür.
- **İki sual hovuzu**: *formativ* suallar (`content/authored/`, redaksiyanın yazdığı) yalnız dərslərdə — hər dərsdə 2–4 qısa yoxlama, izahı qanundan sitatla. *Mənbə* sualları (test kitablarından) bölmə testlərində, final testində və sınaq imtahanında; formativ suallar yalnız mənbə sualı çatmadıqda boşluğu doldurur. Gündəlik təkrar hər ikisini əhatə edir.
- **Bölmə testi**: bölmənin (alt mövzunun) bütün dərsləri bitəndə açılır, 10 sual, keçid 80%, nəticə yolda göstərilir (`topic_finals` cədvəlində `sec:<bölmə>` açarı ilə).
- **Final testi**: 20 sual, keçid 80%, pulsuz planda 24 saatda bir cəhd. **Sınaq imtahanı**: kateqoriyanın formatında 40 tapşırıq, 50 dəqiqə.
- **Kateqoriyalar**: AC, BA, BB seçilə bilər; AB onboardinqdə və profildə «Tezliklə» kimi görünür və server tərəfindən qəbul edilmir (`AVAILABLE_CATEGORIES`, `packages/core/src/types.ts`). AB materialı hazır olanda onu siyahıya əlavə etmək kifayətdir.

## Təhlükəsizlik

- Düzgün cavablar klientə göndərilmir: hər cavab serverdə yoxlanılır, nəticə və XP serverdə hesablanır (istifadəçi üzrə `pg_advisory_xact_lock`, təkrar `complete` idempotentdir).
- Şifrələr, sessiyalar, e-poçt təsdiqi və bərpa Supabase Auth-dadır. Server hər sorğuda `Authorization: Bearer` token-ini JWKS (və ya köhnə layihədə HS256 secret) ilə yoxlayır: imza, issuer, audience `authenticated`, rol; anonim sessiyalar rədd edilir. E-poçtun təsdiqi `auth.users.email_confirmed_at`-dan oxunur.
- `profiles` RLS ilə qorunur (yalnız öz sətri; `anon` girişi yoxdur); `username_available` yalnız daxil olmuş istifadəçiyə «bəli/xeyr» qaytarır. Serverin öz cədvəllərində RLS açıqdır və heç bir policy yoxdur, ona görə Data API (anon/authenticated) onları görmür. Yeni cədvəl əlavə edən miqrasiya da RLS-i açmalıdır.
- `service_role`/secret açar heç yerdə istifadə olunmur; brauzerə yalnız publishable açar gedir.
- Bütün yazma sorğularında `X-Requested-With` başlığı, sərt CSP (`connect-src` yalnız öz domen və Supabase), `X-Frame-Options: DENY`.
- Sorğu limiti yaddaşdadır (bir server nüsxəsi üçün; bir neçə nüsxədə Redis-ə keçirilməlidir). Giriş və qeydiyyat limitləri Supabase Auth-dadır.
- Admin əməliyyatları audit jurnalına yazılır (əvvəlki və sonrakı dəyərlərlə).

## Məzmun pipeline-ı

```bash
python3 tools/content/build.py <mənbə-qovluğu> content/build/content.json
```

Mənbə qovluğu: `files.tsv` (`fayl-id<TAB>ölçü<TAB>başlıq`) və `pdf/<fayl-id>.pdf`. Pipeline:

1. PDF-i mətnə çevirir (iki sütunlu səhifələri ayrıca tanıyır), brend/reklam səhifələrini və şrift xətalarını («dö vlət», «olacağ ını») təmizləyir.
2. Konspektlərdən qanun maddələrini, «Test və cavablar» fayllarından sualları və cavab açarlarını, sual-cavab fayllarından kartları çıxarır.
3. Proqramın 21 mövzusu üzrə dərslər qurur (≤5 maddə, ~2200 simvol), sualları maddə istinadı və mətn oxşarlığı ilə dərslərə bağlayır, eyni suala aid variantları bir «vahid»də birləşdirir.
4. Keyfiyyət bayraqları qoyur. `no_key`, `key_conflict`, `dup_options`, `garbled` və s. olan suallar **qaralama** kimi qalır və hüquqşünas təsdiqləyənə qədər istifadəçiyə göstərilmir.

5. `content/authored/*.json` fayllarındakı formativ sualları və bölmələri birləşdirir (`tools/content/authored.py`): hər sual dərsə bağlanır, variantlar sabit qaydada qarışdırılır, ID sualın mətnindən hesablanır.

Formativ sual faylının formatı (düzgün variant `a` indeksi ilə; adətən 0 yazılır, qarışdırma pipeline-dadır):

```json
{"sections": [{"from": 1, "title": "Ümumi müddəalar"}, {"from": 6, "title": "..."}],
 "questions": [{"l": 3, "q": "Sual", "o": ["düzgün", "səhv 1", "səhv 2", "səhv 3"], "a": 0, "r": "m. 5.2", "e": "Qanun: «…»"}]}
```

Yoxlama və baxış: `python3 tools/content/authored.py status` (hər mövzuda neçə dərsin ən azı 2 sualı var, xətalar), `python3 tools/content/authored.py show <mövzu> 1 10` (dərslərin qanun mətni).

6. Mətnləri təmizləyir və yoxlanmış düzəlişləri tətbiq edir (`tools/content/polish.py`): parçalanmış sözlər və OCR səhvləri, dırnaq və boşluqlar, sütun bölgüsündən qırılmış suallar, variantlara yapışmış səhifə başlıqları və nömrələri, sual sözü düşmüş suallar («… aid deyil?» → «… hansı aid deyil?»), qanun kartlarında maddə başlıqları və bir kartda iki maddə olanda «(davamı)» kartlarının adı. Sual-cavab fayllarında iki sətrə bölünmüş suallar bir yerə yığılır (`parse_qa.py`); bərpa oluna bilməyən kartlar buraxılır. Sonra `content/fixes/` fayllarını tətbiq edir:
   - `items.json` — sual üzrə: `answer` (yeni açar), `expect` (açarın gözlənilən mətni, qanunla yoxlanılıb), `stem`/`options`/`statements`/`explanation`, `replace`, `publish`/`draft`, `note`. Düzəliş eyni vahiddəki variantlara da ötürülür.
   - `cards.json` — kart üzrə `[köhnə, yeni]` cütləri (`>>` ilə başlayan köhnə mətn kartı oradan sonuna qədər kəsir).
   - `phrases.json` — bütün suallarda dəqiq mətn əvəzləmələri (yazı səhvləri).
   Köhnəlmiş düzəliş tapılmasa, build «fix problem» yazır.

Yoxlama alətləri: `tools/content/check.py <mövzu> [başla] [say] [--brief]` (hər sual üçün qanundan ən uyğun cümlə; `!` — səhv variant qanuna daha yaxındır), `tools/content/lawgrep.py <mövzu> <regex>`, `tools/content/review.py dump|count`, `tools/content/fixadd.py '<json>'` və ya `fixadd.py phrase köhnə yeni`.

Nəticə: `content/build/report.md`. Sual və dərs ID-ləri sabitdir (fayl + sual nömrəsi), ona görə yenidən idxal istifadəçilərin təkrar tarixçəsini pozmur; redaktorların admin panelində etdiyi düzəlişlər idxalda saxlanılır (`--overwrite-edited` ilə üstünə yazılır).

**Hüquqşünaslar üçün iş axını**: Admin paneli → Məzmun → «Bayraq» filtri. Hər sualda düzgün cavabı, izahı, istinadı redaktə edib statusu «Dərc olunub» etmək olar. İstifadəçi şikayətləri «Şikayətlər» bölməsinə düşür; təsdiqlənən şikayətə görə istifadəçi +20 XP alır.

### Hazırkı məzmun (2026-10-30)

21 mövzu, 71 bölmə, 384 dərs, 1867 izah kartı (1245 qanun maddəsi, 611 sual-cavab, 11 qeyd), 3812 sual:
- **1078 formativ sual** — AC/BA/BB proqramına düşən 368 dərsin hər birində ən azı 2 sual; hər birinin izahında maddə istinadı var, 835-ində qanundan sitat, qalanlarında qısa izah. İzahı yalnız istinaddan ibarət olan 339 sualın sitatı pipeline-da maddənin mətnindən avtomatik götürülür və sualla uyğunluğu yoxlanılır.
- **2734 mənbə sualı** — 2682 dərc olunub, 52 qaralama.

**Məzmunun yoxlanması.** Bütün mənbə suallarının cavab açarları qanun mətni ilə tutuşdurulub (Konstitusiya sual-sual, digər mövzular `check.py` ilə). Nəticə `content/fixes/`-dədir: 184 sual üzrə düzəliş — 38 cavab açarı dəyişdirilib, 31 düzəlişdə açarın mətni qanunla təsdiqlənib (`expect`), 145 sualın mətni bərpa edilib (qırılmış və ya qarışmış suallar, variantlar, müddəalar), 17 sual qeyri-müəyyən və ya yoxlanıla bilmədiyi üçün qaralamaya çıxarılıb, 15 qaralama yoxlanıb dərc olunub; 252 yazı səhvi əvəzləməsi, 21 kart düzəlişi.

Diqqət tələb edənlər:

- **Material yoxdur**: Təsnifat, Dövlət satınalmaları, Büdcə sistemi. Bu mövzular yolda «Tezliklə» kimi görünür.
- **Mənbə sualı azdır**: Dövlət sirri (25), Əmək Məcəlləsi (28), Mülki Məcəllə (30). Bu mövzuların bölmə testlərində formativ suallar da istifadə olunur.
- **Qaralamalar**: cavab açarı tapılmayan (o cümlədən Kargüzarlıq «Test 2» faylı), fərqli fayllarda fərqli açarı olan və mətni bərpa edilə bilməyən suallar — admin panelində «Bayraq» filtri ilə.
- **Hüquqşünasların yoxlaması** yenə tövsiyə olunur, xüsusən formativ suallar və qanunvericiliyə son dəyişikliklər üçün.

## Yayım: Vercel + Supabase

İstehsal sxemi: veb tətbiq Vercel CDN-dən statik verilir, `/api/*` bir Node.js funksiyasıdır (`apps/server/src/vercel.ts`, region `fra1` — Supabase `eu-central-1`-ə yaxın). Funksiya soyuq başlanğıcda miqrasiyaları tətbiq edir və paketdəki məzmunun versiyası bazadakından fərqlidirsə onu yükləyir (redaktorun düzəlişləri saxlanılır; eyni anda başlayan nüsxələr advisory lock ilə gözləyir).

```bash
SUPABASE_URL=https://<ref>.supabase.co npm run build:vercel     # .vercel/output
```

```bash
npx vercel deploy --prebuilt --prod
```

Vercel layihəsinin mühit dəyişənləri: `DATABASE_URL` (yuxarıdakı pooler ünvanı), `SUPABASE_URL`, `SUPABASE_PUBLISHABLE_KEY`, `ADMIN_EMAIL`. Supabase → Authentication → URL Configuration: *Site URL* = Vercel ünvanı, *Redirect URLs* = `<ünvan>/**`. Pulsuz Supabase planında standart SMTP yalnız komanda üzvlərinə məktub göndərir: ya öz SMTP-nizi qoşun, ya da *Confirm email*-i söndürün (onda reytinq dərhal açılır).

## Növbəti mərhələ: ödəniş

Hazır olanlar: planlar (`monthly` 12.99 AZN, `exam3` 29.99 AZN / 3 ay), `subscriptions` və `payments` cədvəlləri, Premium-un verilməsi/uzadılması (`grantPremium`). Premium açılanda `premiumSettings.available = true` edilir; hazırda heç kim, admin də daxil, Premium imkanlarından istifadə edə bilmir. `POST /api/billing/checkout` hazırda `501 NOT_IMPLEMENTED` qaytarır və istifadəçiyə «tezliklə» bildirişi göstərilir.

Qoşulma üçün lazım olanlar:

1. Hüquqi şəxs və bank/ödəniş provayderi ilə müqavilə (yerli kart ödənişləri və təkrarlanan ödəniş dəstəyi).
2. `checkout`: provayderdə ödəniş sessiyası yaratmaq, `payments`-ə `pending` yazmaq, istifadəçini ödəniş səhifəsinə yönləndirmək.
3. Webhook: imzanı yoxlamaq, idempotent emal (provayderin əməliyyat ID-si unikal), uğurlu ödənişdə `grantPremium`, abunəlik yenilənməsi və ləğvi.
4. İstifadə şərtləri, məxfilik siyasəti, pulun qaytarılması qaydaları və vergi (ƏDV) statusu.
5. Supabase Auth üçün öz SMTP provayderi və Azərbaycan dilində e-poçt şablonları.

## Hüquqi qeyd

Məzmun tədris məqsədlidir, hüquqi məsləhət deyil. Qanunların rəsmi mətni: e-qanun.az. Qanunvericilik dəyişdikcə suallar hüquqşünaslar tərəfindən yenilənməlidir (admin panelində «Köhnəlmiş» şikayətləri və bayraqları).
