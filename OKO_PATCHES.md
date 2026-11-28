# Реєстр змін OKO

## ЧА2 — OKO для Windows

| Файл і рядки | Зміна | Зона | Перевірка |
|---|---|---|---|
| `desktop/ELEMENT_WEB_TAG:1` | Єдине джерело версії Element Web і Desktop | 🟢 новий файл OKO | Тег збігається з випуском GitHub і містить `apps/desktop` |
| `desktop/variant.test.json:1–7`, `desktop/variant.json:1–7` | Окремі ідентифікатори, назви й схеми посилань OKO для тестової та робочої версій | 🟢 нові файли OKO | У збірці використано тестовий варіант |
| `desktop/config/generate.mjs:1–39` | Генерує налаштування з пакета дизайну, із заглушкою сервера й ручним вибором адреси | 🟢 новий файл OKO | Згенерувати JSON і звірити обидві теми, оформлення входу й домашньої сторінки |
| `docs/oko/PROTOKOL.md`, розділ ЧА2 | Статус етапів | 🟢 документація OKO | Звірити з історією гілки |
| `.github/workflows/oko-desktop-build.yml:1–142` | Перевіряє випуск Element і збирає тестовий інсталятор Windows та SHA-256 | 🟢 новий workflow OKO | Зелений `oko-desktop-build`, артефакт `oko-desktop-windows-test` |
| `desktop/config/verify.mjs:1–33` | Звіряє конфігурацію й ресурси у файлі `webapp.asar` збірки | 🟢 новий файл OKO | Крок перевірки пакета у workflow |
| `desktop/screenshots/capture.mjs:1–176` | Знімає вхід, домашню сторінку й чат у двох темах із вигаданою кімнатою Matrix | 🟢 новий сценарій OKO | Шість PNG 1920×1080 в артефакті `oko-desktop-screenshots` |
| `docs/oko/zvity/ZVIT_CHA2.md:1–26` | Встановлення, оновлення й варіанти системної теми | 🟢 документація OKO | Звірити з результатом workflow й вихідним кодом випуску |

## ЧА3 — Windows

| Файли | Зміна | Зона | Перевірка |
|---|---|---|---|
| `branding/oko/desktop/` (пакет `5cbe9e54`) | B5c: значки, логотип входу й знак домашньої. GIF 320×320 | 🟢 ресурси OKO | Порівняння з файлами пакета, зокрема GIF усередині `Setup.exe` |
| `branding/oko/desktop/theme_oko_{light,dark}.json`, `colors.oko-wallpaper-*` | Позначки активної теми й кольори лише для стрічки | 🟡 погоджено для ЧА3 | Знімки світлої, темної і вбудованої тем |
| `branding/oko/desktop/wallpaper/oko-wallpaper.css`; `desktop/config/{brand-webapp,wallpaper,verify}.mjs` | Шпалери лише у стрічці OKO. Перевірка чинних селекторів у вебпакеті | 🟡 погоджено для ЧА3 | Перевірка CSS, вмісту `webapp.asar` і відображення у Playwright |
| `desktop/config/extract-installer-gif.ps1`, `.github/workflows/oko-desktop-build.yml`, `desktop/screenshots/capture.mjs` | Інсталятор, звірка вкладеного GIF і перевірка всіх тем | 🟢 збирання й тести OKO | Зелений `oko-desktop-build` і сім PNG |
| `docs/oko/PROTOKOL.md`, ЧА3 | Статус Windows | 🟢 документація | Звірити з `oko-desktop-build` |
| `docs/oko/zvity/ZVIT_CHA3.md` | Звіт ЧА3 і посилання на артефакти | 🟢 документація OKO | Звірити з обома CI-збірками |


## ЧА4 — перевірка шпалер

| Файли | Зміна | Зона | Перевірка |
|---|---|---|---|
| `branding/oko/wallpaper_khaos/`, `.github/workflows/oko-wallpaper-verify.yml` | Оригінальний архів, контрольні суми та відтворення на Ubuntu 24.04 | 🟢 збирання OKO | SHA-256, побайтова рівність SVG, попіксельна рівність PNG |
| `desktop/config/`, `branding/oko/desktop/wallpaper/oko-wallpaper.css` | Спільна тема ПЧ1 і Onest, палітра й позначки OKO, два PNG лише за світлою стрічкою | 🟡 погоджено в ЧА4 | Звірити знімки 480×900 і 1440×900, обидві теми OKO й вбудовану тему |
| `desktop/package-web.sh`, `.github/workflows/oko-web-build.yml`, `docs/oko/ROZHORTANNIA_WEB.md` | Перевірка підпису Element, вебпакет із SHA-256, знімки Chromium | 🟢 збирання ОКО | `oko-web` та `oko-web-screenshots` |
| `.github/workflows/oko-desktop-build.yml`, `desktop/config/verify-windows-icons.ps1` | Перевірені PNG та B5c з виконуваних файлів, 48 кадрів GIF із `Setup.exe` | 🟢 збирання ОКО | Журнал `oko-desktop-build` і артефакт Windows |
| `desktop/screenshots/capture.mjs` | Перевірки шпалер, шрифтів і кольорів службових рядків у зібраних пакетах | 🟢 тести ОКО | Знімки артефактів та журнал Chromium |
| `branding/oko/wallpaper_khaos/wallpapers.json`, `wallpaper/` | Змінні PNG з одним конфігом. CSS отримує URL з конфігу, збірка бере готові PNG окремо від генератора | 🟢 ресурси OKO | Замінити PNG з тим самим іменем і звірити готовий пакет |
