**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 캐릭터 × 인공지능 — 인공지능 모델 알고리즘을 활용한 이미지 제작 작업

두 트랙 12편으로 이루어진 연구실 해설 시리즈의 첫 화면 저장소입니다. v1.0(2026-12-01): 12편 사이트·실습 노트북·연습장 완성, 그림은 차례로 채우는 중.

| 트랙 | 저장소 | 부제 |
|---|---|---|
| 분류편 | `character_x_ai_classify` | 가르는 눈 — 모으고, 가르고, 검수한다 |
| 생성편 | `character_x_ai_generate` | 그리는 손 — 줄이고, 되살리고, 그린다 |

- 공통 지침서: `docs/COMMON_GUIDE.md`
- 공통 부품: `shared/`에 이 시리즈에서 새로 만든다. `shared/ref_07/`은 「구조 먼저 그리기 연구실 07」(그대로 유지, 수정 없음)에서 가져온 참조용 사본이다.
- 읽는 순서: 분류 0 → 생성 0 → 분류 1 → 생성 1 → … → 분류 5 → 생성 5

글 · 안상선 ((주)M-Robo 대표)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/character_x_ai/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/character_x_ai/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/character_x_ai/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/character_x_ai/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/character_x_ai/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/character_x_ai/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/character_x_ai/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="en"></a>

# Character × AI — Image Creation with AI Model Algorithms

This is the top-level repository for a lab commentary series of two tracks and 12 episodes. v1.0 (2026-12-01): the 12-episode site, practice notebooks, and workbook are complete; illustrations are being added one by one.

| Track | Repository | Subtitle |
|---|---|---|
| Classification Track | `character_x_ai_classify` | The Eye that sorts — Gather, sort, and review |
| Generation Track | `character_x_ai_generate` | The Hand that draws — Shrink, restore, and draw |

- Common guide: `docs/COMMON_GUIDE.md`
- Shared parts: newly built in `shared/` for this series. `shared/ref_07/` is a reference copy taken from "Structure-First Drawing Lab 07" (kept as is, not modified).
- Reading order: Classification 0 → Generation 0 → Classification 1 → Generation 1 → … → Classification 5 → Generation 5

Written by Ahn Sangsun (CEO, M-Robo Inc.)

## Language

This series is available in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Add `?lang=en` to the end of the address to open directly in that language.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/character_x_ai/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/character_x_ai/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/character_x_ai/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/character_x_ai/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/character_x_ai/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/character_x_ai/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/character_x_ai/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="zh"></a>

# 角色 × 人工智能 — 利用人工智能模型算法的图像制作工作

由两条路线共 12 篇组成的研究室解说系列的首页仓库。v1.0（2026-12-01）：12 篇网站、实践笔记本、练习本已完成，插图正在逐步补充。

| 路线 | 仓库 | 副标题 |
|---|---|---|
| 分类篇 | `character_x_ai_classify` | 分辨之眼 — 归纳、分辨、检验 |
| 生成篇 | `character_x_ai_generate` | 绘制之手 — 压缩、复原、绘制 |

- 通用指南：`docs/COMMON_GUIDE.md`
- 通用组件：在 `shared/` 中为本系列新建。`shared/ref_07/` 是从「先画结构研究室 07」（原样保留，未作修改）引入的参考副本。
- 阅读顺序：分类 0 → 生成 0 → 分类 1 → 生成 1 → … → 分类 5 → 生成 5

撰文 · 安相善（M-Robo 公司 CEO）

## 语言

本系列提供韩文原版以及 6 种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次访问韩文页面时，若浏览器语言为受支持语言，则会切换到该语言版。通过译文地址访问时则直接打开。
- 在地址末尾加上 `?lang=en` 等参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/character_x_ai/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/character_x_ai/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/character_x_ai/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/character_x_ai/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/character_x_ai/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/character_x_ai/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/character_x_ai/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ja"></a>

# キャラクター × AI — AIモデルのアルゴリズムを活用した画像制作作業

二つのトラック12編からなる研究室解説シリーズの最初の画面のリポジトリです。v1.0(2026-12-01)：12編のサイト・実習ノートブック・練習帳を完成、図は順次追加中。

| トラック | リポジトリ | 副題 |
|---|---|---|
| 分類編 | `character_x_ai_classify` | 見分ける目 — 集めて、分けて、検収する |
| 生成編 | `character_x_ai_generate` | 描く手 — 削り、復元し、描く |

- 共通ガイド: `docs/COMMON_GUIDE.md`
- 共通部品: `shared/`にこのシリーズで新たに作成。`shared/ref_07/`は「構造を先に描く研究室07」（そのまま維持、修正なし）から取り込んだ参照用コピーです。
- 読む順番：分類 0 → 生成 0 → 分類 1 → 生成 1 → … → 分類 5 → 生成 5

文 · Ahn Sangsun（株式会社M-Robo 代表）

## 言語

このシリーズは韓国語の原本と外国語版6種で見ることができます。

- 選び方：画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスから入ればそのまま開きます。
- アドレスの末尾に`?lang=en`のように付けると、その言語で直接開きます。
- 言語版ファイルは`名前.言語コード.html`の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/character_x_ai/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/character_x_ai/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/character_x_ai/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/character_x_ai/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/character_x_ai/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/character_x_ai/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/character_x_ai/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="uz"></a>

# Personajlar × sun'iy intellekt — sun'iy intellekt model algoritmlaridan foydalangan holda tasvir yaratish ishi

Ikki yoʻnalishdan iborat 12 qismli laboratoriya sharhlari seriyasining bosh sahifa ombori. v1.0 (2026-12-01): 12 qismli sayt, mashq daftarlari va mashq daftari tayyor; rasmlar bosqichma-bosqich toʻldirilmoqda.

| Yoʻnalish | Ombor | Kichik sarlavha |
|---|---|---|
| Tasniflash qismi | `character_x_ai_classify` | Ajratuvchi koʻz — yigʻadi, ajratadi, tekshiradi |
| Yaratish qismi | `character_x_ai_generate` | Chizuvchi qoʻl — qisqartiradi, tiklaydi, chizadi |

- Umumiy qoʻllanma: `docs/COMMON_GUIDE.md`
- Umumiy qismlar: `shared/` da bu seriya uchun yangidan yaratilgan. `shared/ref_07/` — «Tuzilmani avval chizish laboratoriyasi 07» dan (oʻzgartirilmagan) olingan malumot nusxasi.
- Oʻqish tartibi: tasniflash 0 → yaratish 0 → tasniflash 1 → yaratish 1 → … → tasniflash 5 → yaratish 5

Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari)

## Til

Bu seriyani koreys asl nusxasida va 6 ta chet tilidagi nusxada oʻqish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katakchasi yoki pastki oʻng burchakdagi 🌐 banner orqali. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi nusxaga oʻtadi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda toʻgʻridan-toʻgʻri ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Toʻgʻridan-toʻgʻri koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/character_x_ai/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/character_x_ai/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/character_x_ai/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/character_x_ai/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/character_x_ai/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/character_x_ai/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/character_x_ai/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ru"></a>

# Персонаж × ИИ — рабочая схема создания изображений с помощью моделей и алгоритмов искусственного интеллекта

Главный репозиторий серии исследовательских статей из двух треков, 12 частей. v1.0 (2026-12-01): сайты 12 частей, учебные блокноты и черновик готовы, иллюстрации добавляются по порядку.

| Трек | Репозиторий | Подзаголовок |
|---|---|---|
| Часть классификации | `character_x_ai_classify` | Глаз, который различает — собираем, размечаем, проверяем |
| Часть генерации | `character_x_ai_generate` | Рука, которая рисует — сжимаем, восстанавливаем, рисуем |

- Общее руководство: `docs/COMMON_GUIDE.md`
- Общие детали: создаются в этой серии в `shared/`. `shared/ref_07/` — справочная копия из «Лаборатории: сначала нарисовать структуру 07» (сохранена без изменений).
- Порядок чтения: классификация 0 → генерация 0 → классификация 1 → генерация 1 → … → классификация 5 → генерация 5

Текст · Ahn Sangsun (генеральный директор M-Robo)

## Язык

Эту серию можно читать в корейском оригинале и в 6 переводах.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующую языковую версию. Если вы открыли адрес перевода, он открывается как есть.
- Чтобы сразу открыть нужный язык, добавьте в конец адреса что-то вроде `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/character_x_ai/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/character_x_ai/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/character_x_ai/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/character_x_ai/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/character_x_ai/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/character_x_ai/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/character_x_ai/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="vi"></a>

# Nhân vật × AI — Quy trình tạo hình ảnh bằng thuật toán mô hình AI

Kho lưu trữ trang đầu của loạt bài giải thích phòng nghiên cứu gồm 12 bài thuộc hai nhánh. v1.0 (2026-12-01): hoàn thành 12 bài trên trang, sổ tay thực hành và sổ luyện tập; hình ảnh đang được bổ sung dần.

| Nhánh | Kho lưu trữ | Phụ đề |
|---|---|---|
| Phần phân loại | `character_x_ai_classify` | Đôi mắt phân loại — Thu thập, phân loại, kiểm tra |
| Phần sinh ảnh | `character_x_ai_generate` | Bàn tay vẽ — Thu nhỏ, phục hồi, vẽ |

- Hướng dẫn chung: `docs/COMMON_GUIDE.md`
- Bộ phận chung: được làm mới trong loạt bài này tại `shared/`. `shared/ref_07/` là bản sao tham chiếu lấy từ "Phòng nghiên cứu vẽ cấu trúc trước 07" (giữ nguyên, không sửa).
- Thứ tự đọc: Phân loại 0 → Sinh ảnh 0 → Phân loại 1 → Sinh ảnh 1 → … → Phân loại 5 → Sinh ảnh 5

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo)

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 chọn ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/character_x_ai/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/character_x_ai/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/character_x_ai/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/character_x_ai/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/character_x_ai/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/character_x_ai/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/character_x_ai/index.vi.html) |
<!-- /i18n:langtable -->
