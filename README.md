# Resurspack
Resurs

## TwixRPG-Full для Minecraft Java 1.21.11

[Общий ZIP](TwixRPG-Full.zip) содержит RPGPlugin, DonateShop и навигацию Байера. Обновите [RPGPlugin.jar](https://github.com/brawlstarsrui999-tech/RPGPlugin/blob/cutegpt/RPGPlugin.jar) для 30 новых иконок меню. Для синхронизации моделей из соседнего репозитория RPGPlugin выполните `python3 art/update_rpg.py`. [Пример иконок](Buyer-preview.png).

Для нижней панели нужен обновлённый [BuyerPlugin.jar](https://github.com/brawlstarsrui999-tech/BaerPlugin/blob/cutegpt/BuyerPlugin.jar). При остановленном сервере замените прежний JAR, сохранив папку данных и Vault. Установите ZIP целиком вместо предыдущего ресурспака. Для автоматической загрузки обновите прямую ссылку и параметр в server.properties.

```properties
resource-pack-sha1=b3cb6ebfcfe46d39a167f53735bd6ace928896db
```

Проверка через /buyer — выбранный раздел отмечен золотом, доступные стрелки бирюзовые. Для пересборки иконок выполните из корня репозитория `python3 art/buyer.py` с Pillow и DejaVu Sans Bold. Скрипт заменяет только assets/buyerplugin и описание в pack.mcmeta, выводит новый SHA-1.

## DonateShop

[Обновлённый DonateShop.jar](https://github.com/brawlstarsrui999-tech/DonateShop/blob/cutegpt/DonateShop.jar) использует 26 [иконок 32×32](DonateShop-preview.png). Для проверки откройте `/donshop`, выберите привилегию, срок или предмет. Модели семи товаров применяются также в инвентаре игрока по метке TwixRPGItems. Сборка через `python3 art/donate.py` требует Pillow и DejaVu Sans Bold. Она обновляет только модели и текстуры магазина в пространстве имён donateshop.
