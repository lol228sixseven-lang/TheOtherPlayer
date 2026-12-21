import json
import zipfile
from pathlib import Path

MOD_ID = "otherplayer"
VERSION = "0.1.0"
MINECRAFT = "1.21.11"

ROOT = Path("generated")
OUTPUT = Path("build")

ROOT.mkdir(exist_ok=True)
OUTPUT.mkdir(exist_ok=True)


def write_file(path, content):
    file = ROOT / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(content.strip() + "\n", encoding="utf-8")
    print("Created:", path)


def write_json(path, data):
    write_file(
        path,
        json.dumps(
            data,
            ensure_ascii=False,
            indent=2
        )
    )


def function(name, commands):
    write_file(
        f"data/{MOD_ID}/function/{name}.mcfunction",
        "\n".join(commands)
    )


# ====================================
# FABRIC MOD
# ====================================

write_json("fabric.mod.json", {
    "schemaVersion": 1,
    "id": MOD_ID,
    "version": VERSION,
    "name": "The Other Player",
    "description": "Ты никогда не был один.",
    "authors": [
        "TheOtherPlayer Team"
    ],
    "environment": "*",
    "license": "All-Rights-Reserved",
    "depends": {
        "fabricloader": ">=0.18.0",
        "minecraft": MINECRAFT,
        "fabric-api": "*"
    }
})


# ====================================
# АВТОМАТИЧЕСКИЙ ЗАПУСК
# ====================================

write_json(
    "data/minecraft/tags/function/load.json",
    {
        "replace": False,
        "values": [
            "otherplayer:load"
        ]
    }
)


# ====================================
# ЗАГРУЗКА МОДА
# ====================================

function("load", [
    "scoreboard objectives add op_horror dummy",
    "schedule function otherplayer:check 30s replace"
])


# ====================================
# ПРОВЕРКА НОЧИ
# ====================================

function("check", [
    "schedule function otherplayer:check 30s replace",

    "execute store result score #time op_horror run time query daytime",

    "execute if score #time op_horror matches 13000..23000 as @a[gamemode=!spectator] at @s if dimension minecraft:overworld run function otherplayer:random_event"
])


# ====================================
# СЛУЧАЙНЫЕ СОБЫТИЯ
# ====================================

function("random_event", [
    "execute store result score @s op_horror run random value 1..30",

    "execute if score @s op_horror matches 1 run function otherplayer:events/steps",
    "execute if score @s op_horror matches 2 run function otherplayer:events/breath",
    "execute if score @s op_horror matches 3 run function otherplayer:events/knock",
    "execute if score @s op_horror matches 4 run function otherplayer:events/unknown",
    "execute if score @s op_horror matches 5 run function otherplayer:events/darkness",
    "execute if score @s op_horror matches 6 run function otherplayer:events/eyes",
    "execute if score @s op_horror matches 7 run function otherplayer:events/whisper",
    "execute if score @s op_horror matches 8 run function otherplayer:events/scream",
    "execute if score @s op_horror matches 9 run function otherplayer:events/door",
    "execute if score @s op_horror matches 10 run function otherplayer:events/watching"
])


# ====================================
# СОБЫТИЕ 1: ШАГИ ЗА СПИНОЙ
# ====================================

function("events/steps", [
    "execute rotated ~ 0 run playsound minecraft:block.grass.step ambient @s ^ ^ ^-4 0.8 0.7",

    "execute rotated ~ 0 run playsound minecraft:block.wood.step ambient @s ^1 ^ ^-3 0.6 0.8"
])


# ====================================
# СОБЫТИЕ 2: ДЫХАНИЕ
# ====================================

function("events/breath", [
    "execute rotated ~ 0 run playsound minecraft:entity.warden.breath ambient @s ^ ^1 ^-2 0.5 0.8"
])


# ====================================
# СОБЫТИЕ 3: СТУК
# ====================================

function("events/knock", [
    "execute rotated ~ 0 run playsound minecraft:entity.zombie.attack_wooden_door ambient @s ^ ^ ^-5 0.5 0.7"
])


# ====================================
# СОБЫТИЕ 4: НЕИЗВЕСТНЫЙ ИГРОК
# ====================================

function("events/unknown", [
    'tellraw @s {"text":"Unknown присоединился к игре","color":"yellow"}',

    "playsound minecraft:ambient.cave ambient @s ~ ~ ~ 0.4 0.8"
])


# ====================================
# СОБЫТИЕ 5: ТЕМНОТА
# ====================================

function("events/darkness", [
    "effect give @s minecraft:darkness 5 0 true",

    "playsound minecraft:entity.warden.heartbeat ambient @s ~ ~ ~ 0.6 0.8"
])


# ====================================
# СОБЫТИЕ 6: БЕЛЫЕ ГЛАЗА
# ====================================

function("events/eyes", [
    "title @s times 5 25 15",

    'title @s title {"text":"◉     ◉","color":"white","bold":true}',

    "playsound minecraft:entity.enderman.stare ambient @s ~ ~ ~ 0.4 0.7"
])


# ====================================
# СОБЫТИЕ 7: ШЁПОТ
# ====================================

function("events/whisper", [
    "execute rotated ~ 0 run playsound minecraft:entity.phantom.ambient ambient @s ^2 ^1 ^-3 0.35 0.6",

    'tellraw @s {"text":"<Unknown> ты меня слышишь?","color":"gray"}'
])


# ====================================
# СОБЫТИЕ 8: КРИК
# ====================================

function("events/scream", [
    "execute rotated ~ 0 run playsound minecraft:entity.ghast.scream ambient @s ^ ^3 ^-12 0.45 0.6"
])


# ====================================
# СОБЫТИЕ 9: ДВЕРЬ
# ====================================

function("events/door", [
    "execute rotated ~ 0 run playsound minecraft:block.wooden_door.open ambient @s ^ ^ ^-4 0.7 0.5"
])


# ====================================
# СОБЫТИЕ 10: НАБЛЮДЕНИЕ
# ====================================

function("events/watching", [
    'title @s actionbar {"text":"Кто-то наблюдает за вами...","color":"dark_red"}',

    "playsound minecraft:ambient.cave ambient @s ~ ~ ~ 0.4 0.6"
])


# ====================================
# ТЕСТОВЫЙ СКРИМЕР
# ====================================

function("scare", [
    "effect give @s minecraft:darkness 4 0 true",

    "title @s times 2 25 20",

    'title @s subtitle {"text":"Я УЖЕ ЗДЕСЬ","color":"dark_red","bold":true}',

    'title @s title {"text":"◉     ◉","color":"white","bold":true}',

    "playsound minecraft:entity.enderman.scream ambient @s ~ ~ ~ 0.5 0.7"
])


# ====================================
# ПРОВЕРКА РАБОТЫ
# ====================================

function("test", [
    'tellraw @s {"text":"[THE OTHER PLAYER] Мод работает!","color":"green"}',

    'tellraw @s {"text":"Ты никогда не был один.","color":"dark_red"}',

    "playsound minecraft:ambient.cave ambient @s ~ ~ ~ 0.4 0.7"
])


# ====================================
# СБОРКА JAR
# ====================================
# ====================================
# THE OTHER PLAYER
# ОБНОВЛЕНИЕ 0.2 - НАБЛЮДАТЕЛЬ
# ====================================


# ====================================
# АВТОМАТИЧЕСКАЯ ПРОВЕРКА ВЗГЛЯДА
# ====================================

write_json(
    "data/minecraft/tags/function/tick.json",
    {
        "replace": False,
        "values": [
            "otherplayer:watcher/tick"
        ]
    }
)


# ====================================
# ЗАГРУЗКА СИСТЕМЫ
# ====================================

function("load", [
    "scoreboard objectives add op_horror dummy",
    "scoreboard objectives add op_watcher dummy",
    "scoreboard objectives add op_lifetime dummy",

    "scoreboard players set #timer op_watcher 0",

    "schedule function otherplayer:check 30s replace"
])


# ====================================
# ПРОВЕРКА ПРЯМОГО ВЗГЛЯДА
# ====================================

write_json(
    "data/otherplayer/predicate/looking_at_watcher.json",
    {
        "condition": "minecraft:entity_properties",
        "entity": "this",
        "predicate": {
            "type_specific": {
                "type": "minecraft:player",
                "looking_at": {
                    "type": "minecraft:enderman",
                    "nbt": "{Tags:[\"op_watcher\"]}"
                }
            }
        }
    }
)


# ====================================
# ПРОВЕРКА НОЧИ
# ====================================

write_json(
    "data/otherplayer/predicate/night.json",
    {
        "condition": "minecraft:time_check",
        "value": {
            "min": 13000,
            "max": 23000
        },
        "period": 24000
    }
)


# ====================================
# ГЛАВНЫЙ ЦИКЛ НАБЛЮДАТЕЛЯ
# ====================================

function("watcher/tick", [

    # Таймер появления

    "scoreboard players add #timer op_watcher 1",

    # Попытка появления каждые 60 секунд

    "execute if score #timer op_watcher matches 1200.. run function otherplayer:watcher/check_spawn",

    # Время существования монстра

    "scoreboard players add @e[type=minecraft:enderman,tag=op_watcher] op_lifetime 1",

    # Проверка взгляда игрока

    "execute as @a[gamemode=!spectator] at @s if dimension minecraft:overworld if entity @e[type=minecraft:enderman,tag=op_watcher,distance=..48,limit=1] if predicate otherplayer:looking_at_watcher run function otherplayer:watcher/detected",

    # Удаление через 3 минуты

    "execute as @e[type=minecraft:enderman,tag=op_watcher,scores={op_lifetime=3600..}] at @s run function otherplayer:watcher/remove"
])


# ====================================
# ПРОВЕРКА ПОЯВЛЕНИЯ
# ====================================

function("watcher/check_spawn", [

    "scoreboard players set #timer op_watcher 0",

    # Случайное число от 1 до 100

    "execute store result score #chance op_watcher run random value 1..100",

    # Шанс появления 45 процентов

    "execute in minecraft:overworld if predicate otherplayer:night if score #chance op_watcher matches 1..45 unless entity @e[type=minecraft:enderman,tag=op_watcher] as @a[gamemode=!spectator,sort=random,limit=1] at @s if dimension minecraft:overworld run function otherplayer:watcher/spawn"
])


# ====================================
# ВЫБОР МЕСТА ПОЯВЛЕНИЯ
# ====================================

function("watcher/spawn", [

    "execute store result score #side op_watcher run random value 1..4",

    # Слева позади игрока

    "execute if score #side op_watcher matches 1 rotated ~ 0 positioned ^12 ^ ^-12 run function otherplayer:watcher/place",

    # Справа позади игрока

    "execute if score #side op_watcher matches 2 rotated ~ 0 positioned ^-12 ^ ^-12 run function otherplayer:watcher/place",

    # Далеко слева

    "execute if score #side op_watcher matches 3 rotated ~ 0 positioned ^16 ^ ^-6 run function otherplayer:watcher/place",

    # Далеко справа

    "execute if score #side op_watcher matches 4 rotated ~ 0 positioned ^-16 ^ ^-6 run function otherplayer:watcher/place"
])


# ====================================
# ПОИСК ПОВЕРХНОСТИ
# ====================================

function("watcher/place", [

    "execute positioned over motion_blocking_no_leaves if block ~ ~ ~ minecraft:air if block ~ ~1 ~ minecraft:air if block ~ ~2 ~ minecraft:air unless block ~ ~-1 ~ minecraft:water unless block ~ ~-1 ~ minecraft:lava run function otherplayer:watcher/create"
])


# ====================================
# СОЗДАНИЕ НАБЛЮДАТЕЛЯ
# ====================================

function("watcher/create", [

    'summon minecraft:enderman ~ ~ ~ {Tags:["op_watcher","op_new_watcher"],NoAI:1b,Silent:1b,PersistenceRequired:1b,Invulnerable:1b,CanPickUpLoot:0b}',

    # Поворачивается к игроку

    "execute as @e[type=minecraft:enderman,tag=op_new_watcher,distance=..3,limit=1] at @s run tp @s ~ ~ ~ facing entity @p eyes",

    # Обнуление времени жизни

    "scoreboard players set @e[type=minecraft:enderman,tag=op_new_watcher,distance=..3] op_lifetime 0",

    "tag @e[type=minecraft:enderman,tag=op_new_watcher,distance=..3] remove op_new_watcher"
])


# ====================================
# ИГРОК ЗАМЕТИЛ НАБЛЮДАТЕЛЯ
# ====================================

function("watcher/detected", [

    # Слепота на 5 секунд

    "effect give @s minecraft:blindness 5 0 true",

    # Страшный звук

    "playsound minecraft:entity.enderman.stare ambient @s ~ ~ ~ 0.55 0.65",

    # Сердцебиение

    "playsound minecraft:entity.warden.heartbeat ambient @s ~ ~ ~ 0.65 0.8",

    # Немедленное исчезновение

    "execute as @e[type=minecraft:enderman,tag=op_watcher,distance=..48,sort=nearest,limit=1] at @s run function otherplayer:watcher/remove",

    # Сброс таймера появления

    "scoreboard players set #timer op_watcher 0"
])


# ====================================
# ИСЧЕЗНОВЕНИЕ НАБЛЮДАТЕЛЯ
# ====================================

function("watcher/remove", [

    # Перемещение за пределы мира,
    # чтобы не было видно красной анимации смерти

    "tp @s ~ -200 ~",

    "kill @s"
])


# ====================================
# ТЕСТОВЫЙ ВЫЗОВ НАБЛЮДАТЕЛЯ
# ====================================

function("watcher/test", [

    "execute as @e[type=minecraft:enderman,tag=op_watcher] at @s run function otherplayer:watcher/remove",

    "execute at @s rotated ~ 0 positioned ^5 ^ ^-10 run function otherplayer:watcher/create",

    "scoreboard players set #timer op_watcher 0",

    'tellraw @s {"text":"[TEST] Он уже позади тебя.","color":"dark_red"}'
])


# ====================================
# ПРИНУДИТЕЛЬНОЕ УДАЛЕНИЕ
# ====================================

function("watcher/clear", [

    "execute as @e[type=minecraft:enderman,tag=op_watcher] at @s run function otherplayer:watcher/remove",

    "scoreboard players set #timer op_watcher 0",

    'tellraw @s {"text":"Наблюдатель удалён.","color":"gray"}'
])


# ====================================
# ПРОВЕРКА ПРИСУТСТВИЯ
# ====================================

function("watcher/status", [

    'execute if entity @e[type=minecraft:enderman,tag=op_watcher] run tellraw @s {"text":"ОН ЗДЕСЬ.","color":"dark_red","bold":true}',

    'execute unless entity @e[type=minecraft:enderman,tag=op_watcher] run tellraw @s {"text":"Сейчас ты один...","color":"gray"}'
])

jar_path = OUTPUT / f"TheOtherPlayer-{VERSION}.jar"

with zipfile.ZipFile(
    jar_path,
    "w",
    zipfile.ZIP_DEFLATED
) as jar:

    for file in sorted(ROOT.rglob("*")):

        if file.is_file():

            jar.write(
                file,
                file.relative_to(ROOT).as_posix()
            )

print()
print("================================")
print("THE OTHER PLAYER")
print("BUILD COMPLETE")
print("Minecraft:", MINECRAFT)
print("Version:", VERSION)
print("Output:", jar_path)
print("================================")
