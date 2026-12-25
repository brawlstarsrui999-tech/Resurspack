# Resurspack
Resurs

## TwixRPG-Full для Minecraft Java 1.21.11

[Общий ZIP](TwixRPG-Full.zip) содержит RPGPlugin, DonateShop и навигацию Байера. [Пример иконок](Buyer-preview.png).

Для нижней панели нужен обновлённый [BuyerPlugin.jar](https://github.com/brawlstarsrui999-tech/BaerPlugin/blob/cutegpt/BuyerPlugin.jar). При остановленном сервере замените прежний JAR, сохранив папку данных и Vault. Установите ZIP целиком вместо предыдущего ресурспака. Для автоматической загрузки обновите прямую ссылку и параметр в server.properties.

```properties
resource-pack-sha1=9d09b4c908651bd69615663bf6ad44117c1e04f6
```

Проверка через /buyer — выбранный раздел отмечен золотом, доступные стрелки бирюзовые. Для пересборки иконок выполните из корня репозитория `python3 art/buyer.py` с Pillow и DejaVu Sans Bold. Скрипт заменяет только assets/buyerplugin и описание в pack.mcmeta, выводит новый SHA-1.
