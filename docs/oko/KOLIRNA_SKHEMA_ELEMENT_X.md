# Кольорова схема застосунку OKO для Android (Element X): як влаштована, що з чим пов'язано, що в якій зоні

**Дата:** 28.11.2026 · **Підготував:** інтегратор чату · **Основа:** код `ai/oko-brand` (Element X, тег `oko/main` v26.11.1 + бренд OKO)
**Для кого:** власник і дизайнер OKO. Таблиця всіх кольорів — у кінці.

## 1. Три рівні кольорів

```
Палітра Element (база)            →   Смислові кольори (токени)           →   Екрани
Gray1400 = #1B1D22, Green900 = …      textPrimary, bgCanvasDefault, …         кнопки, тексти, фони…
~300 базових відтінків                108 токенів × світла / темна тема       ~800 місць у коді
```

1. **База (палітра)** — сірі `Gray100…1400`, зелені `Green…`, червоні `Red…`, сині `Blue…`, декоративні (лайм, блакитний,
   фуксія, фіолетовий, рожевий, помаранчевий) і їх напівпрозорі версії `Alpha…`. Файли
   `libraries/compound/.../tokens/generated/internal/*ColorTokens.kt` — **генеруються Element, змінювати не можна** (🔴).
2. **Смислові кольори (токени)** — 108 назв на кшталт «основний текст», «фон сторінки», «акцентна кнопка». Кожен токен у
   світлій і темній темі посилається на якийсь базовий колір. **Екрани беруть колір саме за назвою токена**, а не за
   кодом кольору. Тому, змінивши токен, ми змінюємо колір **усюди, де цей токен ужито**.
3. **Похідні:**
   - **Схема Material** (стандартні компоненти Android: верхня панель, діалоги, поля, перемикачі; ~50 місць) будується
     **з тих самих токенів** — напр. `primary = bgActionPrimaryRest`, `background = bgCanvasDefault`,
     `onSurface = textPrimary`, `error = textCriticalPrimary`. Змінюєш токен — змінюється й Material.
   - **Псевдоніми OKO/Element** (`ColorAliases.kt`): бульбашки повідомлень, фон кнопок PIN, підкладка дати в стрічці тощо.

**Позначення кольорів** — лише шістнадцяткові sRGB (`#RRGGBB`, у деяких — прозорість `α…%`). RAL, Pantone чи CMYK
застосунок не використовує; якщо потрібна відповідність фірмовому RAL — дизайнер підбирає найближчий HEX вручну.

## 2. Що в якій зоні

| Що змінюємо | Як | Де діє | Зона |
|---|---|---|---|
| **Будь-який зі 108 токенів**, окремо для світлої й темної теми | `OkoPalette.kt` (наш файл, підключений штатним механізмом Element для брендування) | **весь застосунок**, усюди, де цей токен (+ Material) | 🟢 |
| Бульбашки «мої» / «чужі», фон кнопок PIN, підкладка дати, доріжка індикатора, банер закріпленого повідомлення | `ColorAliases.kt`, по рядку з позначкою `// OKO:` (бульбашки вже так зроблено) | лише ці елементи | 🟡 |
| Колір **лише на одному екрані** (напр. інший фон тільки на екрані PIN) | правка цього екрана | один екран | 🟡 (дрібна) / 🔴 (якщо багато) |
| Кольори, прописані прямо в екранах кодом: логотип Element, фон онбордингу, градієнт входу, слайдер, вміст файлу | правка екрана | ці місця | 🟡–🔴 (логотип і онбординг ми вже замінили своїми ресурсами) |
| Базова палітра (`Gray900` тощо) | — | — | 🔴 не чіпаємо |

**Висновок:** практично всю кольорову схему можна змінити в 🟢 зоні — підміною смислових токенів. Робити це треба
**групами** (п. 3), інакше елементи, що в Element мають однаковий колір, стануть різнобарвними.

## 3. Пов'язані групи — «змінив одне, змінилося все це»

Нижче — **світла тема**; у темній ті самі групи, кольори в таблиці наприкінці. «Місць» — скільки разів токен ужито в
коді екранів (без тестів і превʼю).

### 3.1. Основний темний (у світлій) — `#1B1D22` (Gray1400)
Один базовий колір, п'ять токенів:
- `textPrimary` — **основний текст** усюди: назви чатів, текст повідомлень, заголовки, поля введення (163 місця);
- `iconPrimary` — основні значки: меню, плеєр, вкладення, замок PIN (47);
- `bgActionPrimaryRest` — **головні кнопки й вибрані фільтри** (у Material — `primary`). **OKO вже змінив на зелений**
  `#008069` / `#21C063`: тому головні кнопки й вибраний фільтр у нас зелені;
- `textActionPrimary` — текстові кнопки у верхній панелі; `bgBadgePrimary` — темні мітки.
Якщо змінити `textPrimary` — зміниться весь основний текст; кнопки — окремо (`bgActionPrimary*`).

### 3.2. Вторинний сірий — `#656D77` (Gray900)
- `textSecondary` — **другорядний текст**: останнє повідомлення в списку чатів, час, підписи, пояснення (**184 місця —
  найпоширеніший колір**); у Material — `secondary`, `onSurfaceVariant`;
- `iconSecondary` — другорядні значки: верхня панель головного екрана, позначки прочитання, голосові (53).

### 3.3. Слабкий сірий — `#818A95` (Gray800) і `#A6ADB7` (Gray700)
- `textDisabled`, `iconTertiary`, `borderInteractivePrimary` (рамки чекбоксів, пошуку, реакцій) — Gray800;
- `iconDisabled`, `iconQuaternary` (хвиля голосового, «ручка» шторки), `bgActionPrimaryDisabled` (неактивна кнопка) — Gray700.

### 3.4. Фон — білий `#FFFFFF` (у темній `#101317`)
Дев'ять токенів на одному кольорі: `bgCanvasDefault` (**фон усіх екранів**, стрічки, головного; Material `background` /
`surface`), `bgCanvasDefaultLevel1` (меню, банери), `bgActionSecondaryRest`, `bgActionTertiaryRest`, `bgBadgeDefault`,
кінці градієнтів, а також **`textOnSolidPrimary` і `iconOnSolidPrimary` — текст і значки НА кольорових кнопках**.
Важливо: якщо зробити фон кремовим, текст на зелених кнопках лишиться білим (це окремі токени) — так і треба.

### 3.5. Світло-сірі підкладки — `#F0F2F5` (Gray300) і `#E1E6EC` (Gray400)
- `bgSubtleSecondary` — поле пошуку, поля введення, налаштування, плашки (45); `separatorSecondary` — тонкі лінії;
- `bgSubtlePrimary` — **кнопки цифр PIN**, реакції, відео (15); `separatorPrimary` — роздільники; `bgBadgeSecondary`.
- Окремо (псевдоніми, 🟡): бульбашка «чужі» = Gray300, «мої» = Gray400 у Element — **в OKO замінено**: «мої» `#D9FDD3`,
  «чужі» лишились Element (світла) / `#21282C` (темна), «мої» темна `#173A2C`.

### 3.6. Акцент (фірмовий зелений) — Element `#007A61` (Green900) → **OKO `#008069` / темна `#21C063`**
Десять токенів на одному кольорі в Element:
- уже змінені OKO: `bgAccentRest` (перемикачі, чекбокси, кнопка «+», радіо), `iconAccentPrimary` (лічильник
  непрочитаних, геолокація), `textActionAccent` (посилання-дії, «нові повідомлення»), `borderAccentPrimary`,
  `gradientActionStop3`, а також відтінки `bgAccentHovered/Pressed/Subtle`, `bgBadgeAccent`, `textBadgeAccent`
  (згадки @), `iconAccentTertiary` (курсор, хвиля), градієнт дії `gradientActionStop1–4`;
- **ще НЕ змінені** (лишились Element `#007A61`): **«успіх»** — `iconSuccessPrimary` (галочки «успішно», статус
  учасника, 12 місць), `textSuccessPrimary`, `bgSuccessRest`, `borderSuccessPrimary`, `textActionSuccess`. Різниця з OKO
  ледь помітна (`#007A61` проти `#008069`), але для чистоти — **замінити разом** (🟢).

### 3.7. Небезпека (червоний) — `#D51928` (Red900), темна `#FD3E3C`
`textCriticalPrimary` (помилки, «Вийти», «Видалити»; Material `error`), `iconCriticalPrimary`, `bgCriticalPrimary`
(червона кнопка, крапка «наживо»), `borderCriticalPrimary`; світлі підкладки — `bgCriticalSubtle`, `borderCriticalSubtle`.
Раджу **не змінювати** — червоний упізнаваний як «небезпечно».

### 3.8. Інформація й посилання (синій) — `#064AB1` (Blue1100), темна `#7AACF4`
`textLinkExternal` (**посилання в повідомленнях**), `textInfoPrimary`, `iconInfoPrimary`, `textBadgeInfo`; підкладки
`bgInfoSubtle`, `bgBadgeInfo`, `borderInfoSubtle`; фокус поля — `borderFocused` `#0467DD`.

### 3.9. Аватари без фото — декоративні пари `bgDecorative1–6` / `textDecorative1–6`
Лайм, блакитний, фуксія, фіолетовий, рожевий, помаранчевий: фон кружечка з ініціалами + колір букв. Людині/кімнаті колір
обирається автоматично з цих шести. Можна замінити всі шість пар на фірмові (🟢), але зберегти контраст букв і фону.

### 3.10. Градієнти
`gradientAction*` (зелений, уже OKO), `gradientCritical*`, `gradientInfo*`, `gradientSubtle*` — плавні переходи на окремих
заставках і банерах.

## 4. Кольори шрифту

Окремого «кольору шрифту» немає — це ті самі токени з префіксом `text…`:
основний `textPrimary`, другорядний `textSecondary`, неактивний `textDisabled`, на кольорових кнопках
`textOnSolidPrimary`, дії `textActionPrimary` / `textActionAccent`, посилання `textLinkExternal`, помилки
`textCriticalPrimary`, успіх `textSuccessPrimary`, мітки `textBadge…`, аватари `textDecorative1–6`. Усі — 🟢.
**Сам шрифт** (гарнітура) — окреме питання: зміна для всього застосунку — одна заміна в темі (🟡).

## 5. Правила для дизайнера

1. Змінювати **групами** з п. 3; не розводити токени, що в Element однакові, без причини.
2. Для кожного нового кольору — **обидві теми** (світла й темна).
3. Контраст: текст до фону ≥ 4,5 : 1, великі заголовки й значки ≥ 3 : 1 (перевірити пари `text…`/`icon…` на
   `bgCanvasDefault`, `bgSubtleSecondary`, бульбашках і шпалерах).
4. Червоний (небезпека) і синій (посилання) — без потреби не чіпати.
5. Здавати — таблицею «токен → світла → темна → чому», як у додатку нижче; Codex вносить її в `OkoPalette.kt`.

## Додаток. Усі смислові кольори (108) — Element і OKO

«База» — назва кольору з палітри Element. «OKO зараз» — заповнено, якщо OKO вже змінив цей токен. 0 місць — токен
визначено, але в поточній версії екранів не вжито (або вжито через Material / псевдоніми).

| Токен | Світла: база → колір | Темна: база → колір | OKO зараз (світла / темна) | Місць у коді |
|---|---|---|---|---|
| **Текст (колір шрифту)** | | | | |
| `textActionAccent` | Green900 → `#007A61` | Green900 → `#129A78` | #008069 / #21C063 | 11 |
| `textActionPrimary` | Gray1400 → `#1B1D22` | Gray1400 → `#EBEEF2` |  | 3 |
| `textActionSuccess` | Green900 → `#007A61` | Green900 → `#129A78` |  | 0 |
| `textBadgeAccent` | Green1100 → `#005C45` | Green1100 → `#1FC090` | #005C4B / #5BD48D | 5 |
| `textBadgeInfo` | Blue1100 → `#064AB1` | Blue1100 → `#7AACF4` |  | 1 |
| `textCriticalPrimary` | Red900 → `#D51928` | Red900 → `#FD3E3C` |  | 32 |
| `textDecorative1` | Lime1100 → `#005F00` | Lime1100 → `#56C02C` |  | 1 |
| `textDecorative2` | Cyan1100 → `#00548C` | Cyan1100 → `#21BACD` |  | 1 |
| `textDecorative3` | Fuchsia1100 → `#822198` | Fuchsia1100 → `#D991DE` |  | 1 |
| `textDecorative4` | Purple1100 → `#5D26CD` | Purple1100 → `#AD9CFE` |  | 1 |
| `textDecorative5` | Pink1100 → `#9F0850` | Pink1100 → `#FE84A2` |  | 1 |
| `textDecorative6` | Orange1100 → `#9B2200` | Orange1100 → `#F6913D` |  | 1 |
| `textDisabled` | Gray800 → `#818A95` | Gray800 → `#656C76` |  | 15 |
| `textInfoPrimary` | Blue1100 → `#064AB1` | Blue1100 → `#7AACF4` |  | 1 |
| `textLinkExternal` | Blue1100 → `#064AB1` | Blue1100 → `#7AACF4` |  | 2 |
| `textOnSolidPrimary` | ThemeBg → `#FFFFFF` | ThemeBg → `#101317` |  | 11 |
| `textPrimary` | Gray1400 → `#1B1D22` | Gray1400 → `#EBEEF2` |  | 163 |
| `textSecondary` | Gray900 → `#656D77` | Gray900 → `#808994` |  | 184 |
| `textSuccessPrimary` | Green900 → `#007A61` | Green900 → `#129A78` |  | 2 |
| `textWarningPrimary` | Orange900 → `#BC4500` | Orange900 → `#DA670D` |  | 0 |
| **Фони** | | | | |
| `bgAccentHovered` | Green1000 → `#006B52` | Green1000 → `#17AC84` | #00715D / #3CCB78 | 0 |
| `bgAccentPressed` | Green1100 → `#005C45` | Green1100 → `#1FC090` | #006352 / #5BD48D | 0 |
| `bgAccentRest` | Green900 → `#007A61` | Green900 → `#129A78` |  | 10 |
| `bgAccentSelected` | AlphaGreen300 → `#00B85C α10%` | AlphaGreen300 → `#002412` |  | 1 |
| `bgAccentSubtle` | Green200 → `#F1FBF6` | Green200 → `#001F0E` | #EEF8F5 / #04200F | 0 |
| `bgActionPrimaryDisabled` | Gray700 → `#A6ADB7` | Gray700 → `#4A4F55` |  | 3 |
| `bgActionPrimaryHovered` | Gray1200 → `#3C4045` | Gray1200 → `#BDC3CC` | #00715D / #3CCB78 | 1 |
| `bgActionPrimaryPressed` | Gray1100 → `#4C5158` | Gray1100 → `#A3AAB4` | #006352 / #5BD48D | 1 |
| `bgActionPrimaryRest` | Gray1400 → `#1B1D22` | Gray1400 → `#EBEEF2` | #008069 / #21C063 | 9 |
| `bgActionSecondaryHovered` | AlphaGray200 → `#366881 α3%` | AlphaGray200 → `#D9C3DF α3%` |  | 1 |
| `bgActionSecondaryPressed` | AlphaGray300 → `#052657 α5%` | AlphaGray300 → `#E9DBF0 α5%` |  | 3 |
| `bgActionSecondaryRest` | ThemeBg → `#FFFFFF` | ThemeBg → `#101317` |  | 1 |
| `bgActionTertiaryHovered` | Gray300 → `#F0F2F5` | Gray300 → `#1D1F24` |  | 0 |
| `bgActionTertiaryRest` | ThemeBg → `#FFFFFF` | ThemeBg → `#101317` |  | 0 |
| `bgActionTertiarySelected` | Gray400 → `#E1E6EC` | Gray400 → `#26282D` |  | 1 |
| `bgBadgeAccent` | Green400 → `#C6EEDB` | Green400 → `#002E1B` | #C9EDE4 / #0F3A22 | 5 |
| `bgBadgeCritical` | Red300 → `#FFEFEC` | Red300 → `#470000` |  | 0 |
| `bgBadgeDefault` | ThemeBg → `#FFFFFF` | ThemeBg → `#101317` |  | 1 |
| `bgBadgeInfo` | Blue400 → `#D8E7FE` | Blue400 → `#001E6F` |  | 1 |
| `bgBadgePrimary` | Gray1400 → `#1B1D22` | Gray1400 → `#EBEEF2` |  | 3 |
| `bgBadgeSecondary` | Gray400 → `#E1E6EC` | Gray400 → `#26282D` |  | 0 |
| `bgCanvasDefault` | ThemeBg → `#FFFFFF` | ThemeBg → `#101317` |  | 57 |
| `bgCanvasDefaultLevel1` | ThemeBg → `#FFFFFF` | Gray300 → `#1D1F24` |  | 3 |
| `bgCanvasDisabled` | Gray200 → `#F7F9FA` | Gray200 → `#181A1F` |  | 3 |
| `bgCriticalHovered` | Red1000 → `#BC0F22` | Red1000 → `#FF665D` |  | 0 |
| `bgCriticalPrimary` | Red900 → `#D51928` | Red900 → `#FD3E3C` |  | 5 |
| `bgCriticalSubtle` | Red200 → `#FFF7F6` | Red200 → `#3E0000` |  | 11 |
| `bgCriticalSubtleHovered` | Red300 → `#FFEFEC` | Red300 → `#470000` |  | 0 |
| `bgDecorative1` | Lime300 → `#E0F8D9` | Lime300 → `#002600` |  | 1 |
| `bgDecorative2` | Cyan300 → `#E3F5F8` | Cyan300 → `#001B4E` |  | 1 |
| `bgDecorative3` | Fuchsia300 → `#FAEEFB` | Fuchsia300 → `#37004E` |  | 1 |
| `bgDecorative4` | Purple300 → `#F1EFFF` | Purple300 → `#22006A` |  | 1 |
| `bgDecorative5` | Pink300 → `#FFECF0` | Pink300 → `#450018` |  | 1 |
| `bgDecorative6` | Orange300 → `#FFEFE4` | Orange300 → `#470000` |  | 1 |
| `bgInfoSubtle` | Blue200 → `#F4F8FF` | Blue200 → `#00095D` |  | 1 |
| `bgSubtlePrimary` | Gray400 → `#E1E6EC` | Gray400 → `#26282D` |  | 15 |
| `bgSubtleSecondary` | Gray300 → `#F0F2F5` | Gray300 → `#1D1F24` |  | 45 |
| `bgSubtleSecondaryLevel0` | Gray300 → `#F0F2F5` | ThemeBg → `#101317` |  | 0 |
| `bgSubtleTertiary` | Gray100 → `#FBFCFD` | Gray100 → `#14171B` |  | 5 |
| `bgSuccessHovered` | Green1000 → `#006B52` | Green1000 → `#17AC84` |  | 0 |
| `bgSuccessPressed` | Green1100 → `#005C45` | Green1100 → `#1FC090` |  | 0 |
| `bgSuccessRest` | Green900 → `#007A61` | Green900 → `#129A78` |  | 0 |
| `bgSuccessSubtle` | Green200 → `#F1FBF6` | Green200 → `#001F0E` |  | 1 |
| **Значки** | | | | |
| `iconAccentPrimary` | Green900 → `#007A61` | Green900 → `#129A78` | #008069 / #21C063 | 21 |
| `iconAccentTertiary` | Green800 → `#009B78` | Green800 → `#007A62` | #009B7E / #1A9A4F | 6 |
| `iconCriticalPrimary` | Red900 → `#D51928` | Red900 → `#FD3E3C` |  | 33 |
| `iconDisabled` | Gray700 → `#A6ADB7` | Gray700 → `#4A4F55` |  | 30 |
| `iconInfoPrimary` | Blue1100 → `#064AB1` | Blue1100 → `#7AACF4` |  | 5 |
| `iconOnSolidPrimary` | ThemeBg → `#FFFFFF` | ThemeBg → `#101317` |  | 17 |
| `iconPrimary` | Gray1400 → `#1B1D22` | Gray1400 → `#EBEEF2` |  | 47 |
| `iconPrimaryAlpha` | AlphaGray1400 → `#020408 α90%` | AlphaGray1400 → `#F6F9FE α94%` |  | 0 |
| `iconQuaternary` | Gray700 → `#A6ADB7` | Gray700 → `#4A4F55` |  | 7 |
| `iconQuaternaryAlpha` | AlphaGray700 → `#011532 α34%` | AlphaGray700 → `#E7F1FD α27%` |  | 4 |
| `iconSecondary` | Gray900 → `#656D77` | Gray900 → `#808994` |  | 53 |
| `iconSecondaryAlpha` | AlphaGray900 → `#031021 α61%` | AlphaGray900 → `#E1EFFE α54%` |  | 2 |
| `iconSuccessPrimary` | Green900 → `#007A61` | Green900 → `#129A78` |  | 12 |
| `iconTertiary` | Gray800 → `#818A95` | Gray800 → `#656C76` |  | 13 |
| `iconTertiaryAlpha` | AlphaGray800 → `#03152B α50%` | AlphaGray800 → `#E0EDFF α41%` |  | 0 |
| `iconWarningPrimary` | Orange900 → `#BC4500` | Orange900 → `#DA670D` |  | 0 |
| **Рамки** | | | | |
| `borderAccentPrimary` | Green900 → `#007A61` | Green900 → `#129A78` | #008069 / #21C063 | 0 |
| `borderAccentSubtle` | Green700 → `#0BC491` | Green700 → `#005A43` | #2FB394 / #146B3A | 1 |
| `borderCriticalHovered` | Red1000 → `#BC0F22` | Red1000 → `#FF665D` |  | 0 |
| `borderCriticalPrimary` | Red900 → `#D51928` | Red900 → `#FD3E3C` |  | 2 |
| `borderCriticalSubtle` | Red500 → `#FFC5BC` | Red500 → `#710000` |  | 7 |
| `borderDisabled` | Gray500 → `#CDD3DA` | Gray500 → `#323539` |  | 12 |
| `borderFocused` | Blue900 → `#0467DD` | Blue900 → `#4187EB` |  | 4 |
| `borderInfoSubtle` | Blue700 → `#7EAFF6` | Blue700 → `#0B49AB` |  | 2 |
| `borderInteractiveHovered` | Gray1100 → `#4C5158` | Gray1100 → `#A3AAB4` |  | 0 |
| `borderInteractivePrimary` | Gray800 → `#818A95` | Gray800 → `#656C76` |  | 10 |
| `borderInteractiveSecondary` | Gray600 → `#BDC4CC` | Gray600 → `#3C3F44` |  | 24 |
| `borderSuccessPrimary` | Green900 → `#007A61` | Green900 → `#129A78` |  | 0 |
| `borderSuccessSubtle` | Green500 → `#98E1C1` | Green500 → `#003D29` |  | 1 |
| **Роздільники** | | | | |
| `separatorPrimary` | Gray400 → `#E1E6EC` | Gray400 → `#26282D` |  | 4 |
| `separatorSecondary` | Gray300 → `#F0F2F5` | Gray300 → `#1D1F24` |  | 4 |
| **Градієнти** | | | | |
| `gradientActionStop1` | Green500 → `#98E1C1` | Green1100 → `#1FC090` | #8FD6C4 / #5BD48D | 1 |
| `gradientActionStop2` | Green700 → `#0BC491` | Green900 → `#129A78` | #2E9E86 / #21C063 | 1 |
| `gradientActionStop3` | Green900 → `#007A61` | Green700 → `#005A43` | #008069 / #168A46 | 1 |
| `gradientActionStop4` | Green1100 → `#005C45` | Green500 → `#003D29` | #005C4B / #0B4A26 | 1 |
| `gradientCriticalStop1` | Red200 → `#FFF7F6` | Red200 → `#3E0000` |  | 1 |
| `gradientCriticalStop2` | ThemeBg → `#FFFFFF` | ThemeBg → `#101317` |  | 1 |
| `gradientInfoStop1` | Blue200 → `#F4F8FF` | Blue200 → `#00095D` |  | 1 |
| `gradientInfoStop2` | ThemeBg → `#FFFFFF` | ThemeBg → `#101317` |  | 1 |
| `gradientSubtleStop1` | AlphaGreen500 → `#04B96A α41%` | AlphaGreen500 → `#003D29` |  | 1 |
| `gradientSubtleStop2` | AlphaGreen400 → `#07B661 α23%` | AlphaGreen400 → `#002E1B` |  | 1 |
| `gradientSubtleStop3` | AlphaGreen300 → `#00B85C α10%` | AlphaGreen300 → `#002412` |  | 1 |
| `gradientSubtleStop4` | AlphaGreen200 → `#16BB69 α5%` | AlphaGreen200 → `#001F0E` |  | 1 |
| `gradientSubtleStop5` | AlphaGreen100 → `#16BB79 α3%` | AlphaGreen100 → `#001F0C` |  | 1 |
| `gradientSubtleStop6` | Transparent → `#000000 α0%` | Transparent → `#000000 α0%` |  | 1 |
