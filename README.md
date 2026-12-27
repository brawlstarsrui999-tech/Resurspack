# Resurspack
Resurs

## TwixRPG-Full для Minecraft Java 1.21.11

[Общий ZIP](TwixRPG-Full.zip) содержит RPGPlugin, DonateShop, навигацию Байера, ресурсы боссов и меню Clan. Обновите [RPGPlugin.jar](https://github.com/brawlstarsrui999-tech/RPGPlugin/blob/cutegpt/RPGPlugin.jar) для 30 новых иконок меню. Для синхронизации моделей из соседнего репозитория RPGPlugin выполните `python3 art/update_rpg.py`. [Пример иконок](Buyer-preview.png).

Для нижней панели нужен обновлённый [BuyerPlugin.jar](https://github.com/brawlstarsrui999-tech/BaerPlugin/blob/cutegpt/BuyerPlugin.jar). При остановленном сервере замените прежний JAR, сохранив папку данных и Vault. Установите ZIP целиком вместо предыдущего ресурспака. Для автоматической загрузки обновите прямую ссылку и параметр в server.properties.

```properties
resource-pack-sha1=fa6149f69f506c868a4771dbb109475c4f1ce92f
```

Проверка через /buyer — выбранный раздел отмечен золотом, доступные стрелки бирюзовые. Для пересборки иконок выполните из корня репозитория `python3 art/buyer.py` с Pillow и DejaVu Sans Bold. Скрипт заменяет только assets/buyerplugin и описание в pack.mcmeta, выводит новый SHA-1.

## DonateShop

[Обновлённый DonateShop.jar](https://github.com/brawlstarsrui999-tech/DonateShop/blob/cutegpt/DonateShop.jar) использует 26 [иконок 32×32](DonateShop-preview.png). Для проверки откройте `/donshop`, выберите привилегию, срок или предмет. Модели семи товаров применяются также в инвентаре игрока по метке TwixRPGItems. Сборка через `python3 art/donate.py` требует Pillow и DejaVu Sans Bold. Она обновляет только модели и текстуры магазина в пространстве имён donateshop.

## Пожиратель душ

[Плагин SoulEater](https://github.com/brawlstarsrui999-tech/Bosses/tree/cutegpt) использует только `assets/souleater/`. Для пересборки запустите `python3 art/souleater.py` с Pillow. Скрипт заменяет файлы босса и проверяет содержимое остальных записей. Обновите [SHA-1](TwixRPG-Full.zip.sha1) после пересборки.

## Страж Эклипса

[Отдельный плагин Eclipse](https://github.com/brawlstarsrui999-tech/Bosses/tree/cutegpt/eclipse) использует 10 моделей и атлас 128×128 в `assets/twixeclipse/`. Пересборка через `python3 art/eclipse.py` с Pillow. Генератор проверяет остальные файлы и пересчитывает SHA-1 архива.

## Махорага

[Плагин и команды](https://github.com/brawlstarsrui999-tech/Bosses/tree/cutegpt/mahoraga). В assets/twixmaho находятся 28 частей, теневые варианты, две модели ритуала и шесть звуков. Для пересборки нужны Python, Pillow, NumPy и FFmpeg с libvorbis. Запустите `python3 art/mahoraga.py` и обновите SHA-1 в server.properties.

## Глубинный Ужас

[DeepHorror для Paper 1.21.11](https://github.com/brawlstarsrui999-tech/Bosses/tree/cutegpt/deep) использует отдельный каталог `assets/twixdeep/` с атласом 256×256, 12 моделями и тремя пространственными звуками. Ресурсы остальных плагинов сохранены. Генератор и тест совместимости находятся в каталоге deep репозитория Bosses.

## ClanPlugin 1.2.0

![16 иконок клана](Clan-preview.png)

[Версия плагина с поддержкой иконок](https://github.com/brawlstarsrui999-tech/ClanPlugin/tree/codex/clan-menu-1.2). Выберите один архив под версию клиента.

| Minecraft Java | Ресурспак | SHA-1 |
| --- | --- | --- |
| 1.21.11 | [Общий TwixRPG-Full.zip](TwixRPG-Full.zip) с моделями `clan:*` | [Контрольная сумма](TwixRPG-Full.zip.sha1) |
| 1.21.1 | [Только Clan](Clan-1.21.1.zip), формат 34, CustomModelData 78101–78116 | [Контрольная сумма](Clan-1.21.1.zip.sha1) |

В 1.21.1 пак переопределяет модели 16 базовых предметов. Если другой пак меняет те же файлы, объедините их правила overrides. В 1.21.11 все новые файлы лежат внутри `assets/clan/`.

Сохраните исходные PNG 16×16 в [clan](clan). Для пересборки выполните `python3 art/clan.py ../ClanPlugin` из корня Resurspack. Скрипт берёт имена и номера из ClanIcon.java, проверяет совпадение с PNG, обновляет оба ZIP, проверяет сохранность остальных файлов и пересчитывает SHA-1. Для server.properties берите первое поле из соответствующего файла .sha1.
