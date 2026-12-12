<picture>
  <source media="(prefers-color-scheme: dark)" srcset="media/website-dark.svg">
  <img src="media/website-light.svg" alt="Website — каталог и загрузки" width="100%">
</picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="media/logo-dark.svg"><img src="media/logo-light.svg" width="24" height="24" alt=""></picture> Одна страница, с которой понятно, что такое native., какая утилита тебе нужна и где взять её текущую версию.

[Открыть исходник каталога](index.html) · [Публичные загрузки](https://github.com/native-rs#скачать)

## Что есть в каталоге

Установщики Hub и девяти утилит можно скачать напрямую. Рядом с каждым файлом есть ссылка на выпуск и контрольную сумму SHA-256. Утилиты без общедоступного установщика перечислены отдельно. Светлая и тёмная темы следуют настройкам системы.

## Локальная проверка

Открой `index.html` в браузере. Внешних зависимостей у страницы нет. Сайт не публикуется при отправке изменений.

Перед обновлением версий сверь имена EXE с активами публичного выпуска GitHub. Обнови номер и ссылку в `index.html`. В CI браузер проверяет мобильную и широкую вёрстку, локальные изображения, клавиатуру и обе темы. Снимки доступны в файлах сборки.

Токены и графика взяты из [design](https://github.com/native-rs/design/tree/66d97a7ee96edb3d6a9ca19291fab5dbb8063e68). Атрибуция приведена в [NOTICE](media/NOTICE.md).
