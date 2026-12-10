import time as _time
import threading as _threading
import sys as _sys
from pathlib import Path





#!/usr/bin/env python3


# -*- coding: utf-8 -*-


import os, sys, io, re, time, json, math, uuid, socket, ssl, struct, shutil, random, ctypes, base64, hashlib, zipfile, traceback, subprocess, threading, urllib.parse, urllib.request


import msvcrt, winreg, winsound, requests, urllib3


from ctypes import wintypes


from urllib.parse import parse_qs, unquote, urlparse


from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


from concurrent.futures import ThreadPoolExecutor, as_completed





urllib3.disable_warnings()


os.chdir(os.path.dirname(os.path.abspath(__file__)))


os.system("")


SEARCH_QUERIES_EN = [


    "vless reality subscription", "vless trojan free", "hysteria2 tuic vless free",


    "shadowsocks vless nodes", "xray singbox config", "v2ray free subscription",


    "clash meta vless", "vless grpc ws reality", "free proxy vless trojan",


    "v2rayng free nodes", "nekobox vless reality", "hysteria2 subscription",


    "tuic v5 free nodes", "shadowsocks 2022 free", "xray reality configs",


    "sing-box outbound vless", "vless xtls-rprx-vision", "free v2ray sub link",


    "clash verge vless", "trojan gfw free nodes", "vless cdn cloudflare",


    "xray json subscription", "v2ray collector vless", "proxy aggregator vless",


    "subconverter vless trojan"


]


SEARCH_QUERIES_RU = [


    "vless ru", "vless reality ru", "whitelist vless",


    "vless обход рф", "бесплатный впн vless", "vless подписка",


    "белые списки vless", "vless reality обход", "vless для россии",


    "обход блокировок vless", "vless sni yandex vk", "бесплатные ключи vless",


    "v2rayn подписка рф", "hysteria2 обход рф", "sing-box конфиг рф"


]


PINNED_REPOS_RU = [


    "kort0881/vpn-vless-configs-russia",


    "FLAT447/v2ray-lists",


    "histeenn/VLESS-PO-BRIBI",


    "jsxta/whitelist-russia"


]


WHITELIST_SNI = (


    "yandex.ru", "ya.ru", "yandex.net", "yastatic.net", "vk.com", "vk.ru", "userapi.com", "vkuservideo.net",


    "mail.ru", "imgsmail.ru", "ok.ru", "dzen.ru", "gosuslugi.ru", "sberbank.ru", "tbank.ru", "ozon.ru",


    "wildberries.ru", "wb.ru", "avito.ru", "kinopoisk.ru", "rutube.ru", "2gis.ru", "mts.ru", "megafon.ru", "beeline.ru", "tele2.ru", "rt.ru"


)


BLOCKED_COUNTRIES = ("RU",)


TCP_WORKERS = 360


SPEED_URL = "https://cloudflare.com"


IPIFY_URL = "https://icanhazip.com"


TIMEOUT = 6.5





GH_HOST = "https://" + "github.com"


GH = "https://api.github.com"


RAW = "https://githubusercontent.com"


JSDELIVR = "https://" + "cdn.jsdelivr.net/gh"


STATICALLY = "https://" + "cdn.statically.io/gh"


TG_WEB = "https://" + "t.me/s/"





DEFAULT_TG = ["vless_free", "v2ray_configs_pool", "FreeV2rayVPN", "v2rayng_vpn_free", "Outline_Vpn_Free", "v2ray_free_conf", "PrivateVPNs", "vless_vmess"]


WEB_NODES = [


    ("kort0881", "vpn-vless-configs-russia", "main", "subscribed/vless.txt"),


    ("FLAT447", "v2ray-lists", "main", "vless.txt"),


    ("jsxta", "whitelist-russia", "main", "whitelist.txt"),


    ("rtwo2", "FastNodes", "main", "All_Configs_Sub.txt"),


    ("AmirrezaFarnamTaheri", "HUNTX", "main", "All_Configs_Sub.txt"),


    ("peasoft", "NoMoreWalls", "master", "list_raw.txt"),


    ("Pawdroid", "Free-servers", "main", "sub"),


    ("mfuu", "v2ray", "master", "v2ray"),


    ("aiboboxx", "v2rayfree", "main", "v2"),


    ("freefq", "free", "master", "v2"),


    ("Mahdi0024", "ProxyCollector", "master", "sub/proxies.txt"),


    ("ermaozi", "get_subscribe", "main", "subscribe/v2ray.txt")


]


DEFAULT_WEB = [f"{GH_HOST}/{o}/{r}/blob/{b}/{p}" for o, r, b, p in WEB_NODES]


RU_BYPASS_DOMAINS = [".ru", ".xn--p1ai", ".su", "yandex.ru", "ya.ru", "vk.com", "vk.ru", "mail.ru", "gosuslugi.ru", "sberbank.ru", "tbank.ru", "ozon.ru", "wildberries.ru", "avito.ru", "kinopoisk.ru"]


CUSTOM_FILE, BL_FILE, CFG_FILE, FAV_FILE, CACHE_FILE, STATS_FILE, LOG_FILE = "custom_sources.txt", "netpulse_blacklist.json", "netpulse_config.json", "favorites.txt", "alive_cache.json", "sources_stats.json", "netpulse_vpn.log"


CFG = {"lang": "RU", "color": "\033[38;2;157;78;221m", "cname": "#9D4EDD", "countries": set(), "proto": "", "src": 0, "gh_lang": 0, "wl_mode": 0, "use_px": False, "px_port": 10809, "sub_port": 18080, "tun": False, "failover": True, "blacklist": True, "geoip": True, "strict_ip": True, "tls_frag": False, "proc_mode": 0, "proc_list": "", "autostart": False, "start_tray": False, "auto_conn_cc": "", "auto_scan_min": 0, "speed": True, "mode": 3, "repos": 40, "batch_cap": 5000, "limit": 150, "min_speed": 0.0, "max_ping": 0, "font": 1, "tstyle": 1, "winfont": "Consolas", "compact": False, "overlay": False, "grad": 1, "bstyle": 1, "music": False, "music_vol": 60, "music_track": 1, "music_file": "", "music_dir": "", "music_shuffle": True, "ov_style": 1, "ov_pos": 1, "ov_alpha": 100, "user_presets": {}, "token": "", "bg": 6, "target": 1, "xray": "", "singbox": "", "dev_mode": False}

_LIVENESS_PATH = Path(__file__).resolve().parent / "netpulse_liveness.json"

def _load_liveness():
    try:
        if _LIVENESS_PATH.exists():
            import json
            data = json.loads(_LIVENESS_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
    except Exception:
        pass
    return {}

def _save_liveness(db_live):
    try:
        import json
        _LIVENESS_PATH.write_text(json.dumps(db_live, ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception:
        pass

def _update_node_liveness(uri, ok):
    if not uri:
        return
    try:
        import time
        db_live = _load_liveness()
        ent = db_live.setdefault(uri, {"ok": 0, "fail": 0, "last_ok": 0})
        if ok:
            ent["ok"] = int(ent.get("ok", 0)) + 1
            ent["last_ok"] = int(time.time())
        else:
            ent["fail"] = int(ent.get("fail", 0)) + 1
        _save_liveness(db_live)
    except Exception:
        pass



TARGETS = {1: ("https://icanhazip.com", "Basic HTTPS / Базовый IP"), 2: ("https://youtube.com", "YouTube / Google"), 3: ("https://discord.com", "Discord / OpenAI"), 4: ("https://steamcommunity.com", "Steam Store & Community")}


def is_admin():


    try: return bool(ctypes.windll.shell32.IsUserAnAdmin())


    except Exception: return False





def load_cfg():


    if os.path.exists(CFG_FILE):


        try:


            with open(CFG_FILE, "r", encoding="utf-8") as f: data = json.load(f)


            if isinstance(data.get("proto"), int):


                data["proto"] = {1: "vless", 2: "trojan", 3: "ss", 4: "hy2+tuic"}.get(data["proto"], "")


            CFG.update(data)


            CFG["countries"] = set(data.get("countries", list()))


        except Exception: pass


    if not os.path.exists(CUSTOM_FILE):


        try:


            with open(CUSTOM_FILE, "w", encoding="utf-8") as f:


                f.write("# Добавьте сюда свои Telegram-каналы (без @), репозитории (автор/репа) или прямые ссылки\n")


        except Exception: pass





def save_cfg():


    try:


        out = dict(CFG)


        out["countries"] = list(CFG["countries"])


        with open(CFG_FILE, "w", encoding="utf-8") as f: json.dump(out, f, ensure_ascii=False, indent=2)


    except Exception: pass





def get_px():


    if not CFG.get("use_px", False): return None


    p = CFG.get("px_port", 10809)


    try:


        with socket.create_connection(("127.0.0.1", p), timeout=0.08):


            return {"http": f"http://127.0.0.1:{p}", "https": f"http://127.0.0.1:{p}"}


    except Exception: return None





def load_bl():


    if os.path.exists(BL_FILE):


        try:


            with open(BL_FILE, "r", encoding="utf-8") as f: data = json.load(f)


            now = time.time()


            return {k: v for k, v in data.items() if v > now}


        except Exception: pass


    return {}





def save_bl(bl):


    try:


        with open(BL_FILE, "w", encoding="utf-8") as f: json.dump(bl, f, ensure_ascii=False, indent=2)


    except Exception: pass





def load_cache():


    if os.path.exists(CACHE_FILE):


        try:


            with open(CACHE_FILE, "r", encoding="utf-8") as f: data = json.load(f)


            if isinstance(data, dict) and data.get("nodes"): return data


        except Exception: pass


    return {"nodes": list(), "offset": 0, "ts": 0}





def save_cache(nodes, offset=0):


    try:


        with open(CACHE_FILE, "w", encoding="utf-8") as f: json.dump({"nodes": nodes, "offset": offset, "ts": time.time()}, f)


    except Exception: pass





def load_src_db():


    db = {}


    if os.path.exists(STATS_FILE):


        try:


            with open(STATS_FILE, "r", encoding="utf-8") as f: db = json.load(f)


        except Exception: db = {}


    for r in PINNED_REPOS_RU:


        k = f"gh:{r}"


        if k not in db: db[k] = {"collected": 0, "working": 0, "prio": True}


    return db





def save_src_db(db):


    try:


        with open(STATS_FILE, "w", encoding="utf-8") as f: json.dump(db, f, ensure_ascii=False, indent=2)


    except Exception: pass





def find_cores():


    x_ok, s_ok = os.path.exists(CFG.get("xray", "")), os.path.exists(CFG.get("singbox", ""))


    if x_ok and s_ok: return CFG["xray"], CFG["singbox"]


    for root in [os.getcwd(), os.path.join(os.getcwd(), "cores"), r"C:\vpns", r"C:\Program Files", os.path.expanduser("~")]:


        if not os.path.exists(root): continue


        for dp, dirs, fn in os.walk(root):


            if not x_ok and "xray.exe" in fn: CFG["xray"] = os.path.join(dp, "xray.exe"); x_ok = True


            if not s_ok and "sing-box.exe" in fn: CFG["singbox"] = os.path.join(dp, "sing-box.exe"); s_ok = True


            if x_ok and s_ok: break


            if dp.count(os.sep) - root.count(os.sep) >= 3: dirs[:] = []


    save_cfg()


    return CFG.get("xray", ""), CFG.get("singbox", "")





def get_hdr():


    h = {"Accept": "application/vnd.github.v3+json", "User-Agent": "NetPulse/1.6.8"}


    if CFG.get("token"): h["Authorization"] = f"Bearer {CFG['token']}"


    return h





def download_cores(force=False):


    c, core_dir = CFG["color"], os.path.abspath("cores")


    os.makedirs(core_dir, exist_ok=True)


    x_bin, s_bin = find_cores()


    tasks = list()


    if force or not x_bin or not os.path.exists(x_bin): tasks.append(("Xray-core", "XTLS/Xray-core", "windows-64.zip", "xray.exe", "xray"))


    if force or not s_bin or not os.path.exists(s_bin): tasks.append(("sing-box", "SagerNet/sing-box", "windows-amd64", "sing-box.exe", "singbox"))


    if not tasks: print(f"{c}[+] Оба ядра уже установлены!{RST}"); return True


    for title, repo, kw, exe_name, cfg_key in tasks:


        print(f"\n{c}[*] Загрузка {title} ({repo})...{RST}")


        try:


            r = requests.get(f"{GH}/repos/{repo}/releases/latest", headers=get_hdr(), proxies=get_px(), timeout=60)


            r.raise_for_status()


            dl_url = ""
            for a in r.json().get("assets", list()):
                name = a.get("name", "").lower()
                if name.endswith(".zip") and re.search(kw.lower(), name):
                    dl_url = a.get("browser_download_url", "")
                    break


            if not dl_url: continue


            t_dl = time.time()


            with requests.get(dl_url, proxies=get_px(), stream=True, timeout=(10, 60)) as z_res:


                z_res.raise_for_status()


                tot = int(z_res.headers.get("content-length", 0))


                buf, cur = io.BytesIO(), 0


                for ch in z_res.iter_content(65536):


                    if ch:


                        buf.write(ch); cur += len(ch)


                        if tot > 0: draw_bar(cur, tot, f"| {cur // 1048576} MB", t_dl)


            with zipfile.ZipFile(buf) as zf:


                for member in zf.namelist():


                    if member.lower().endswith(exe_name):


                        dst = os.path.join(core_dir, exe_name)


                        with zf.open(member) as src_f, open(dst, "wb") as out_f: out_f.write(src_f.read())


                        CFG[cfg_key] = dst; save_cfg(); print(f"{c}[+] {title} установлен: {dst}{RST}"); break


        except Exception as e: print(f"\033[91m[!] Ошибка {title}: {e}\033[0m")


    x_ok, _ = find_cores()


    return bool(x_ok and os.path.exists(x_ok))


load_cfg()


find_cores()


COLORS = {


    "1": ("\033[92m", "Green / Изумрудный"), "2": ("\033[96m", "Cyan / Неоновый"),


    "3": ("\033[95m", "Purple / Киберпанк"), "4": ("\033[93m", "Amber / Янтарный"),


    "5": ("\033[97m", "White / Белый"), "6": ("\033[91m", "Red / Красный"),


    "7": ("\033[38;5;39m", "Ice Blue / Ледяной синий"), "8": ("\033[38;5;48m", "Mint / Мятный"),


    "9": ("\033[38;5;208m", "Orange / Оранжевый"), "10": ("\033[38;5;198m", "Hot Pink / Неоновый розовый"),


    "11": ("\033[38;2;138;43;226m", "Violet / Ультрафиолет"), "12": ("\033[38;2;255;215;0m", "Gold / Золотой"),


    "13": ("\033[38;2;0;255;170m", "Aqua / Аквамарин"), "14": ("\033[38;2;255;80;80m", "Coral / Коралловый")


}


BANNERS = {


    1: ("Block 3D", [


        "  ███╗   ██╗███████╗████████╗██████╗ ██╗   ██╗██╗     ███████╗███████╗",


        "  ████╗  ██║██╔════╝╚══██╔══╝██╔══██╗██║   ██║██║     ██╔════╝██╔════╝",


        "  ██╔██╗ ██║█████╗     ██║   ██████╔╝██║   ██║██║     ███████╗█████╗  ",


        "  ██║╚██╗██║██╔══╝     ██║   ██╔═══╝ ██║   ██║██║     ╚════██║██╔══╝  ",


        "  ██║ ╚████║███████╗   ██║   ██║     ╚██████╔╝███████╗███████║███████╗",


        "  ╚═╝  ╚═══╝╚══════╝   ╚═╝   ╚═╝      ╚═════╝ ╚══════╝╚══════╝╚══════╝"


    ]),


    2: ("Cyber Slant", [


        "     _   __ ______ ______ ____   __  __ __    _____  ______",


        "    / | / // ____//_  __// __ \\ / / / // /   / ___/ / ____/",


        "   /  |/ // __/    / /  / /_/ // / / // /    \\__ \\ / __/   ",


        "  / /|  // /___   / /  / ____// /_/ // /___ ___/ // /___   ",


        " /_/ |_//_____/  /_/  /_/     \\____//_____//____//_____/   ",


        "                                                           "


    ]),


    3: ("Double Neon", [


        "  ╔═╗ ╔═╗╔════╗╔══════╗╔═════╗ ╔═╗ ╔═╗╔═╗     ╔═════╗╔════╗",


        "  ║ ╚╗║ ║║ ╔══╝╚═╗  ╔═╝║ ╔═╗ ║ ║ ║ ║ ║║ ║     ║ ╔═══╝║ ╔══╝",


        "  ║  ╚╝ ║║ ╚══╗  ║  ║  ║ ╚═╝ ║ ║ ║ ║ ║║ ║     ║ ╚═══╗║ ╚══╗",


        "  ║ ╔╗  ║║ ╔══╝  ║  ║  ║ ╔═══╝ ║ ║ ║ ║║ ║     ╚═══╗ ║║ ╔══╝",


        "  ║ ║╚╗ ║║ ╚══╗  ║  ║  ║ ║     ║ ╚═╝ ║║ ╚════╗╔═══╝ ║║ ╚══╗",


        "  ╚═╝ ╚═╝╚════╝  ╚══╝  ╚═╝     ╚═════╝╚══════╝╚═════╝╚════╝"


    ]),


    4: ("Cyber Blade", [


        "  /|  / / //   / / /__  ___/ //   ) ) //   / / / /     //   ) ) //   / /",


        " //| / / //____      / /    //___/ / //   / / / /     ((       //____   ",


        "// |/ / / ____      / /    / ____ / //   / / / /        \\\\    / ____    ",


        "//  / / //         / /    //       //   / / / /           ) ) //        ",


        "//  / / //____/ / / /    //       ((___/ / / /____/ / ((___/ / //____/ / ",


        "                                                                         "


    ]),


    5: ("Heavy Block", [


        "  █▄  █ ████ ▀▀█▀▀ █▀▀▄ █  █ █    ▄▀▀▀ ████",


        "  █ █ █ █▄▄    █   █▄▄▀ █  █ █    ▀▀▀█ █▄▄ ",


        "  █  ▀█ █▄▄▄   █   █    ▀▄▄▀ █▄▄▄ ▄▄▄▀ █▄▄▄",


        "  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━",


        "        [ NETPULSE MULTI-TOOL V3.2 ]    ",


        "                                           "


    ])


}


COUNTRIES_INFO = [("DE", "Германия / Germany"), ("NL", "Нидерланды / Netherlands"), ("ES", "Испания / Spain"), ("FI", "Финляндия / Finland"), ("SE", "Швеция / Sweden"), ("PL", "Польша / Poland"), ("GB", "Британия / UK"), ("US", "США / USA"), ("TR", "Турция / Turkey"), ("KZ", "Казахстан / Kazakhstan"), ("AE", "ОАЭ / UAE"), ("SG", "Сингапур / Singapore"), ("JP", "Япония / Japan")]


import warnings


warnings.filterwarnings("ignore", message=r".*Tcl interpreter is leaked.*", category=RuntimeWarning)


RST, DIM = "\033[0m", "\033[2m"





TXT = {


    "RU": {"sub": "Интернет-мультитул (VPN / Музыка / Утилиты) V3.2", "auth": "Авторы: Gemini & voron", "m1": "1. Запустить поиск / Допроверить кэш", "m2": "2. Проверить буфер обмена (Clipboard Scan)", "m3": "3. Менеджер серверов (VPN / TUN / Трафик-лог)", "m4": "4. Рейтинг репозиториев и Приоритет скана", "m5": "5. Защита от белых списков (CDN + RU-SNI)", "m6": "6. Источники / Язык баз / Карантин", "m7": "7. Прокси v2rayN для парсинга", "m8": "8. Страны и Протокол поиска (без RU)", "m9": "9. GeoIP / Strict Anti-DPI (Смена IP)", "m10": "10. Цель проверки (Сайт)", "m11": "11. Замер скорости / Нагрузка на ЦП", "m12": "12. Лимиты / Мин.Скорость / Макс.Пинг", "m13": "13. Кастомизация (Цвет, Фон и Шрифт)", "m14": "14. Язык / Ярлык / Ядра / Токен / Порт", "m15": "15. Авто-проверка по расписанию (Таймер)", "m0": "0. Выход  |  [W] Свернуть в системный трей", "ask": "Выберите пункт меню > ", "all": "ВСЕ (без RU)", "on": "ВКЛ", "off": "ВЫКЛ", "unit": "узл/с", "wl_m": {0: "АВТО (CDN)", 1: "Приоритет RU-SNI", 2: "Строго RU-SNI"}, "srcs": {0: "ВСЕ (GH+TG+Web)", 1: "Только GH", 2: "Только TG+Web", 3: "GH+Web"}, "gh_l": {0: "RU+EN", 1: "Только RU", 2: "Только EN"}, "bgs": {1: "Пульс", 2: "Матрица", 3: "Поток", 4: "Звезды", 5: "Радар", 6: "ДНК", 7: "Дождь", 8: "Волны", 9: "Искры", 10: "Сканер", 0: "Выкл"}, "modes": {1: "2x20", 2: "4x25", 3: "6x25"}, "s1": "[1/5] Сбор источников (GitHub / CDN / TG / Web)...", "s2": "[2/5] Скачивание и парсинг", "s3": "[3/5] Умный фильтр и TCP-отсев", "s4": "[4/5] Турбо-проверка (Ctrl+C = Стоп)", "s5": "[5/5] Замер скорости скачивания", "done": "Готово! Рабочих серверов:", "url": "Подписки:", "back": "Нажмите Enter для возврата в меню...", "bat_ok": "[+] Ярлык NETPULSE.bat создан на Рабочем столе!", "no_xray": "[!] Ядра не найдены! Скачать автоматически с GitHub? (Y/N) > "},


    "EN": {"sub": "Internet Multi-Tool & VPN Manager V3.2", "auth": "Authors: Gemini & voron", "m1": "1. Start Scan / Resume TCP Cache", "m2": "2. Clipboard Scan (Paste & Test)", "m3": "3. Server Manager (VPN / TUN / Traffic Log)", "m4": "4. Repo Leaderboard & Scan Priority", "m5": "5. Whitelist Shield (CDN + RU-SNI)", "m6": "6. Sources / Repo Lang / Quarantine", "m7": "7. v2rayN Proxy for Scraping", "m8": "8. Countries & Protocol (No RU)", "m9": "9. GeoIP / Strict Anti-DPI (IP Check)", "m10": "10. Validation Target Site", "m11": "11. Speed Test / CPU Load Mode", "m12": "12. Repos / [4/5] Cap / Limit", "m13": "13. Customization (RGB Color & 10 BGs)", "m14": "14. Lang / Shortcut / Cores / Token / Port", "m15": "15. Scheduled Auto-Scan (Timer)", "m0": "0. Exit  |  [W] Minimize to System Tray", "ask": "Select option > ", "all": "ALL (No RU)", "on": "ON", "off": "OFF", "unit": "nodes/s", "wl_m": {0: "AUTO (CDN)", 1: "Priority RU-SNI", 2: "Strict RU-SNI"}, "srcs": {0: "ALL (GH+TG+Web)", 1: "GH Only", 2: "TG+Web Only", 3: "GH+Web"}, "gh_l": {0: "RU+EN", 1: "RU Only", 2: "EN Only"}, "bgs": {1: "Pulse", 2: "Matrix", 3: "Stream", 4: "Stars", 5: "Radar", 6: "DNA", 7: "Rain", 8: "Sine", 9: "Sparks", 10: "Laser", 0: "Off"}, "modes": {1: "2x20", 2: "4x25", 3: "6x25"}, "s1": "[1/5] Collecting sources (GitHub / CDN / TG / Web)...", "s2": "[2/5] Downloading & parsing", "s3": "[3/5] Smart filter & TCP check", "s4": "[4/5] Turbo batch check (Ctrl+C = Stop)", "s5": "[5/5] Measuring download speed", "done": "Done! Working servers:", "url": "Subscriptions:", "back": "Press Enter to return to menu...", "bat_ok": "[+] Shortcut NETPULSE.bat created on Desktop!", "no_xray": "[!] Cores not found! Download automatically from GitHub? (Y/N) > "}


}





SUB_MAP, SRC_STATS, CHECKED, FOUND_COUNT, STOP_EVENT, LOCK, PROC_FLAGS = {}, {}, 0, 0, threading.Event(), threading.Lock(), 0


ACTIVE_PROC, ACTIVE_NAME, ACTIVE_URI, TUN_CFG_PATH, REAL_HOME_IP = None, "", "", "", ""


ACTIVE_START, ACTIVE_IP, ACTIVE_CC, FAILOVER_CNT = 0.0, "", "", 0


VPN_LOG, LOG_LOCK = list(), threading.Lock()


NEXT_AUTO_SCAN, SCAN_BUSY, TRAY_HIDDEN = 0.0, False, False


RU_EN_MAP = str.maketrans("ёйцукенгшщзхъфывапролджэячсмитьбюЁЙЦУКЕНГШЩЗХЪФЫВАПРОЛДЖЭЯЧСМИТЬБЮ", "`qwertyuiop[]asdfghjkl;'zxcvbnm,.~QWERTYUIOP{}ASDFGHJKL:\"ZXCVBNM<>")


def ru2en(txt):
    if txt is None:
        return ""
    return str(txt).translate(RU_EN_MAP)





first = lambda s, d="": next(iter(s), d) if s else d


tr = lambda k: TXT[CFG["lang"]][k]





def add_log(msg):


    ts = time.strftime("%H:%M:%S")


    line = f"[{ts}] {msg}"


    with LOG_LOCK:


        VPN_LOG.append(line)


        if len(VPN_LOG) > 60: VPN_LOG.pop(0)


        try:


            with open(LOG_FILE, "a", encoding="utf-8") as f: f.write(line + "\n")


        except Exception: pass






def load_failed_nodes():
    if os.path.exists(FAILED_NODES_FILE):
        try:
            with open(FAILED_NODES_FILE, "r", encoding="utf-8") as f:
                return set(json.load(f))
        except: pass
    return set()

def save_failed_nodes(nodes):
    try:
        with open(FAILED_NODES_FILE, "w", encoding="utf-8") as f:
            json.dump(list(nodes), f)
    except: pass

def load_favs():


    if os.path.exists(FAV_FILE):


        try:


            with open(FAV_FILE, "r", encoding="utf-8") as f: return [ln.strip() for ln in f if ln.strip()]


        except Exception: pass


    return list()





def save_favs(favs):


    try:


        with open(FAV_FILE, "w", encoding="utf-8") as f: f.write("\n".join(favs))


    except Exception: pass





def draw_bar(cur, tot, extra="", t0=None):


    if tot <= 0 or TRAY_HIDDEN: return


    ratio = min(1.0, max(0.0, cur / tot))


    pct = ratio * 100.0


    width = 28


    blocks = " ▏▎▍▌▋▊▉█"


    exact = ratio * width


    full = int(exact)


    rem = int((exact - full) * 8)


    if full >= width: bar = "█" * width


    else:


        tip = blocks[rem] if rem > 0 else "▸"


        bar = ("█" * full) + tip + (f"{DIM}━{RST}{CFG['color']}" * (width - full - 1))


    tm = f" {time.time() - t0:.1f}s" if t0 else ""


    sys.stdout.write(f"\r\033[K  {CFG['color']}┫{bar}┣ {pct:5.1f}% ({cur}/{tot}){tm} {extra}{RST}")


    sys.stdout.flush()


    if cur >= tot: print()


def b64_dec(s):


    s = unquote(s.strip()).replace("-", "+").replace("_", "/")


    return base64.b64decode(s + "=" * (-len(s) % 4)).decode("utf-8", errors="ignore")





def parse_ss(uri):


    try:


        body = first(uri.split("#"), uri)[5:]


        body = first(body.split("?"), body)


        if "@" not in body: body = b64_dec(body)


        if "@" not in body: return None


        cred, hp = body.rsplit("@", 1)


        if ":" not in cred: cred = b64_dec(cred)


        if ":" not in cred or ":" not in hp: return None


        m, pwd = cred.split(":", 1)


        h, pt = hp.rsplit(":", 1)


        return h.strip("[]"), int(pt), m.strip(), pwd


    except Exception: return None





def make_gh_mirrors(o, n, b, p):


    return [f"{RAW}/{o}/{n}/{b}/{p}", f"{JSDELIVR}/{o}/{n}@{b}/{p}", f"{GH_HOST}/{o}/{n}/blob/{b}/{p}"]





def get_files(repo):


    o, n, b = repo.get("owner", {}).get("login"), repo.get("name"), repo.get("default_branch") or "main"


    tag, urls = f"gh:{o}/{n}", list()


    try:


        r = requests.get(f"{GH}/repos/{o}/{n}/git/trees/{b}", params={"recursive": "1"}, headers=get_hdr(), proxies=get_px(), timeout=3.5)


        if r.status_code == 200:


            for i in r.json().get("tree", list()):


                p = i.get("path", "")


                if i.get("type") == "blob" and (p.endswith((".txt", ".list", ".sub", ".conf", ".yaml", ".yml")) or "." not in p.split("/").pop()):


                    if not any(x in p.lower() for x in ("readme", "license", ".git")):


                        urls.append((tag, make_gh_mirrors(o, n, b, p)))


            if urls: return urls


    except Exception: pass


    try:


        hr = requests.get(f"{GH_HOST}/{o}/{n}", headers={"User-Agent": "Mozilla/5.0"}, proxies=get_px(), timeout=6)


        if hr.status_code == 200:


            br_m = re.search(r'"defaultBranch":"([^"]+)"', hr.text)


            if br_m: b = br_m.group(1)


            seen_p, dirs = set(), list()


            for p, ctype in re.findall(r'"path":"([^"]+)","contentType":"(file|directory)"', hr.text):


                if ctype == "directory" and len(dirs) < 8:


                    dirs.append(p)


                elif ctype == "file" and p not in seen_p:


                    seen_p.add(p)


                    if p.endswith((".txt", ".list", ".sub", ".conf", ".yaml", ".yml")) or "." not in p.split("/").pop():


                        if not any(x in p.lower() for x in ("readme", "license", ".git", "contributing", "security")):


                            urls.append((tag, make_gh_mirrors(o, n, b, p)))


            for d in dirs:


                try:


                    dr = requests.get(f"{GH_HOST}/{o}/{n}/tree/{b}/{d}", headers={"User-Agent": "Mozilla/5.0"}, proxies=get_px(), timeout=5)


                    if dr.status_code == 200:


                        for p, ctype in re.findall(r'"path":"([^"]+)","contentType":"file"', dr.text):


                            if p not in seen_p:


                                seen_p.add(p)


                                if p.endswith((".txt", ".list", ".sub", ".conf", ".yaml", ".yml")) or "." not in p.split("/").pop():


                                    urls.append((tag, make_gh_mirrors(o, n, b, p)))


                except Exception: pass


    except Exception: pass


    return urls





def get_tg_and_web(bl):


    items, src_mode = list(), CFG.get("src", 0)


    channels = list(DEFAULT_TG) if src_mode in (0, 2) else list()


    web_urls = list(DEFAULT_WEB) if src_mode in (0, 2, 3) else list()


    if os.path.exists(CUSTOM_FILE):


        try:


            with open(CUSTOM_FILE, "r", encoding="utf-8") as f:


                for ln in f:


                    s = ln.strip()


                    if not s or s.startswith("#"): continue


                    if s.startswith(("http://", "https://")):


                        if src_mode in (0, 2, 3): web_urls.append(s)


                    elif "/" in s and not s.startswith("@"): pass


                    elif src_mode in (0, 2): channels.append(s.lstrip("@"))


        except Exception: pass


    for u in dict.fromkeys(web_urls):


        if not CFG.get("blacklist", True) or u not in bl: items.append((u, [u]))


    for ch in dict.fromkeys(channels):


        tag = f"tg:{ch}"


        if not CFG.get("blacklist", True) or tag not in bl: items.append((tag, [f"{TG_WEB}{ch}"]))


    return items





def parse_text(txt):


    m_raw = re.search(r'"rawLines":\[(.*?)\]', txt, flags=re.DOTALL)


    if m_raw:


        joined = "\n".join(re.findall(r'"((?:[^"\\]|\\.)*)"', m_raw.group(1)))


        try: txt = joined.encode("utf-8").decode("unicode_escape")


        except Exception: txt = joined


    clean = re.sub(r'<[^>]+>', '\n', txt)


    pat = re.compile(r'(?:vless|trojan|ss|hy2|hysteria2|tuic)://[^\s"\'<>\\]+')


    m = pat.findall(clean)


    if not m:


        stripped = "".join(clean.split())


        if len(stripped) >= 40 and re.fullmatch(r'[A-Za-z0-9+/=_-]+', stripped):


            try: m.extend(pat.findall(b64_dec(stripped)))


            except Exception: pass


        if not m:


            for b64_chunk in re.findall(r'[A-Za-z0-9+/=_-]{60,}', clean):


                try: m.extend(pat.findall(b64_dec(b64_chunk)))


                except Exception: pass


    return m





def tcp_ping_node(uri, tout=2.5):
    try:
        clean = first(uri.split("#"), uri)
        _, host, port = get_hp(clean)
        if not host or not port:
            return None
        pt = int(port)
        if pt <= 0 or pt > 65535:
            return None
        import socket
        t0 = time.perf_counter()
        with socket.create_connection((host.strip("[]"), pt), timeout=max(0.3, float(tout))):
            pass
        return max(1, int((time.perf_counter() - t0) * 1000))
    except Exception:
        return None


def _replace_tag_ms(cfg_uri, new_ms):
    if "#" not in cfg_uri:
        return cfg_uri
    head, tag = cfg_uri.split("#", 1)
    new_tag = re.sub(r"(_)\d+ms(?=(?:_|$))", rf"\g<1>{int(new_ms)}ms", tag)
    return f"{head}#{new_tag}"


def get_hp(uri):


    clean = first(uri.split("#"), uri)


    sc = first(clean.split("://"), "").lower()


    if sc == "hysteria2": sc = "hy2"


    if sc == "ss":


        res = parse_ss(clean)


        if not res: return sc, None, None


        h, pt, _, _ = res


        return sc, h, pt


    p = urlparse(clean)


    return sc, p.hostname, int(p.port) if p.port else None





def is_whitelist_sni(uri):


    try:


        clean = first(uri.split("#"), uri)


        q = parse_qs(urlparse(clean).query)


        for target in (first(q.get("sni"), "").lower().strip(), first(q.get("host"), "").lower().strip()):


            if target and any(target == d or target.endswith("." + d) for d in WHITELIST_SNI): return True


    except Exception: pass


    return False





def parse_proto_set(val):


    if isinstance(val, int): return {1: {"vless"}, 2: {"trojan"}, 3: {"ss"}, 4: {"hy2", "tuic"}}.get(val, set())


    if not val: return set()


    res = set()


    for tok in re.split(r'[,+\s/|]+', str(val).lower().strip()):


        if tok in ("vless", "trojan", "ss", "hy2", "tuic"): res.add(tok)


        elif tok == "hysteria2": res.add("hy2")


        elif tok == "shadowsocks": res.add("ss")


    return res





def smart_prefilter(raw_list):


    uniq, subnets = {}, {}


    bad_hosts = ("127.0.0.1", "0.0.0.0", "localhost", "example.com", "://cloudflare.com")


    allowed_protos = parse_proto_set(CFG.get("proto", ""))


    wl_mode = CFG.get("wl_mode", 0)


    known_bases = {first(ln.strip().split("#"), ln.strip()) for ln in open("best_configs.txt", encoding="utf-8") if ln.strip()} if os.path.exists("best_configs.txt") else set()


    for src, uri in raw_list:


        try:


            if first(uri.split("#"), uri) in known_bases: continue


            sc, h, pt = get_hp(uri)


            if not h or not pt or not (1 <= pt <= 65535) or h.lower() in bad_hosts: continue


            if allowed_protos and sc not in allowed_protos: continue


            if sc == "vless" and "security=none" in uri.lower(): continue


            if wl_mode == 2 and not is_whitelist_sni(uri): continue


            key = f"{sc}:{h}:{pt}"


            if key in uniq: continue


            parts = h.split(".")


            if len(parts) == 4 and all(x.isdigit() for x in parts):


                sub24 = ".".join(parts[:3])


                if subnets.get(sub24, 0) >= 16: continue


                subnets[sub24] = subnets.get(sub24, 0) + 1


            uniq[key] = (src, uri)


        except Exception: continue


    return list(uniq.values())





def tcp_ok(item):
    src, uri = item
    try:
        sc, h, pt = get_hp(uri)
        if not h or not pt:
            return None
        if sc in ("hy2", "tuic"):
            return (src, uri)
        with socket.create_connection((h.strip("[]"), int(pt)), timeout=0.75):
            return (src, uri)
    except Exception:
        return None
VALID_SS_METHODS = {"aes-128-gcm", "aes-256-gcm", "chacha20-ietf-poly1305", "chacha20-poly1305", "2022-blake3-aes-128-gcm", "2022-blake3-aes-256-gcm", "2022-blake3-chacha20-poly1305", "none", "plain"}





def is_valid_uuid(val):


    try: uuid.UUID(str(val).strip()); return True


    except Exception: return False





def is_valid_reality(pbk, sid):


    if not pbk or not (42 <= len(pbk) <= 44): return False


    try:


        if len(base64.urlsafe_b64decode(pbk + "=" * (-len(pbk) % 4))) != 32: return False


    except Exception: return False


    if sid and (len(sid) > 16 or len(sid) % 2 != 0 or not re.fullmatch(r'[0-9a-fA-F]+', sid)): return False


    return True





def build_out(uri, tag="proxy"):


    try:


        uri = first(uri.split("#"), uri)


        sc = first(uri.split("://"), "").lower()


        if sc == "ss":


            res = parse_ss(uri)


            if not res: return None


            h, pt, m, pwd = res


            if m.lower() not in VALID_SS_METHODS or not pwd: return None


            return {"tag": tag, "protocol": "shadowsocks", "settings": {"servers": list(({"address": h, "port": pt, "method": m.lower(), "password": pwd},))}}


        p, q = urlparse(uri), parse_qs(urlparse(uri).query)


        if not p.hostname or not p.port: return None


        net = first(q.get("type"), "tcp")


        if net not in ("tcp", "ws", "grpc", "xhttp", "splithttp", "httpupgrade"): return None


        if sc == "vless":


            if not is_valid_uuid(p.username): return None


            sec = first(q.get("security"), "none")


            if sec not in ("tls", "reality"): return None


            flow = first(q.get("flow"), "")


            if flow and flow not in ("xtls-rprx-vision", "xtls-rprx-vision-udp443"): flow = ""


            out = {"tag": tag, "protocol": "vless", "settings": {"vnext": list(({"address": p.hostname, "port": int(p.port), "users": list(({"id": str(p.username).strip(), "encryption": "none", "flow": flow},))},))}, "streamSettings": {"network": net, "security": sec}}


        elif sc == "trojan":


            if not p.username: return None


            sec = first(q.get("security"), "tls")


            if sec not in ("tls", "reality"): return None


            out = {"tag": tag, "protocol": "trojan", "settings": {"servers": list(({"address": p.hostname, "port": int(p.port), "password": unquote(p.username)},))}, "streamSettings": {"network": net, "security": sec}}


        else: return None


        if sec == "reality":


            pbk, sid, sni = first(q.get("pbk"), "").strip(), first(q.get("sid"), "").strip(), first(q.get("sni"), "").strip()


            if not sni or not is_valid_reality(pbk, sid): return None


            out["streamSettings"]["realitySettings"] = {"serverName": sni, "fingerprint": first(q.get("fp"), "chrome") or "chrome", "publicKey": pbk, "password": pbk, "shortId": sid, "spiderX": unquote(first(q.get("spx"), "/"))}


        elif sec == "tls":


            out["streamSettings"]["tlsSettings"] = {"serverName": first(q.get("sni"), p.hostname), "allowInsecure": first(q.get("allowInsecure"), "0") in ("1", "true")}


        if net == "ws": out["streamSettings"]["wsSettings"] = {"path": unquote(first(q.get("path"), "/")), "headers": {"Host": first(q.get("host"), p.hostname)}}


        elif net == "grpc": out["streamSettings"]["grpcSettings"] = {"serviceName": first(q.get("serviceName"), "")}


        return out


    except Exception: return None





def build_sb_out(uri, tag="proxy"):


    try:


        uri = first(uri.split("#"), uri)


        sc = first(uri.split("://"), "").lower()


        if sc == "hysteria2": sc = "hy2"


        if sc == "ss":


            res = parse_ss(uri)


            if not res: return None


            h, pt, m, pwd = res


            if m.lower() not in VALID_SS_METHODS or not pwd: return None


            return {"type": "shadowsocks", "tag": tag, "server": h, "server_port": pt, "method": m.lower(), "password": pwd}


        p, q = urlparse(uri), parse_qs(urlparse(uri).query)


        if not p.hostname or not p.port: return None


        if sc == "hy2":


            tls = {"enabled": True, "server_name": first(q.get("sni"), p.hostname), "insecure": first(q.get("insecure"), "0") in ("1", "true")}


            out = {"type": "hysteria2", "tag": tag, "server": p.hostname, "server_port": int(p.port), "password": unquote(p.username or ""), "tls": tls}


            if q.get("obfs"): out["obfs"] = {"type": first(q.get("obfs"), ""), "password": first(q.get("obfs-password"), "")}


            return out


        if sc == "tuic":


            if not is_valid_uuid(p.username): return None


            tls = {"enabled": True, "server_name": first(q.get("sni"), p.hostname), "insecure": first(q.get("allow_insecure"), "0") in ("1", "true"), "alpn": ["h3"]}


            return {"type": "tuic", "tag": tag, "server": p.hostname, "server_port": int(p.port), "uuid": str(p.username).strip(), "password": unquote(p.password or ""), "congestion_control": first(q.get("congestion_control"), "bbr"), "tls": tls}


        net = first(q.get("type"), "tcp")


        if net not in ("tcp", "ws", "grpc", "httpupgrade"): return None


        if sc == "vless":


            if not is_valid_uuid(p.username): return None


            sec = first(q.get("security"), "none")


            if sec not in ("tls", "reality"): return None


            out = {"type": "vless", "tag": tag, "server": p.hostname, "server_port": int(p.port), "uuid": str(p.username).strip(), "flow": first(q.get("flow"), "")}


        elif sc == "trojan":


            if not p.username: return None


            sec = first(q.get("security"), "tls")


            out = {"type": "trojan", "tag": tag, "server": p.hostname, "server_port": int(p.port), "password": unquote(p.username)}


        else: return None


        if sec in ("tls", "reality"):


            tls = {"enabled": True, "server_name": first(q.get("sni"), p.hostname)}


            if sec == "reality":


                pbk, sid, sni = first(q.get("pbk"), "").strip(), first(q.get("sid"), "").strip(), first(q.get("sni"), "").strip()


                if not sni or not is_valid_reality(pbk, sid): return None


                tls["utls"] = {"enabled": True, "fingerprint": first(q.get("fp"), "chrome") or "chrome"}


                tls["reality"] = {"enabled": True, "public_key": pbk, "short_id": sid}


            out["tls"] = tls


        if net == "ws": out["transport"] = {"type": "ws", "path": unquote(first(q.get("path"), "/")), "headers": {"Host": first(q.get("host"), p.hostname)}}


        elif net == "grpc": out["transport"] = {"type": "grpc", "service_name": first(q.get("serviceName"), "")}


        return out


    except Exception: return None


def build_clash_proxy(uri, name):


    uri = first(uri.split("#"), uri)


    sc = first(uri.split("://"), "").lower()


    if sc == "hysteria2": sc = "hy2"


    if sc == "ss":


        res = parse_ss(uri)


        if not res: return None


        h, pt, m, pwd = res


        return {"name": name, "type": "ss", "server": h, "port": pt, "cipher": m, "password": pwd, "udp": True}


    p, q = urlparse(uri), parse_qs(urlparse(uri).query)


    if sc == "hy2":


        px = {"name": name, "type": "hysteria2", "server": p.hostname, "port": int(p.port), "password": unquote(p.username or ""), "sni": first(q.get("sni"), p.hostname), "skip-cert-verify": first(q.get("insecure"), "0") in ("1", "true")}


        if q.get("obfs"): px["obfs"] = first(q.get("obfs"), ""); px["obfs-password"] = first(q.get("obfs-password"), "")


        return px


    if sc == "tuic":


        return {"name": name, "type": "tuic", "server": p.hostname, "port": int(p.port), "uuid": p.username, "password": unquote(p.password or ""), "sni": first(q.get("sni"), p.hostname), "congestion-controller": first(q.get("congestion_control"), "bbr"), "alpn": ["h3"]}


    net = first(q.get("type"), "tcp")


    if sc == "vless":


        sec = first(q.get("security"), "none")


        if sec == "none": return None


        px = {"name": name, "type": "vless", "server": p.hostname, "port": int(p.port), "uuid": p.username, "network": net, "tls": True, "udp": True, "servername": first(q.get("sni"), p.hostname)}


        if q.get("flow"): px["flow"] = first(q.get("flow"), "")


        if sec == "reality": px["client-fingerprint"], px["reality-opts"] = first(q.get("fp"), "chrome"), {"public-key": first(q.get("pbk"), ""), "short-id": first(q.get("sid"), "")}


    elif sc == "trojan":


        px = {"name": name, "type": "trojan", "server": p.hostname, "port": int(p.port), "password": unquote(p.username or ""), "network": net, "udp": True, "sni": first(q.get("sni"), p.hostname)}


    else: return None


    if net == "ws": px["ws-opts"] = {"path": unquote(first(q.get("path"), "/")), "headers": {"Host": first(q.get("host"), p.hostname)}}


    elif net == "grpc": px["grpc-opts"] = {"grpc-service-name": first(q.get("serviceName"), "")}


    return px





def build_clash_sub(uris):


    proxies, names = list(), list()


    for i, u in enumerate(uris, 1):


        nm = f"{i:02d}_{u.split('#').pop() if '#' in u else 'NODE'}"


        px = build_clash_proxy(u, nm)


        if px: proxies.append(px); names.append(nm)


    if not proxies: return ""


    return json.dumps({"mixed-port": 7890, "allow-lan": False, "mode": "rule", "log-level": "info", "proxies": proxies, "proxy-groups": [{"name": "NETPULSE-SELECT", "type": "select", "proxies": ["AUTO-BEST"] + names}, {"name": "AUTO-BEST", "type": "url-test", "proxies": names, "url": "http://gstatic.com", "interval": 300}], "rules": ["DOMAIN-SUFFIX,ru,DIRECT", "DOMAIN-SUFFIX,xn--p1ai,DIRECT", "IP-CIDR,127.0.0.0/8,DIRECT,no-resolve", "IP-CIDR,10.0.0.0/8,DIRECT,no-resolve", "IP-CIDR,192.168.0.0/16,DIRECT,no-resolve", "MATCH,NETPULSE-SELECT"]}, ensure_ascii=False, indent=2)





def build_sb_sub(uris):


    outs, tags = list(), list()


    for i, u in enumerate(uris, 1):


        tg = f"{i:02d}_{u.split('#').pop() if '#' in u else 'NODE'}"


        o = build_sb_out(u, tg)


        if o: outs.append(o); tags.append(tg)


    if not outs: return ""


    return json.dumps({"log": {"level": "info"}, "dns": {"servers": [{"tag": "remote", "type": "https", "server": "1.1.1.1", "detour": "proxy"}, {"tag": "local", "type": "local"}], "rules": [{"domain_suffix": RU_BYPASS_DOMAINS, "server": "local"}]}, "inbounds": [{"type": "mixed", "tag": "mixed-in", "listen": "127.0.0.1", "listen_port": 2080}], "outbounds": [{"type": "selector", "tag": "proxy", "outbounds": ["auto"] + tags}, {"type": "urltest", "tag": "auto", "outbounds": tags, "url": "http://gstatic.com", "interval": "5m"}] + outs + [{"type": "direct", "tag": "direct"}], "route": {"rules": [{"action": "sniff"}, {"protocol": "dns", "action": "hijack-dns"}, {"domain_suffix": RU_BYPASS_DOMAINS, "outbound": "direct"}, {"ip_is_private": True, "outbound": "direct"}] + ([{"process_name": [x.strip() for x in CFG.get("proc_list", "").split(",") if x.strip()], "outbound": "proxy" if CFG.get("proc_mode", 0) == 1 else "direct"}] if CFG.get("proc_mode", 0) in (1, 2) and CFG.get("proc_list", "").strip() else list()), "final": "direct" if (CFG.get("proc_mode", 0) == 1 and CFG.get("proc_list", "").strip()) else "proxy", "auto_detect_interface": True, "default_domain_resolver": "local"}}, ensure_ascii=False, indent=2)





GEO_CACHE, GEO_LOCK = {}, threading.Lock()


def wait_port(port, tries=35):


    for _ in range(tries):


        try:


            with socket.create_connection(("127.0.0.1", port), timeout=0.05): return True


        except Exception: time.sleep(0.02)


    return False





def get_free_ports(n):


    socks, ports = list(), list()


    for _ in range(n):


        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM); s.bind(("127.0.0.1", 0))


        _, pt = s.getsockname()


        ports.append(pt); socks.append(s)


    for s in socks: s.close()


    return ports





def _norm_cc(raw_code):


    code = str(raw_code or "").strip().upper()


    if code == "UK":


        code = "GB"


    if len(code) == 2 and code.isalpha():


        return code


    return ""





def lookup_ip_cc(ip, px=None):


    ip = str(ip or "").strip()


    if not ip:


        return "UN"


    with GEO_LOCK:


        cached = GEO_CACHE.get(ip)


        if cached and cached != "UN":


            return cached


    sess = requests.Session()


    sess.trust_env = False


    proxies_chain = (px,) if px is not None else (None,)


    endpoints = [


        (f"http://ip-api.com/json/{ip}?fields=countryCode", "countryCode"),


        (f"https://country.is/{ip}", "country"),


        (f"https://ipwho.is/{ip}", "country_code"),


        (f"https://ipinfo.io/{ip}/country", None),


    ]


    for prx in proxies_chain:


        for url, key in endpoints:


            try:


                r = sess.get(url, proxies=prx, timeout=2.0)


                if r.status_code == 200:


                    raw = r.json().get(key, "") if key else r.text


                    code = _norm_cc(raw)


                    if code:


                        with GEO_LOCK:


                            GEO_CACHE[ip] = code


                        return code


            except Exception:


                pass


    return "UN"






IP_TYPE_CACHE, IP_TYPE_LOCK = {}, threading.Lock()
_DC_HINTS = (
    "datacenter", "data center", "hosting", "host", "cloud", "server", "vps",
    "dedicated", "colocation", "hetzner", "ovh", "digitalocean", "amazon",
    "aws", "google cloud", "microsoft azure", "vultr", "linode", "contabo",
    "choopa", "m247", "scaleway", "leaseweb", "cogent", "psychz", "rackspace",
    "oracle cloud", "alibaba cloud", "tencent cloud", "ionos", "kamatera"
)

def classify_ip_type(ip: str, px=None) -> str:
    ip_s = (ip or "").strip()
    if not ip_s or ("." not in ip_s and ":" not in ip_s):
        return "UNK"
    with IP_TYPE_LOCK:
        if ip_s in IP_TYPE_CACHE:
            return IP_TYPE_CACHE[ip_s]
    kind = "UNK"
    sess = requests.Session()
    sess.trust_env = False
    for url, keys in (
        (f"http://ip-api.com/json/{ip_s}", ("isp", "org", "as")),
        (f"https://ipwho.is/{ip_s}", ("org", "isp")),
    ):
        try:
            r = sess.get(url, proxies=px, headers={"User-Agent": "curl/8.0"}, timeout=3.0)
            if r.status_code == 200:
                data = r.json()
                blob = " ".join(str(data.get(k) or "") for k in keys).lower().strip()
                if blob:
                    kind = "DC" if any(h in blob for h in _DC_HINTS) else "RES"
                    break
        except Exception:
            continue
    with IP_TYPE_LOCK:
        IP_TYPE_CACHE[ip_s] = kind
    return kind

def fetch_trace_info(px=None, tout=TIMEOUT, need_cc=True):


    sess = requests.Session()


    sess.trust_env = False


    trace_sources = [


        ("http://ip-api.com/json", "query", "countryCode"),


        ("https://country.is/", "ip", "country"),


        ("https://ipwho.is/", "ip", "country_code"),


        ("https://ifconfig.co/json", "ip", "country_iso"),


    ]


    for url, ip_k, cc_k in trace_sources:


        try:


            t0 = time.time()


            res = sess.get(url, proxies=px, headers={"User-Agent": "curl/8.0"}, timeout=min(tout, 3.5))


            ms = int((time.time() - t0) * 1000)


            if res.status_code == 200:


                data = res.json()


                ip = str(data.get(ip_k, "")).strip()


                cc = _norm_cc(data.get(cc_k, ""))


                if ip and ("." in ip or ":" in ip):


                    if cc:


                        with GEO_LOCK:


                            GEO_CACHE[ip] = cc


                        return cc, ip, ms


                    resolved = lookup_ip_cc(ip, px) if need_cc else "OK"


                    return resolved, ip, ms


        except Exception:


            continue


    return "UN", "", None





def probe_local_port(port, speed_mode=False, cc_mode=False):


    try:


        px = {"http": f"http://127.0.0.1:{port}", "https": f"http://127.0.0.1:{port}"}


        if cc_mode: cc, _, _ = fetch_trace_info(px, TIMEOUT, True); return cc


        sess = requests.Session(); sess.trust_env = False; t0 = time.time()


        if not speed_mode:
            fast_to = min(max(float(TIMEOUT), 0.5), 3.0)
            try:
                t_fast = time.time()
                r_fast = sess.get("https://www.gstatic.com/generate_204", proxies=px, timeout=fast_to)
                if r_fast.status_code in (200, 204):
                    return max(1, int((time.time() - t_fast) * 1000))
            except Exception:
                pass
            t_fb = time.time()
            res = sess.get(first(TARGETS.get(CFG.get("target", 1), ("https://icanhazip.com", "")), "https://icanhazip.com"), proxies=px, timeout=TIMEOUT)
            return max(1, int((time.time() - t_fb) * 1000)) if res.status_code in (200, 204) else None

        dl = 0


        _sp_to = min(max(float(TIMEOUT) * 2.0, 4.0), 8.0)
        with sess.get(SPEED_URL, proxies=px, stream=True, timeout=(min(3.5, _sp_to), _sp_to)) as r:


            for ch in r.iter_content(65536):


                dl += len(ch)


                if dl >= 1572864 or (time.time() - t0) > 4.0: break


        return round((dl * 8) / (max(time.time() - t0, 0.01) * 1000000), 1)


    except Exception: return "UN" if cc_mode else (0.0 if speed_mode else None)





def run_single_test(uri, speed_mode=False, cc_mode=False):


    proc, tmp_cfg = None, ""


    try:


        clean_uri = first(uri.split("#"), uri); sc, _, _ = get_hp(clean_uri); port = first(get_free_ports(1), 0)


        if sc in ("hy2", "tuic"):


            sb_bin, out = CFG.get("singbox", ""), build_sb_out(clean_uri, "proxy")


            if not sb_bin or not os.path.exists(sb_bin) or not out: return "UN" if cc_mode else None


            tmp_cfg = os.path.abspath(f"tmp_sb_{port}.json")


            with open(tmp_cfg, "w", encoding="utf-8") as f: json.dump({"log": {"level": "panic"}, "inbounds": [{"type": "http", "listen": "127.0.0.1", "listen_port": port}], "outbounds": [out]}, f)


            proc = subprocess.Popen([sb_bin, "run", "-c", tmp_cfg], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=PROC_FLAGS)


        else:


            out = build_out(clean_uri, "proxy")


            if not out: return "UN" if cc_mode else None


            xr_bin = CFG.get("xray", ""); (None if (xr_bin and os.path.exists(xr_bin)) else (_ for _ in ()).throw(RuntimeError("xray missing"))); proc = subprocess.Popen([xr_bin, "run", "-c", "stdin:"], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=PROC_FLAGS)


            proc.stdin.write(json.dumps({"log": {"loglevel": "none"}, "dns": {"servers": ["localhost"]}, "inbounds": [{"port": port, "listen": "127.0.0.1", "protocol": "http", "sniffing": {"enabled": True, "destOverride": ["http", "tls"]}}], "outbounds": [out]}).encode("utf-8")); proc.stdin.close()


        if not wait_port(port): return "UN" if cc_mode else (0.0 if speed_mode else None)


        return probe_local_port(port, speed_mode, cc_mode)


    except Exception: return "UN" if cc_mode else (0.0 if speed_mode else None)


    finally:


        if proc:


            try: proc.kill()


            except Exception: pass


        if tmp_cfg and os.path.exists(tmp_cfg):


            try: os.remove(tmp_cfg)


            except Exception: pass


def deep_test_node(uri):


    proc, tmp_cfg = None, ""


    try:


        clean_uri = first(uri.split("#"), uri); sc, _, _ = get_hp(clean_uri); port = first(get_free_ports(1), 0)


        if sc in ("hy2", "tuic"):


            sb_bin, out = CFG.get("singbox", ""), build_sb_out(clean_uri, "proxy")


            if not sb_bin or not os.path.exists(sb_bin) or not out: return None


            tmp_cfg = os.path.abspath(f"tmp_deep_{port}.json")


            with open(tmp_cfg, "w", encoding="utf-8") as f: json.dump({"log": {"level": "panic"}, "inbounds": [{"type": "http", "listen": "127.0.0.1", "listen_port": port}], "outbounds": [out]}, f)


            proc = subprocess.Popen([sb_bin, "run", "-c", tmp_cfg], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=PROC_FLAGS)


        else:


            out = build_out(clean_uri, "proxy")


            if not out: return None


            xr_bin = CFG.get("xray", ""); (None if (xr_bin and os.path.exists(xr_bin)) else (_ for _ in ()).throw(RuntimeError("xray missing"))); proc = subprocess.Popen([xr_bin, "run", "-c", "stdin:"], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=PROC_FLAGS)


            proc.stdin.write(json.dumps({"log": {"loglevel": "none"}, "dns": {"servers": ["localhost"]}, "inbounds": [{"port": port, "listen": "127.0.0.1", "protocol": "http", "sniffing": {"enabled": True, "destOverride": ["http", "tls"]}}], "outbounds": [out]}).encode("utf-8")); proc.stdin.close()


        if not wait_port(port, 45): return None


        px = {"http": f"http://127.0.0.1:{port}", "https": f"http://127.0.0.1:{port}"}


        sess = requests.Session(); sess.trust_env = False


        pings = list()


        for _ in range(3):


            try:


                t0 = time.time()


                r = sess.get("https://gstatic.com", proxies=px, timeout=3.5)


                if r.status_code in (200, 204): pings.append(int((time.time() - t0) * 1000))


            except Exception: pass


        if not pings: return None


        avg_ms = sum(pings) // len(pings)


        jitter = max(pings) - min(pings)


        yt_ok, ai_ok = False, False


        try: yt_ok = sess.get("https://youtube.com", proxies=px, timeout=4.5).status_code == 200


        except Exception: pass


        try: ai_ok = sess.get("https://chatgpt.com", proxies=px, timeout=4.5).status_code in (200, 403)


        except Exception: pass


        st_ok = False


        try: st_ok = sess.get("https://steamcommunity.com", proxies=px, timeout=4.5).status_code == 200


        except Exception: pass


        return {"ok": len(pings), "avg": avg_ms, "jitter": jitter, "yt": yt_ok, "ai": ai_ok, "st": st_ok}


    except Exception: return None


    finally:


        if proc:


            try: proc.kill()


            except Exception: pass


        if tmp_cfg and os.path.exists(tmp_cfg):


            try: os.remove(tmp_cfg)


            except Exception: pass





def run_batch_group(items, is_sb=False):


    if not items: return list()


    ports = get_free_ports(len(items)); inbs, outs, rules, valid_map = list(), list(), list(), list()


    for idx, ((src, uri), pt) in enumerate(zip(items, ports)):


        tg = f"p_{idx}"; out = build_sb_out(uri, tg) if is_sb else build_out(uri, tg)


        if not out: continue


        if is_sb: inbs.append({"type": "http", "tag": f"in_{idx}", "listen": "127.0.0.1", "listen_port": pt}); rules.append({"inbound": [f"in_{idx}"], "outbound": tg})


        else: inbs.append({"tag": f"in_{idx}", "port": pt, "listen": "127.0.0.1", "protocol": "http", "sniffing": {"enabled": True, "destOverride": ["http", "tls"]}}); rules.append({"type": "field", "inboundTag": [f"in_{idx}"], "outboundTag": tg})


        outs.append(out); valid_map.append((src, uri, pt))


    if not valid_map: return list()


    proc, tmp_cfg, found_batch = None, "", list()


    try:


        _, _, first_pt = first(valid_map); _, _, last_pt = valid_map[-1]


        if is_sb:


            sb_bin = CFG.get("singbox", "")


            if not sb_bin or not os.path.exists(sb_bin): return list()


            tmp_cfg = os.path.abspath(f"tmp_batch_{first_pt}.json")


            with open(tmp_cfg, "w", encoding="utf-8") as f: json.dump({"log": {"level": "panic"}, "inbounds": inbs, "outbounds": outs, "route": {"rules": rules}}, f)


            proc = subprocess.Popen([sb_bin, "run", "-c", tmp_cfg], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=PROC_FLAGS)


        else:


            proc = subprocess.Popen([CFG.get("xray", ""), "run", "-c", "stdin:"], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=PROC_FLAGS)


            proc.stdin.write(json.dumps({"log": {"loglevel": "none"}, "dns": {"servers": ["localhost"]}, "inbounds": inbs, "outbounds": outs, "routing": {"domainStrategy": "AsIs", "rules": rules}}).encode("utf-8")); proc.stdin.close()


        if not wait_port(last_pt, 50):
            try:
                if proc and proc.poll() is None:
                    proc.kill()
            except Exception:
                pass
            return list()


        def test_slot(slot):


            if STOP_EVENT.is_set(): return None


            src, uri, pt = slot; strict, need_geo = CFG.get("strict_ip", True) and bool(REAL_HOME_IP), bool(CFG["countries"]) or CFG.get("geoip", True); need_trace, cc = need_geo or strict, "FAST"


            if False and need_trace and CFG.get("target", 1) == 1:


                tr_cc, tr_ip, ms = fetch_trace_info({"http": f"http://127.0.0.1:{pt}", "https": f"http://127.0.0.1:{pt}"}, TIMEOUT, need_geo)


                if ms is None or (strict and (not tr_ip or tr_ip == REAL_HOME_IP)) or tr_cc in BLOCKED_COUNTRIES or (CFG["countries"] and tr_cc not in CFG["countries"]): return None


                if need_geo: cc = tr_cc


            else:


                ms = 1 if probe_local_port(pt, False, False) is not None else None


                if ms is None: return None


                if need_trace:


                    _px_slot = {"http": f"http://127.0.0.1:{pt}", "https": f"http://127.0.0.1:{pt}"}
                    tr_cc, tr_ip, _ = fetch_trace_info(_px_slot, TIMEOUT, need_geo)


                    if (strict and (not tr_ip or tr_ip == REAL_HOME_IP)) or tr_cc in BLOCKED_COUNTRIES or (CFG["countries"] and tr_cc not in CFG["countries"]): return None


                    if need_geo: cc = tr_cc
                    if tr_ip and "classify_ip_type" in globals():
                        try:
                            _k = classify_ip_type(tr_ip, _px_slot)
                            if _k in ("DC", "RES") and f"_{cc}_{_k}" not in uri:
                                cc = f"{cc}_{_k}"
                        except Exception:
                            pass


            max_p = CFG.get("max_ping", 0)


            if max_p > 0 and ms > max_p: return None


            sc, _, _ = get_hp(uri)


            return (src, ms, cc, f"{first(uri.split('#'), uri)}#{sc.upper()}_{cc}{'_WL' if is_whitelist_sni(uri) else ''}_{ms}ms")


        slot_to = max(float(TIMEOUT) + 2.5, 6.0)


        _ex_slots = ThreadPoolExecutor(max_workers=min(len(valid_map), 24))
        try:
            s_futs = [_ex_slots.submit(test_slot, slot) for slot in valid_map]
            _slot_deadline = time.time() + max(float(slot_to) * 1.5 + 2.0, 8.0)
            for sf in s_futs:
                if STOP_EVENT.is_set() or time.time() > _slot_deadline:
                    break
                _rem = max(0.05, min(float(slot_to), _slot_deadline - time.time()))
                try:
                    res = sf.result(timeout=_rem)
                    if res:
                        found_batch.append(res)
                except Exception:
                    pass
        finally:
            try:
                _ex_slots.shutdown(wait=False, cancel_futures=True)
            except TypeError:
                _ex_slots.shutdown(wait=False)
    except Exception: pass


    finally:


        if proc:


            try: proc.kill()


            except Exception: pass


        if tmp_cfg and os.path.exists(tmp_cfg):


            try: os.remove(tmp_cfg)


            except Exception: pass


    return found_batch





class GUID(ctypes.Structure):


    _fields_ = [("Data1", wintypes.DWORD), ("Data2", wintypes.WORD), ("Data3", wintypes.WORD), ("Data4", wintypes.BYTE * 8)]





class NOTIFYICONDATAW(ctypes.Structure):


    _fields_ = [


        ("cbSize", wintypes.DWORD), ("hWnd", wintypes.HWND), ("uID", wintypes.UINT),


        ("uFlags", wintypes.UINT), ("uCallbackMessage", wintypes.UINT), ("hIcon", wintypes.HICON),


        ("szTip", wintypes.WCHAR * 128), ("dwState", wintypes.DWORD), ("dwStateMask", wintypes.DWORD),


        ("szInfo", wintypes.WCHAR * 256), ("uTimeout", wintypes.UINT), ("szInfoTitle", wintypes.WCHAR * 64),


        ("dwInfoFlags", wintypes.DWORD), ("guidItem", GUID), ("hBalloonIcon", wintypes.HICON)


    ]





WNDPROC = ctypes.WINFUNCTYPE(ctypes.c_longlong, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)





class WNDCLASSW(ctypes.Structure):


    _fields_ = [


        ("style", wintypes.UINT), ("lpfnWndProc", WNDPROC), ("cbClsExtra", ctypes.c_int),


        ("cbWndExtra", ctypes.c_int), ("hInstance", wintypes.HINSTANCE), ("hIcon", wintypes.HICON),


        ("hCursor", wintypes.HICON), ("hbrBackground", wintypes.HBRUSH),


        ("lpszMenuName", wintypes.LPCWSTR), ("lpszClassName", wintypes.LPCWSTR)


    ]





def switch_next_vpn():


    if not os.path.exists("best_configs.txt"): return False


    try:


        with open("best_configs.txt", "r", encoding="utf-8") as f: rows = [ln.strip() for ln in f if ln.strip()]


        if not rows: return False


        bases = [first(ln.split("#"), ln) for ln in rows]


        start = (bases.index(ACTIVE_URI) + 1) % len(rows) if ACTIVE_URI in bases else 0


        for step in range(len(rows)):


            idx = (start + step) % len(rows)


            b, sc, cc, _, _, _ = parse_row_info(rows[idx])


            if connect_vpn(b, f"#{idx + 1} {sc}_{cc}"): return True


    except Exception: pass


    return False





def minimize_to_tray():
    global TRAY_HIDDEN, TRAY_HWND


    u32, k32, s32 = ctypes.windll.user32, ctypes.windll.kernel32, ctypes.windll.shell32


    u32.DefWindowProcW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]


    u32.DefWindowProcW.restype = ctypes.c_longlong


    hwnd_target = u32.GetForegroundWindow() or k32.GetConsoleWindow()


    if not hwnd_target: return


    TRAY_HIDDEN = True


    u32.ShowWindow(hwnd_target, 0)


    hinst, cls_name, WM_TRAY = k32.GetModuleHandleW(None), f"NetPulseTray_{int(time.time() * 1000)}", 0x0400 + 20


    def restore_win(h_w):


        global TRAY_HIDDEN


        nid = NOTIFYICONDATAW(cbSize=ctypes.sizeof(NOTIFYICONDATAW), hWnd=h_w, uID=1)


        s32.Shell_NotifyIconW(2, ctypes.byref(nid))




        TRAY_HIDDEN, TRAY_HWND = False, None


        u32.ShowWindow(hwnd_target, 9)


        u32.SetForegroundWindow(hwnd_target)


        u32.PostQuitMessage(0)


    def wnd_proc(h_w, msg, wp, lp):


        if msg == WM_TRAY:


            ev = lp & 0xFFFF


            if ev in (0x0202, 0x0203):


                restore_win(h_w)


                return 0


            elif ev in (0x0205, 0x007B):


                hmenu = u32.CreatePopupMenu()


                u32.AppendMenuW(hmenu, 0, 1001, "Открыть NETPULSE / Show")


                u32.AppendMenuW(hmenu, 0, 1002, "Следующий сервер / Next VPN")


                u32.AppendMenuW(hmenu, 0, 1003, "Отключить VPN / Disconnect")


                u32.AppendMenuW(hmenu, 0x0800, 0, None)


                u32.AppendMenuW(hmenu, 0, 1004, "Выход / Exit")


                pt = wintypes.POINT()


                u32.GetCursorPos(ctypes.byref(pt))


                u32.SetForegroundWindow(h_w)


                cmd = u32.TrackPopupMenu(hmenu, 0x0100, pt.x, pt.y, 0, h_w, None)


                u32.DestroyMenu(hmenu)


                u32.PostMessageW(h_w, 0, 0, 0)


                if cmd == 1001: restore_win(h_w)


                elif cmd == 1002: threading.Thread(target=switch_next_vpn, daemon=True).start()


                elif cmd == 1003: disconnect_vpn()


                elif cmd == 1004: restore_win(h_w); disconnect_vpn(); os._exit(0)


                return 0


        return u32.DefWindowProcW(h_w, msg, wp, lp)


    cb = WNDPROC(wnd_proc)


    wc = WNDCLASSW(lpfnWndProc=cb, hInstance=hinst, lpszClassName=cls_name)


    u32.RegisterClassW(ctypes.byref(wc))




    hwnd_msg = TRAY_HWND = u32.CreateWindowExW(0, cls_name, "NetPulseTray", 0, 0, 0, 0, 0, 0, 0, hinst, None)


    nid = NOTIFYICONDATAW(cbSize=ctypes.sizeof(NOTIFYICONDATAW), hWnd=hwnd_msg, uID=1, uFlags=7, uCallbackMessage=WM_TRAY, hIcon=u32.LoadIconW(0, 32516), szTip=f"NETPULSE V3.2 • Интернет-мультитул | {ACTIVE_NAME if ACTIVE_NAME else 'VPN: OFF'}"[:120])


    s32.Shell_NotifyIconW(0, ctypes.byref(nid))


    m_msg = wintypes.MSG()


    while u32.GetMessageW(ctypes.byref(m_msg), 0, 0, 0) != 0:


        u32.TranslateMessage(ctypes.byref(m_msg))


        u32.DispatchMessageW(ctypes.byref(m_msg))





def pipe_core_logs(proc):


    try:


        for raw_ln in iter(proc.stdout.readline, b""):


            if not raw_ln: break


            ln = raw_ln.decode("utf-8", errors="ignore").strip(); low = ln.lower()


            if "accepted " in ln: add_log(ln.split("accepted ", 1).pop()[:72])


            elif "connection to " in low: add_log(ln[low.find("connection to "):][:72])


            elif any(x in low for x in ("fatal", "failed", "error", "bind:", "panic")): add_log(f"Core: {ln[-68:]}")


    except Exception: pass





def set_win_proxy(enable, port=10809):


    try:


        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Internet Settings", 0, winreg.KEY_SET_VALUE)


        winreg.SetValueEx(key, "ProxyEnable", 0, winreg.REG_DWORD, 1 if enable else 0)


        if enable:


            winreg.SetValueEx(key, "ProxyServer", 0, winreg.REG_SZ, f"http=127.0.0.1:{port};https=127.0.0.1:{port}")


            winreg.SetValueEx(key, "ProxyOverride", 0, winreg.REG_SZ, "localhost;127.*;10.*;172.16.*;192.168.*;*.ru;*.xn--p1ai;<local>")


        winreg.CloseKey(key)


    except Exception: pass





def disconnect_vpn():


    global ACTIVE_START, ACTIVE_IP, ACTIVE_CC


    global ACTIVE_PROC, ACTIVE_NAME, ACTIVE_URI, TUN_CFG_PATH


    if ACTIVE_NAME: add_log(f"Отключено: {ACTIVE_NAME}")


    if ACTIVE_PROC:


        try: ACTIVE_PROC.kill()


        except Exception: pass


        ACTIVE_PROC = None


    if TUN_CFG_PATH and os.path.exists(TUN_CFG_PATH):


        try: os.remove(TUN_CFG_PATH)


        except Exception: pass


    TUN_CFG_PATH, ACTIVE_NAME, ACTIVE_URI, ACTIVE_START, ACTIVE_IP, ACTIVE_CC = "", "", "", 0.0, "", ""


    set_win_proxy(False)





def pick_bind_port(pref_port):


    try:


        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s: s.bind(("127.0.0.1", pref_port)); return pref_port


    except Exception:


        alt = first(get_free_ports(1), pref_port + 1); add_log(f"Порт :{pref_port} занят (v2rayN?), взят :{alt}"); return alt





def connect_vpn(uri, label):


    global ACTIVE_START, ACTIVE_IP, ACTIVE_CC


    global ACTIVE_PROC, ACTIVE_NAME, ACTIVE_URI, TUN_CFG_PATH


    disconnect_vpn()


    conf_app = check_vpn_conflicts()


    if conf_app: add_log(f"Внимание: запущен {conf_app} (возможен конфликт)")


    clean_uri = first(uri.split("#"), uri); sc, _, _ = get_hp(clean_uri); xray_bin, sb_bin = find_cores()


    if CFG.get("tun", False) or sc in ("hy2", "tuic"):


        if CFG.get("tun", False) and not is_admin(): add_log("Ошибка: для TUN нужны права Администратора"); return False


        if not sb_bin or not os.path.exists(sb_bin): add_log("Ошибка: не найден sing-box.exe"); return False


        sb_out = build_sb_out(clean_uri, "proxy")


        if not sb_out: add_log("Ошибка sing-box: невалидный формат ссылки"); return False


        port = pick_bind_port(CFG.get("px_port", 10809))


        inb = [{"type": "tun", "interface_name": "NetPulseTUN", "address": ["172.19.0.1/30"], "mtu": 1400, "auto_route": True, "strict_route": True, "stack": "system"}] if CFG.get("tun", False) else [{"type": "http", "listen": "127.0.0.1", "listen_port": port}]


        sb_cfg = {"log": {"level": "info", "timestamp": False}, "dns": {"servers": [{"tag": "remote", "type": "https", "server": "1.1.1.1", "detour": "proxy"}, {"tag": "local", "type": "local"}], "rules": [{"domain_suffix": RU_BYPASS_DOMAINS, "server": "local"}]}, "inbounds": inb, "outbounds": [sb_out, {"type": "direct", "tag": "direct"}], "route": {"rules": [{"action": "sniff"}, {"protocol": "dns", "action": "hijack-dns"}, {"domain_suffix": RU_BYPASS_DOMAINS, "outbound": "direct"}, {"ip_is_private": True, "outbound": "direct"}] + ([{"process_name": [x.strip() for x in CFG.get("proc_list", "").split(",") if x.strip()], "outbound": "proxy" if CFG.get("proc_mode", 0) == 1 else "direct"}] if CFG.get("proc_mode", 0) in (1, 2) and CFG.get("proc_list", "").strip() else list()), "final": "direct" if (CFG.get("proc_mode", 0) == 1 and CFG.get("proc_list", "").strip()) else "proxy", "auto_detect_interface": True, "default_domain_resolver": "local"}}


        TUN_CFG_PATH = os.path.abspath("netpulse_sb_active.json")


        with open(TUN_CFG_PATH, "w", encoding="utf-8") as f: json.dump(sb_cfg, f, indent=2)


        try:


            ACTIVE_PROC = subprocess.Popen([sb_bin, "run", "-c", TUN_CFG_PATH], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


            threading.Thread(target=pipe_core_logs, args=(ACTIVE_PROC,), daemon=True).start()


            ready = wait_port(port, 45) if not CFG.get("tun", False) else (time.sleep(0.45) or ACTIVE_PROC.poll() is None)


            if ready and ACTIVE_PROC.poll() is None:


                if not CFG.get("tun", False): set_win_proxy(True, port)


                ACTIVE_NAME, ACTIVE_URI, ACTIVE_START = f"{label} ({'TUN-Split' if CFG.get('tun', False) else f'SB:{port}'})", clean_uri, time.time()


                def _bg_ip_sb():


                    global ACTIVE_CC, ACTIVE_IP


                    cc_r, ip_r, _ = fetch_trace_info(None if CFG.get("tun", False) else {"http": f"http://127.0.0.1:{port}", "https": f"http://127.0.0.1:{port}"}, 2.5, True)


                    ACTIVE_CC, ACTIVE_IP = cc_r, ip_r


                    _ip_kind = classify_ip_type(ip_r, None if CFG.get("tun", False) else {"http": f"http://127.0.0.1:{port}", "https": f"http://127.0.0.1:{port}"})
                    add_log(f"Подключено: {ACTIVE_NAME} [{cc_r} • {_ip_kind} • {ip_r}]")


                threading.Thread(target=_bg_ip_sb, daemon=True).start(); return True


        except Exception as e: add_log(f"Сбой sing-box: {str(e)[:60]}")


        disconnect_vpn(); return False


    if not xray_bin or not os.path.exists(xray_bin): add_log("Ошибка Xray: не найден xray.exe"); return False


    out = build_out(clean_uri, "proxy")


    if not out: add_log("Ошибка Xray: невалидный формат ссылки"); return False


    port = pick_bind_port(CFG.get("px_port", 10809))


    if CFG.get("tls_frag", False):


        out.setdefault("streamSettings", {})["sockopt"] = {"dialerProxy": "frag"}


        outs_xr = [out, {"tag": "frag", "protocol": "freedom", "settings": {"fragment": {"packets": "tlshello", "length": "10-20", "interval": "10-20"}}}]


    else: outs_xr = [out]


    cfg = {"log": {"loglevel": "info"}, "dns": {"servers": ["localhost"]}, "inbounds": [{"tag": "http", "port": port, "listen": "127.0.0.1", "protocol": "http", "sniffing": {"enabled": True, "destOverride": ["http", "tls"]}}], "outbounds": outs_xr}


    TUN_CFG_PATH = os.path.abspath("netpulse_xray_active.json")


    with open(TUN_CFG_PATH, "w", encoding="utf-8") as f: json.dump(cfg, f, indent=2)


    try:


        ACTIVE_PROC = subprocess.Popen([xray_bin, "run", "-c", TUN_CFG_PATH], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


        threading.Thread(target=pipe_core_logs, args=(ACTIVE_PROC,), daemon=True).start()


        if wait_port(port, 60):


            set_win_proxy(True, port); ACTIVE_NAME, ACTIVE_URI, ACTIVE_START = f"{label} (Proxy:{port})", clean_uri, time.time()


            def _bg_ip_xr():


                global ACTIVE_CC, ACTIVE_IP


                cc_r, ip_r, _ = fetch_trace_info({"http": f"http://127.0.0.1:{port}", "https": f"http://127.0.0.1:{port}"}, 2.5, True)


                ACTIVE_CC, ACTIVE_IP = cc_r, ip_r


                _ip_kind = classify_ip_type(ip_r, {"http": f"http://127.0.0.1:{port}", "https": f"http://127.0.0.1:{port}"})
                add_log(f"Подключено: {ACTIVE_NAME} [{cc_r} • {_ip_kind} • {ip_r}]")


            threading.Thread(target=_bg_ip_xr, daemon=True).start(); return True


        add_log(f"Ошибка Xray: таймаут порта :{port}")


    except Exception as e: add_log(f"Сбой запуска Xray: {str(e)[:60]}")


    disconnect_vpn(); return False






QUARANTINE_FILE = "server_quarantine.json"
QUARANTINE_INTERVAL_SEC = 20 * 60
QUARANTINE_MAX_AGE_SEC = 24 * 3600
_QUARANTINE_LOCK = threading.Lock()

def load_quarantine():
    with _QUARANTINE_LOCK:
        if not os.path.exists(QUARANTINE_FILE):
            return {}
        try:
            with open(QUARANTINE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data if isinstance(data, dict) else {}
        except Exception:
            return {}

def save_quarantine(data):
    with _QUARANTINE_LOCK:
        try:
            with open(QUARANTINE_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

def send_to_quarantine(row_line, uri):
    base_uri = first(uri.split("#"), uri).strip()
    if not base_uri:
        return
    q = load_quarantine()
    now = time.time()
    if base_uri not in q:
        q[base_uri] = {
            "row": row_line or base_uri,
            "first_seen": now,
            "last_check": 0.0,
            "last_ok": None,
            "checks": 0,
            "fails": 1,
        }
        save_quarantine(q)
        add_log(f"Карантин: узел помещён на 24ч ({base_uri[:45]}...)")

def _restore_from_quarantine_to_best(row_line, base_uri):
    try:
        rows = [ln.strip() for ln in open("best_configs.txt", "r", encoding="utf-8") if ln.strip()] if os.path.exists("best_configs.txt") else []
        existing = {first(x.split("#"), x) for x in rows}
        if base_uri not in existing:
            rows.append(row_line or base_uri)
            with open("best_configs.txt", "w", encoding="utf-8") as f:
                f.write("\n".join(rows))
    except Exception:
        pass

def quarantine_loop():
    while True:
        time.sleep(QUARANTINE_INTERVAL_SEC)
        q = load_quarantine()
        if not q:
            continue
        now = time.time()
        changed = False
        restored_cnt = 0
        expired_cnt = 0
        for base_uri in list(q.keys()):
            entry = q.get(base_uri) or {}
            first_seen = float(entry.get("first_seen", now))
            last_ok = entry.get("last_ok")
            if last_ok is None and (now - first_seen) >= QUARANTINE_MAX_AGE_SEC:
                q.pop(base_uri, None)
                expired_cnt += 1
                changed = True
                continue
            ok_ping = run_single_test(base_uri, False, False)
            entry["last_check"] = now
            entry["checks"] = int(entry.get("checks", 0)) + 1
            if ok_ping is not None:
                entry["last_ok"] = now
                entry["fails"] = 0
                _restore_from_quarantine_to_best(entry.get("row") or base_uri, base_uri)
                q.pop(base_uri, None)
                restored_cnt += 1
                changed = True
            else:
                entry["fails"] = int(entry.get("fails", 0)) + 1
                if last_ok is None and (now - first_seen) >= QUARANTINE_MAX_AGE_SEC:
                    q.pop(base_uri, None)
                    expired_cnt += 1
                else:
                    q[base_uri] = entry
                changed = True
        if changed:
            save_quarantine(q)
        if restored_cnt or expired_cnt:
            add_log(f"Карантин: возвращено {restored_cnt}, удалено по истечении 24ч: {expired_cnt}")

def failover_loop():


    global NEXT_AUTO_SCAN


    fails = 0


    while True:


        time.sleep(10)


        iv = CFG.get("auto_scan_min", 0)


        if iv > 0 and NEXT_AUTO_SCAN > 0 and time.time() >= NEXT_AUTO_SCAN and not SCAN_BUSY:


            NEXT_AUTO_SCAN = time.time() + iv * 60


            add_log(f"Планировщик: запуск авто-проверки (интервал {iv} мин)")


            threading.Thread(target=run_scan, kwargs={"from_cache": False, "auto_bg": True}, daemon=True).start()


        if not ACTIVE_PROC or not ACTIVE_URI or not CFG.get("failover", True):


            fails = 0; continue


        ok = False


        try:


            if ACTIVE_PROC.poll() is None:


                sess = requests.Session(); sess.trust_env = False; px = None


                if "(Proxy:" in ACTIVE_NAME or "(SB:" in ACTIVE_NAME:


                    p_str = ACTIVE_NAME.split(":").pop().rstrip(")")


                    if p_str.isdigit(): px = {"http": f"http://127.0.0.1:{p_str}", "https": f"http://127.0.0.1:{p_str}"}


                ok = sess.get("https://icanhazip.com", proxies=px, timeout=4).status_code in (200, 204)


        except Exception: ok = False


        fails = 0 if ok else fails + 1


        if fails >= 2 and (time.time() - globals().get("LAST_MANUAL_DISCONNECT", 0.0)) > 8.0 and os.path.exists("best_configs.txt"):


            global FAILOVER_CNT


            fails = 0; FAILOVER_CNT += 1; dead_uri, old_lbl = ACTIVE_URI, ACTIVE_NAME


            add_log(f"Failover: узел {old_lbl} перестал отвечать, ищу замену...")


            try:


                with open("best_configs.txt", "r", encoding="utf-8") as f: rows = [ln.strip() for ln in f if ln.strip()]


                fav_bases = {first(x.split("#"), x) for x in load_favs()}


                if dead_uri not in fav_bases:
                    quarantined_rows = [ln for ln in rows if first(ln.split("#"), ln) == dead_uri]
                    for q_row in quarantined_rows:
                        send_to_quarantine(q_row, dead_uri)
                    rows = [ln for ln in rows if first(ln.split("#"), ln) != dead_uri]
                    with open("best_configs.txt", "w", encoding="utf-8") as f: f.write("\n".join(rows))


                    add_log("Failover: мёртвый узел удалён из списка")


                old_cc = ACTIVE_CC or (old_lbl.split("_").pop().split(" ").__getitem__(0) if "_" in old_lbl else "")


                same_cc = [(i, ln) for i, ln in enumerate(rows) if old_cc and parse_row_info(ln).__getitem__(2).split("+").__getitem__(0) == old_cc]


                other_cc = [(i, ln) for i, ln in enumerate(rows) if (i, ln) not in same_cc]


                for idx, r_ln in (same_cc + other_cc):


                    b, sc, cc, _, _, _ = parse_row_info(r_ln)


                    if b != dead_uri and connect_vpn(b, f"#{idx + 1} {sc}_{cc}"):


                        try: None; None


                        except Exception: pass


                        break


            except Exception: pass





def parse_row_info(ln):


    parts = ln.strip().split("#", 1)


    base, tag = first(parts, ""), (parts.pop() if len(parts) > 1 else "")


    sc = first(base.split("://"), "UNK").upper()


    if sc == "HYSTERIA2": sc = "HY2"


    cc, ms, spd = "??", "-", "-"


    for tok in tag.split("_"):


        if len(tok) == 2 and tok.isalpha() and tok.isupper() and tok not in ("SS", "WL"): cc = _norm_cc(tok) or tok


        elif tok in ("FAST", "UN", "IMP"): cc = tok


        elif tok.endswith("ms") and tok[:-2].isdigit(): ms = tok


        elif tok.endswith("Mbps"): spd = tok


    if "_WL" in tag: cc = f"{cc}+WL"


    return base, sc, cc, ms, spd, tag





def import_nodes_ui(rows):


    c = CFG["color"]


    print(f"\n{c}Импорт серверов (VLESS / Trojan / SS / HY2 / TUIC / Base64):{RST}")


    print("  1. Из буфера обмена (Clipboard)\n  2. Из текстового файла (путь к файлу)")


    src_t, raw_txt = input("> ").strip(), ""


    if src_t == "1":


        raw_txt = ""


        if os.name == "nt":


            try:


                u32 = ctypes.windll.user32


                k32 = ctypes.windll.kernel32


                CF_UNICODETEXT = 13


                if u32.OpenClipboard(None):


                    try:


                        h_mem = u32.GetClipboardData(CF_UNICODETEXT)


                        if h_mem:


                            k32.GlobalLock.restype = ctypes.c_void_p


                            k32.GlobalLock.argtypes = [ctypes.c_void_p]


                            k32.GlobalUnlock.argtypes = [ctypes.c_void_p]


                            ptr = k32.GlobalLock(h_mem)


                            if ptr:


                                try:


                                    raw_txt = ctypes.wstring_at(ptr)


                                finally:


                                    k32.GlobalUnlock(h_mem)


                    finally:


                        u32.CloseClipboard()


            except Exception:


                raw_txt = ""


        if not raw_txt:


            try:


                raw_txt = subprocess.check_output(["powershell", "-NoProfile", "-command", "Get-Clipboard"], text=True, encoding="utf-8", errors="ignore")


            except Exception:


                raw_txt = ""


    elif src_t == "2":


        fp = input("Путь к файлу > ").strip().strip('"')


        if os.path.exists(fp):


            with open(fp, "r", encoding="utf-8", errors="ignore") as f: raw_txt = f.read()


    # _bl_skip_applied
    found = parse_text(raw_txt)
    if CFG.get("blacklist", True) and found:
        _bl_now = load_bl()
        if _bl_now:
            _orig_n = len(found)
            found = [x for x in found if not any(k in str(x) for k in _bl_now)]
            _sk_n = _orig_n - len(found)
            if _sk_n > 0: print(f"{c_col}[ЧС] Пропущено ссылок: {_sk_n}{RST}")



    if not found: print("\033[91m[!] Ссылки не найдены.\033[0m"); time.sleep(1.2); return rows


    existing, added = {first(r.split("#"), r) for r in rows}, 0


    for u in found:


        base = first(u.split("#"), u)


        if base in existing: continue


        sc, _, _ = get_hp(base)


        print(f"  Проверка {sc.upper()}...")


        ms = run_single_test(base, False, False)


        if ms is not None:


            cc = run_single_test(base, False, True) if CFG.get("geoip", True) else "IMP"


            if cc in BLOCKED_COUNTRIES: continue


            rows.insert(0, f"{base}#{sc.upper()}_{cc}_{ms}ms"); existing.add(base); added += 1


    with open("best_configs.txt", "w", encoding="utf-8") as f: f.write("\n".join(rows))


    add_log(f"Импортировано вручную: {added} серверов")


    print(f"{c}[+] Импортировано рабочих серверов: {added}{RST}"); time.sleep(1.4); return rows





def export_nodes_ui(rows):


    c = CFG["color"]


    if not rows: return


    print(f"\n{c}Экспорт списка ({len(rows)} серверов):{RST}")


    print("  1. Скопировать подписку Base64 в буфер обмена\n  2. Сохранить в файл export_nodes.txt (список ссылок)")


    ex_t = input("> ").strip()


    if ex_t == "1":


        b64 = base64.b64encode("\n".join(rows).encode("utf-8")).decode("utf-8")


        subprocess.run("clip", input=b64.encode("utf-8"), check=False)


        add_log(f"Экспорт Base64 в буфер ({len(rows)} узлов)")


        print(f"{c}[+] Base64-подписка скопирована в буфер обмена!{RST}"); time.sleep(1.2)


    elif ex_t == "2":


        with open("export_nodes.txt", "w", encoding="utf-8") as f: f.write("\n".join(rows))


        add_log(f"Экспорт в export_nodes.txt ({len(rows)} узлов)")


        print(f"{c}[+] Сохранено в export_nodes.txt!{RST}"); time.sleep(1.2)


def manage_sources():


    c, page, per_page = CFG["color"], 0, 25


    while True:


        os.system("cls" if os.name == "nt" else "clear")


        db = load_src_db()


        items = sorted(db.items(), key=lambda x: (x[1].get("working", 0), x[1].get("collected", 0)), reverse=True)


        tot_p = max(1, (len(items) + per_page - 1) // per_page)


        page = max(0, min(page, tot_p - 1))


        chunk = items[page * per_page:(page + 1) * per_page]


        prio_cnt = sum(1 for _, v in items if v.get("prio", False))


        rh = f"{style_txt('REPO LEADERBOARD & PRIORITY')}{RST}{c} │ Баз: \x1b[96m{len(items)}\x1b[0m{c} │ Приоритет ★: \x1b[93m{prio_cnt}\x1b[0m{c} │ Стр.{page + 1}/{tot_p}"


        print(f"{c}╔{'═' * 72}╗{RST}\n{box_row(rh, c)}\n{c}╚{'═' * 72}╝{RST}")


        if not items: print("  Статистика пока пуста. Запустите поиск (пункт 1)!")


        else:


            print(f"  {'#':<4} {'PRIO':<6} {'WORK':<7} {'TOTAL':<9} {'HIT%':<6} {'SOURCE (REPO / TG / WEB)'}\n  {'-' * 74}")


            for idx, (src, st) in enumerate(chunk, page * per_page + 1):


                star = f"{c}★ ДА{RST}" if st.get("prio", False) else "  -"


                disp = src[3:] if src.startswith("gh:") else (src.split("/").pop() if src.startswith("http") else src)


                _w_c = st.get('working', 0)
                _t_c = st.get('collected', 0)
                _hit_s = f"{int(round((_w_c / _t_c) * 100))}%" if _t_c > 0 else "0%"
                print(f"  {c}{idx:<4}{RST} {star:<14} {_w_c:<7} {_t_c:<9} {_hit_s:<6} {disp[:36]}")


        print(f"\n{c}Команды:{RST} [Номера] Вкл/Выкл ★ | [N] След. | [P] Пред. | [C] Сброс | [Enter] Меню")


        cmd = ru2en(input("\n> ").strip()).upper()


        if not cmd: break


        elif cmd == "N": page += 1


        elif cmd == "P": page -= 1


        elif cmd == "C": save_src_db({})


        else:


            nums = [int(x) for x in re.findall(r'\d+', cmd)]


            if nums:


                for n in nums:


                    if 1 <= n <= len(items): k = items[n - 1][0]; db[k]["prio"] = not db[k].get("prio", False)


                save_src_db(db)






_IP_TYPE_FILE = Path(__file__).resolve().parent / "netpulse_ip_types.json"

def _load_ip_type_cache():
    if "IP_TYPE_CACHE" not in globals() or "IP_TYPE_LOCK" not in globals():
        return
    try:
        if _IP_TYPE_FILE.exists():
            import json
            raw = json.loads(_IP_TYPE_FILE.read_text(encoding="utf-8"))
            if isinstance(raw, dict):
                with IP_TYPE_LOCK:
                    for k, v in raw.items():
                        ks = str(k or "").strip()
                        vs = str(v or "").upper().strip()
                        if ks and vs in ("DC", "RES", "UNK") and ks not in IP_TYPE_CACHE:
                            IP_TYPE_CACHE[ks] = vs
    except Exception:
        pass

def _save_ip_type_cache():
    if "IP_TYPE_CACHE" not in globals() or "IP_TYPE_LOCK" not in globals():
        return
    try:
        import json
        with IP_TYPE_LOCK:
            snap = dict(IP_TYPE_CACHE)
        _IP_TYPE_FILE.write_text(json.dumps(snap, ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception:
        pass

def _row_ip_kind_label(ln: str) -> str:
    if not ln:
        return ""
    if "_load_ip_type_cache" in globals():
        try:
            _load_ip_type_cache()
        except Exception:
            pass
    frag = ln.split("#", 1)[1].upper() if "#" in ln else ""
    frag_tokens = {t for t in re.split(r"[^A-Z0-9]+", frag) if t}
    for kind in ("DC", "RES"):
        if kind in frag_tokens:
            return kind
    try:
        _, _, cc_parsed, _, _, tag_parsed = parse_row_info(ln)
    except Exception:
        cc_parsed, tag_parsed = "", ""
    for kind in ("DC", "RES"):
        if kind in {t for t in re.split(r"[^A-Z0-9]+", (cc_parsed or "").upper()) if t}:
            return kind
        if kind in {t for t in re.split(r"[^A-Z0-9]+", (tag_parsed or "").upper()) if t}:
            return kind
    if "IP_TYPE_CACHE" in globals() and "IP_TYPE_LOCK" in globals():
        candidates = []
        try:
            if "get_hp" in globals():
                _, h_val, _ = get_hp(ln)
                if h_val:
                    candidates.append(str(h_val).strip())
        except Exception:
            pass
        candidates.extend(re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", ln))
        try:
            with IP_TYPE_LOCK:
                for cand in candidates:
                    val = IP_TYPE_CACHE.get(cand)
                    if val in ("DC", "RES"):
                        return val
        except Exception:
            pass
    return ""
def _row_matches_ip_kind(ln: str, want_kind: str) -> bool:
    w = (want_kind or "").upper().strip()
    if w not in ("DC", "RES"):
        return True
    if not ln:
        return False

    frag = ln.split("#", 1)[1].upper() if "#" in ln else ""
    frag_tokens = {t for t in re.split(r"[^A-Z0-9]+", frag) if t}
    if w in frag_tokens:
        return True

    try:
        _, _, cc_parsed, _, _, tag_parsed = parse_row_info(ln)
    except Exception:
        cc_parsed, tag_parsed = "", ""

    cc_tokens = {t for t in re.split(r"[^A-Z0-9]+", (cc_parsed or "").upper()) if t}
    tag_tokens = {t for t in re.split(r"[^A-Z0-9]+", (tag_parsed or "").upper()) if t}
    if w in cc_tokens or w in tag_tokens:
        return True

    if "IP_TYPE_CACHE" in globals() and "IP_TYPE_LOCK" in globals():
        host_s = ""
        try:
            if "get_hp" in globals():
                _, h_val, _ = get_hp(ln)
                host_s = (h_val or "").strip()
        except Exception:
            host_s = ""
        if host_s:
            try:
                with IP_TYPE_LOCK:
                    if IP_TYPE_CACHE.get(host_s) == w:
                        return True
            except Exception:
                pass

    return False


def manage_servers():


    c, flt, page, per_page = CFG["color"], "", 0, 20


    while True:


        os.system("cls" if os.name == "nt" else "clear")


        all_rows = [ln.strip() for ln in open("best_configs.txt", "r", encoding="utf-8") if ln.strip()] if os.path.exists("best_configs.txt") else list()


        favs = load_favs(); fav_bases = {first(x.split("#"), x) for x in favs}


        _base_c = locals().get("c") or CFG.get("color", "\033[96m")
        _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(_base_c) if "_get_visual_colors" in globals() else (_base_c, _base_c, _base_c, "auto")
        indexed = list(enumerate(all_rows, 1))


        if flt:


            if flt == "★": indexed = [(i, ln) for i, ln in indexed if first(ln.split("#"), ln) in fav_bases]


            elif flt in ("DC", "RES"): indexed = [(i, ln) for i, ln in indexed if _row_matches_ip_kind(ln, flt)]
        else: indexed = [(i, ln) for i, ln in indexed if (len(flt) == 2 and flt.isalpha() and (_norm_cc(parse_row_info(ln)[2].split('+')[0]) or parse_row_info(ln)[2].split('+')[0].upper()) == (_norm_cc(flt) or flt)) or ((len(flt) != 2 or not flt.isalpha()) and flt in ln.upper())]


        tot_p = max(1, (len(indexed) + per_page - 1) // per_page)


        page = max(0, min(page, tot_p - 1))


        chunk = indexed[page * per_page:(page + 1) * per_page]


        t_mode = f"TUN-Split (Admin: {'OK' if is_admin() else 'NO'})" if CFG.get("tun", False) else f"Proxy (:{CFG.get('px_port', 10809)})"


        flt_tag = f" | Фильтр: [{flt}]" if flt else ""


        vpn_c = "\033[92m" if ACTIVE_NAME else DIM


        fo_c = "\033[92m" if CFG.get("failover", True) else "\033[91m"


        r1 = f"{_txt_c}{style_txt('SERVER MANAGER')}{RST}{_ui_c} │ {_txt_c}{t_mode}{RST}{_ui_c} │ Стр.{page + 1}/{tot_p} (\x1b[96m{len(indexed)}/{len(all_rows)}\x1b[0m{_ui_c}){flt_tag}"


        r2 = f"{_txt_c}Failover:{RST} {fo_c}{tr('on') if CFG.get('failover', True) else tr('off')}\x1b[0m{_ui_c} │ {_txt_c}Избр:{RST} \x1b[93m★{len(favs)}\x1b[0m{_ui_c} │ {_txt_c}VPN:{RST} {vpn_c}{(ACTIVE_NAME if ACTIVE_NAME else 'OFF')[:30]}\x1b[0m"


        print(f"{_ui_c}╔{'═' * 72}╗{RST}\n{box_row(r1, _ui_c)}\n{_ui_c}╟{'─' * 72}╢{RST}\n{box_row(r2, _ui_c)}\n{_ui_c}╚{'═' * 72}╝{RST}")


        if not chunk: print("  Список пуст (или нет совпадений по фильтру — нажмите [C] для сброса).")


        else:


            print(f"  {_ui_c}{'#':<4} {_txt_c}{'PROTO':<8} {'CC':<8} {'PING':<8} {_ui_c}{'SPEED':<10} {_txt_c}{'HOST'}{RST}\n  {_ui_c}{'─' * 68}{RST}")


            for i, ln in chunk:


                base, sc, cc, ms, spd, _ = parse_row_info(ln); _, h, _ = get_hp(base)


                sc_c = "\033[96m" if sc == "VLESS" else ("\033[95m" if sc == "HY2" else ("\033[93m" if sc == "TROJAN" else "\033[92m"))


                cc_c = "\033[92m" if "+WL" in cc else "\033[97m"


                _kind_v = _row_ip_kind_label(ln)
                _kind_tag = f"\033[93m[DC]\033[0m" if _kind_v == "DC" else (f"\033[92m[RES]\033[0m" if _kind_v == "RES" else "\033[2m[ - ]\033[0m")
                print(f"  {_ui_c}{i:<4}{RST} {sc_c}{sc:<8}{RST} {cc_c}{cc:<8}{RST} {_kind_tag} {fmt_ping(ms)} {fmt_spd(spd)} {_ui_c}{'★ ' if base in fav_bases else ''}{RST}{_txt_c}{str(h)[:22]}{RST}{_ui_c}{' *' if ACTIVE_NAME and f'#{i} ' in ACTIVE_NAME else ''}{RST}")


        print(f"\n{_txt_c}Журнал трафика и событий (последние 6):{RST}")


        with LOG_LOCK: snap = list(VPN_LOG[-6:])


        if not snap: print(f"  {DIM}(пока пусто — нажмите [R] для обновления){RST}")


        else:


            for lg in snap: print(f"  {DIM}{lg}{RST}")


        if "_ui_c" not in locals() or "_txt_c" not in locals():
            _base_c = locals().get("c") or CFG.get("color", "\033[96m")
            _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(_base_c) if "_get_visual_colors" in globals() else (_base_c, _base_c, _base_c, "auto")
        c1 = f"\x1b[97m[N/P]\x1b[0m{_txt_c} Стр. {_ui_c}│ \x1b[97m[Текст]\x1b[0m{_txt_c} Фильтр (NL/HY2/WL/DC/RES/★) {_ui_c}│ \x1b[97m[C]\x1b[0m{_txt_c} Сброс"


        c2 = f"\x1b[97m[T]\x1b[0m{_txt_c} Proxy/TUN {_ui_c}│ \x1b[97m[F]\x1b[0m{_txt_c} Failover {_ui_c}│ \x1b[97m[I]\x1b[0m{_txt_c} Импорт {_ui_c}│ \x1b[97m[E]\x1b[0m{_txt_c} Экспорт {_ui_c}│ \x1b[92m[A]\x1b[0m{_txt_c} Тест БД"


        c3 = f"\x1b[97m[R]\x1b[0m{_txt_c} Обновить  {_ui_c}│ \x1b[97m[W]\x1b[0m{_txt_c} Трей     {_ui_c}│ \x1b[97m[L]\x1b[0m{_txt_c} Лог    {_ui_c}│ \x1b[91m[D]\x1b[0m{_txt_c} Откл.   {_ui_c}│ \x1b[97m[Enter]\x1b[0m{_txt_c} Меню"


        print(f"\n{_ui_c}╔{'═' * 72}╗{RST}\n{box_row(c1, _ui_c)}\n{box_row(c2, _ui_c)}\n{box_row(c3, _ui_c)}\n{_ui_c}╚{'═' * 72}╝{RST}")





        cmd = ru2en(input("\n> ").strip()).upper()


        if not cmd: break


        elif cmd == "R": continue


        elif cmd == "N": page += 1


        elif cmd == "P": page -= 1


        elif cmd == "C": flt, page = "", 0


        elif cmd == "W": minimize_to_tray()
        elif cmd == "V" and CFG.get("dev_mode", False): vpn_servers_weakness_ui()


        elif cmd == "F": CFG["failover"] = not CFG.get("failover", True); save_cfg(); add_log(f"Auto-Failover: {'ВКЛ' if CFG['failover'] else 'ВЫКЛ'}")


        elif cmd == "I": import_nodes_ui(all_rows)


        elif cmd == "E": export_nodes_ui(all_rows)


        elif cmd == "L":


            l_act = input(f"\n{c}1. Открыть {LOG_FILE}  2. Очистить > {RST}").strip()


            if l_act == "1" and os.path.exists(LOG_FILE):


                try: os.startfile(LOG_FILE)


                except Exception: pass


            elif l_act == "2":


                with LOG_LOCK: VPN_LOG.clear()


                try: open(LOG_FILE, "w", encoding="utf-8").close()


                except Exception: pass


        elif cmd == "T":


            CFG["tun"] = not CFG.get("tun", False); save_cfg(); add_log(f"Режим VPN: {'TUN-Split' if CFG['tun'] else 'Proxy'}")


            if CFG["tun"] and not is_admin() and ru2en(input(f"\n{c}[!] Нужны права Админа. Перезапустить? (Y/N) > {RST}").strip()).upper() == "Y":


                disconnect_vpn(); sys.stdout.write("\033[?25h"); ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(f'"{a}"' for a in (sys.argv[1:] if getattr(sys, "frozen", False) else sys.argv)), None, 1); sys.exit(0)


        elif cmd == "D": disconnect_vpn(); print("[*] VPN отключен."); time.sleep(0.8)


        elif cmd == "A":


            print(f"\n{c}[1/2] Бережная проверка отклика {len(all_rows)} серверов (4 потока, 2 попытки)...{RST}")


            t_a, done_a, dead_cnt = time.time(), 0, 0


            alive_tmp, kept_favs = list(), list()


            max_p, min_s = CFG.get("max_ping", 0), float(CFG.get("min_speed", 0.0))
            eff_max_p = max_p if max_p > 0 else 1800

            def ping_one(item):
                idx, ln = item
                base, sc, old_cc, _, _, _ = parse_row_info(ln)
                ms = run_single_test(base, False, False)
                if ms is None:
                    time.sleep(0.15)
                    ms = run_single_test(base, False, False)
                if ms is None or ms > eff_max_p:
                    return (idx, None, None, None, ln if base in fav_bases else None)
                need_geo = CFG.get("geoip", True) and (not old_cc or old_cc in ("??", "UN"))
                raw_cc = run_single_test(base, False, True) if need_geo else old_cc
                norm_live = _norm_cc(raw_cc) if raw_cc and raw_cc != "UN" else ""
                cc = norm_live or (_norm_cc(old_cc) if old_cc and old_cc not in ("??", "UN") else (raw_cc or old_cc))
                if cc in BLOCKED_COUNTRIES and base not in fav_bases:
                    return (idx, None, None, None, None)
                if norm_live and norm_live != (_norm_cc(old_cc) or old_cc):
                    tag_part = ln.split("#", 1)[1] if "#" in ln else ""
                    toks = [t for t in tag_part.split("_") if t]
                    replaced = False
                    for k, tk in enumerate(toks):
                        if len(tk) == 2 and tk.isalpha() and tk.isupper() and tk not in ("SS", "WL"):
                            toks[k] = norm_live
                            replaced = True
                            break
                    if not replaced:
                        toks.insert(0, norm_live)
                    ln = base + "#" + "_".join(toks)
                return (idx, base, sc, cc, ms)


            with ThreadPoolExecutor(max_workers=min(28, max(6, len(rows) if 'rows' in locals() else 16))) as ex:


                for idx, base, sc, cc, ms in ex.map(ping_one, enumerate(all_rows)):


                    done_a += 1; draw_bar(done_a, len(all_rows), "", t_a)


                    if base: alive_tmp.append((idx, base, sc, cc, ms))


                    elif ms: kept_favs.append((0.0, 99999, idx, ms))


                    else: dead_cnt += 1


            scored_rows = list(kept_favs)


            if CFG.get("speed", True) and alive_tmp:
                _ask_spd = input("  Замерять скорость? [y/N]: ").strip().lower() in ("y", "yes", "д", "да")
                if _ask_spd:
                        print(f"\n{c}[2/2] Замер скорости ({len(alive_tmp)} живых, 2 потока)...{RST}")


                t_s, done_s = time.time(), 0


                def spd_one(it):


                    idx, base, sc, cc, ms = it


                    mbps = run_single_test(base, True, False)


                    if min_s > 0 and mbps < min_s and base not in fav_bases: return None


                    return (mbps, ms, idx, f"{base}#{sc}_{cc}_{ms}ms_{mbps}Mbps")


                with ThreadPoolExecutor(max_workers=2) as ex:


                    for res in ex.map(spd_one, alive_tmp):


                        done_s += 1; draw_bar(done_s, len(alive_tmp), "", t_s)


                        if res: scored_rows.append(res)


                        else: dead_cnt += 1


            else:


                for idx, base, sc, cc, ms in alive_tmp:


                    scored_rows.append((0.0, ms, idx, f"{base}#{sc}_{cc}_{ms}ms"))


            scored_rows.sort(key=lambda t: (-t.__getitem__(0), t.__getitem__(1), t.__getitem__(2)))


            new_rows = [res_ln for _, _, _, res_ln in scored_rows]


            min_keep = max(3, len(all_rows) // 5)
            do_write = True
            if len(all_rows) >= 10 and len(new_rows) < min_keep:
                print(f"\n\033[93m[!] Подозрительно мало живых ({len(new_rows)} из {len(all_rows)}). Бэкап: best_configs.txt.bak_a\033[0m")
                ans = ru2en(input(f"{c}Всё равно перезаписать список и удалить остальные ({dead_cnt})? (Y/N) > {RST}")).strip().upper()
                do_write = (ans == "Y")
                if not do_write:
                    add_log(f"Умная проверка: список сохранён ({len(new_rows)}/{len(all_rows)} живых)")
                    print(f"  {c}[*] Текущий best_configs.txt сохранён без изменений.{RST}"); time.sleep(1.2)
            if do_write:
                with open("best_configs.txt", "w", encoding="utf-8") as f: f.write("\n".join(new_rows))
                add_log(f"Умная проверка: живых {len(new_rows)}, удалено {dead_cnt}")
                print(f"\n{c}[+] Готово! Живых: {len(new_rows)} | Удалено: {dead_cnt}{RST}"); time.sleep(1.5)


        elif cmd.isdigit() and 1 <= int(cmd) <= len(all_rows):


            idx = int(cmd) - 1; base, sc, cc, ms, spd, tag = parse_row_info(all_rows[idx]); is_fav = base in fav_bases


            print(f"\n{c}Сервер #{idx + 1}: {sc} | {cc} | {ms} | {spd.replace('Mbps', 'M'):<6}{RST}\n  1. Подключить VPN  2. Тест (Пинг+Страна+Скорость)  3. Копировать  4. Удалить  5. {'Убрать ★' if is_fav else 'В Избранное ★'}  6. Глубокий тест (3 пинга + YT + AI)  7. Тест 4K + Leak  8. QR-код")


            act = input("> ").strip()


            if act == "1": print(f"{c}[+] Подключено!{RST}" if connect_vpn(base, f"#{idx + 1} {sc}_{cc}") else "\033[91m[!] Ошибка запуска.\033[0m"); time.sleep(1.3)


            elif act == "2":


                nms = run_single_test(base, False, False)


                if nms is not None:


                    ncc, nspd = run_single_test(base, False, True), run_single_test(base, True, False)


                    all_rows[idx] = f"{base}#{sc}_{ncc}_{nms}ms_{nspd}Mbps"


                    with open("best_configs.txt", "w", encoding="utf-8") as f: f.write("\n".join(all_rows))


                    print(f"  {c}[+] {ncc} | {nms}ms | {nspd}Mbps{RST}")


                else: print("  \033[91m[!] Не отвечает.\033[0m")


                time.sleep(1.2)


            elif act == "3": subprocess.run("clip", input=all_rows[idx].encode("utf-8"), check=False); print("  [+] Скопировано!"); time.sleep(0.8)


            elif act == "4": all_rows.pop(idx); open("best_configs.txt", "w", encoding="utf-8").write("\n".join(all_rows))


            elif act == "5":


                if is_fav: favs = [x for x in favs if first(x.split("#"), x) != base]


                else: favs.insert(0, all_rows[idx])


                save_favs(favs)


            elif act == "6":


                dt = deep_test_node(base)


                if dt:


                    yt_s = f"{c}OK{RST}" if dt["yt"] else "\033[91mNO\033[0m"


                    ai_s = f"{c}OK{RST}" if dt["ai"] else "\033[91mNO\033[0m"


                    print(f"  {c}[+] Пакеты: {dt['ok']}/3 | Ср. пинг: {dt['avg']}ms | Jitter: {dt['jitter']}ms | YouTube: {yt_s} | ChatGPT: {ai_s} | Steam: {c + 'OK' + RST if dt.get('st') else '\033[91mNO\033[0m'}{RST}")


                else: print("  \033[91m[!] Узел не прошёл глубокий тест.\033[0m")


                input("  Enter...")


            elif act == "7":


                print("  Замер реального видеопотока (4K/1080p) и проверка утечки IP...")


                t_v = time.time()


                v_spd = run_single_test(base, True, False)


                cc_chk, ip_chk, _ = fetch_trace_info(None if CFG.get("tun", False) else {"http": f"http://127.0.0.1:{CFG.get('px_port', 10809)}", "https": f"http://127.0.0.1:{CFG.get('px_port', 10809)}"}, 3.0, True)


                q_verdict = "\033[96mYouTube 4K60 ULTRA\033[0m" if v_spd >= 35 else ("\033[92m1080p FullHD OK\033[0m" if v_spd >= 12 else "\033[93m720p / Базовый\033[0m")


                leak_s = "\033[91mУТЕЧКА RU IP!\033[0m" if (ip_chk and ip_chk == REAL_HOME_IP) else "\033[92mIP защищён (OK)\033[0m"


                print(f"  {c}[+] Поток: {v_spd} Mbps ({q_verdict}) | Защита: {leak_s} ({time.time() - t_v:.1f}с){RST}")


                input("  Enter...")


            elif act == "8": show_qr_ui(all_rows.__getitem__(idx), f"#{idx + 1} {sc}_{cc}")


        else:


            flt, page = cmd, 0





def fetch_url(u_list):


    if isinstance(u_list, str): u_list = [u_list]


    for _idx_u, u in enumerate(u_list):
        _to = (2.5, 4) if _idx_u < len(u_list) - 1 else (4, 6)


        try:


            with requests.get(u, headers={"User-Agent": "Mozilla/5.0"}, proxies=get_px(), stream=True, timeout=_to) as r:


                if r.status_code != 200: continue


                chunks, sz = list(), 0


                for ch in r.iter_content(65536, decode_unicode=True):


                    if ch:


                        chunks.append(ch); sz += len(ch)


                        if sz > 1500000: break


                res = parse_text("".join(chunks))


                if res: return res


        except Exception: continue


    return list()





class SubHandler(BaseHTTPRequestHandler):


    def do_GET(self):


        key = self.path.strip("/").lower() or "sub"


        if key in SUB_MAP and SUB_MAP[key]:


            self.send_response(200)


            self.send_header("Content-type", "application/json; charset=utf-8" if key.startswith(("clash", "sb")) else "text/plain; charset=utf-8"); self.end_headers()


            self.wfile.write(SUB_MAP[key].encode("utf-8"))


        else: self.send_response(404); self.end_headers()


    def log_message(self, *a): pass





def show_qr_ui(uri, label):


    c = CFG["color"]


    try:


        import segno


    except ImportError:


        print(f"{c}[*] Установка компактного модуля QR-кодов...{RST}")


        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "segno"], check=False)


        import segno


    os.system("cls" if os.name == "nt" else "clear")


    print(f"{c}╔{'═' * 72}╗\n{box_row(f'QR-КОД ДЛЯ ТЕЛЕФОНА • {label}', c)}\n╚{'═' * 72}╝{RST}\n")


    qr = segno.make(uri, error="L")


    for row in qr.matrix:


        line = "".join("██" if cell else "  " for cell in row)


        print(f"    \033[97m{line}{RST}")


    print(f"\n{c}Отсканируйте камерой в v2rayNG / Hiddify / Streisand!{RST}")


    input("\nНажмите Enter для возврата...")





def set_win_autostart(enable, in_tray=False):


    try:


        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)


        if enable:


            sp = os.path.abspath(first(sys.argv, "netpulse.py"))


            arg = " --tray" if in_tray else ""


            winreg.SetValueEx(key, "NETPULSE", 0, winreg.REG_SZ, f'"{sys.executable}" "{sp}"{arg}')


        else:


            try: winreg.DeleteValue(key, "NETPULSE")


            except Exception: pass


        winreg.CloseKey(key)


    except Exception: pass





def autostart_ui():


    c = CFG["color"]


    while True:


        os.system("cls" if os.name == "nt" else "clear")


        as_s = tr("on") if CFG.get("autostart", False) else tr("off")


        tr_s = tr("on") if CFG.get("start_tray", False) else tr("off")


        cc_v = CFG.get("auto_conn_cc", "")


        ac_s = "ВЫКЛ (просто запуск)" if not cc_v else ("Любой лучший сервер" if cc_v == "ANY" else f"Страна: {cc_v}")


        print(f"{c}╔{'═' * 72}╗\n{box_row('АВТОЗАПУСК WINDOWS И АВТОПОДКЛЮЧЕНИЕ', c)}\n╚{'═' * 72}╝{RST}")


        print(f"  1. Запускать NETPULSE при старте Windows:  {c}[{as_s}]{RST}")


        print(f"  2. Запускать сразу свёрнутым в Трей:      {c}[{tr_s}]{RST}")


        print(f"  3. Автоподключение при запуске:           {c}[{ac_s}]{RST}")


        print("  0. Назад")


        sel = input("\n> ").strip()


        if not sel or sel == "0": break


        elif sel == "1": CFG["autostart"] = not CFG.get("autostart", False); set_win_autostart(CFG["autostart"], CFG.get("start_tray", False)); save_cfg()


        elif sel == "2": CFG["start_tray"] = not CFG.get("start_tray", False); set_win_autostart(CFG.get("autostart", False), CFG["start_tray"]); save_cfg()


        elif sel == "3":


            v = ru2en(input("Введите код страны (напр. DE, NL, FI), ANY = любой лучший, 0 = ВЫКЛ > ").strip()).upper()


            CFG["auto_conn_cc"] = "" if v == "0" else ("ANY" if v == "ANY" else (v if len(v) == 2 and v.isalpha() else CFG.get("auto_conn_cc", "")))


            save_cfg()





def auto_connect_on_boot():


    cc_pref = CFG.get("auto_conn_cc", "")


    if not cc_pref or not os.path.exists("best_configs.txt"): return


    rows = [ln.strip() for ln in open("best_configs.txt", encoding="utf-8") if ln.strip()]


    for idx, ln in enumerate(rows):


        b, sc, cc, _, _, _ = parse_row_info(ln)


        if cc_pref == "ANY" or cc.split("+").__getitem__(0) == cc_pref:


            if connect_vpn(b, f"#{idx + 1} {sc}_{cc}"): break





def maybe_relaunch_admin(force_now: bool = False) -> bool:
    if os.name != "nt":
        return False
    if is_admin():
        return False
    if not force_now and not CFG.get("auto_admin", False):
        return False
    if not force_now and "--no-admin-relaunch" in sys.argv:
        return False
    try:
        fp = os.path.abspath(__file__)
        extra_args = [a for a in sys.argv if a != fp]
        if "--no-admin-relaunch" not in extra_args:
            extra_args.append("--no-admin-relaunch")
        quoted_args = " ".join(
            f'"{arg}"' if (" " in arg or not arg) else arg
            for arg in [fp] + extra_args
        )
        rc = ctypes.windll.shell32.ShellExecuteW(
            None,
            "runas",
            sys.executable,
            quoted_args,
            os.path.dirname(fp) or None,
            1,
        )
        if rc is not None and int(rc) > 32:
            os._exit(0)
        return False
    except Exception:
        return False


def _run_quick_integrity(fp: str, raw: bytes, src: str):
    import ast
    lines = src.splitlines()
    sha = hashlib.sha256(raw).hexdigest()[:24]
    print(f"  Файл: {fp}")
    print(f"  Строк: {len(lines)} | Размер: {len(raw) // 1024} KB | SHA-256: {sha}...")
    syntax_ok = False
    try:
        tree = ast.parse(src, filename=fp)
        compile(src, fp, "exec")
        syntax_ok = True
        print(f"  \033[92m[OK] Быстрая проверка: синтаксис и компиляция в норме ({len(tree.body)} верхних блоков){RST}")
    except SyntaxError as e:
        print(f"  \033[91m[ERR] Синтаксическая ошибка в строке {e.lineno}, поз. {e.offset}: {e.msg}{RST}")
    except Exception as e:
        print(f"  \033[91m[ERR] Ошибка компиляции: {e}{RST}")

    base_dir = os.path.dirname(fp)
    cfg_p = CFG_FILE if os.path.isabs(CFG_FILE) else os.path.join(base_dir, CFG_FILE)
    live_p = os.path.join(base_dir, "netpulse_liveness.json")
    cfg_st = "\033[92mOK\033[0m" if os.path.exists(cfg_p) else "\033[93mбудет создан при сохранении\033[0m"
    print(f"  Конфиг: {cfg_p} -> {cfg_st}")
    live_st = "\033[92mOK\033[0m" if os.path.exists(live_p) else "\033[93mпока пусто\033[0m"
    print(f"  История узлов: {live_p} -> {live_st}")
    adm_st = "\033[92mДА (ADMIN)\033[0m" if is_admin() else "\033[93mНЕТ (USER)\033[0m"
    aa_st = "\033[92mВКЛ\033[0m" if CFG.get("auto_admin", False) else "\033[90mВЫКЛ\033[0m"
    print(f"  Права администратора: {adm_st} | Авто-Админ: {aa_st}")
    return syntax_ok


def _run_full_integrity(fp: str, raw: bytes, src: str):
    import ast
    ok_quick = _run_quick_integrity(fp, raw, src)
    base_dir = os.path.dirname(fp)
    print(f"\n{CFG['color']}Полная проверка файлов проекта:{RST}")
    scanned_files = 0
    broken_files = 0
    for root_d, _, fnames in os.walk(base_dir):
        if any(skip in root_d.lower() for skip in ("__pycache__", ".git", ".venv", "venv", "_backups")):
            continue
        for fn in sorted(fnames):
            full_p = os.path.join(root_d, fn)
            rel_p = os.path.relpath(full_p, base_dir)
            scanned_files += 1
            try:
                f_sz = os.path.getsize(full_p)
                if fn.lower().endswith(".py"):
                    py_txt = Path(full_p).read_text(encoding="utf-8", errors="replace")
                    compile(py_txt, full_p, "exec")
                    print(f"  \033[92m[OK]\033[0m {rel_p:<44} ({f_sz // 1024} KB, PY OK)")
                elif fn.lower().endswith(".json"):
                    json.loads(Path(full_p).read_text(encoding="utf-8", errors="replace"))
                    print(f"  \033[92m[OK]\033[0m {rel_p:<44} ({f_sz} B, JSON OK)")
                else:
                    print(f"  \033[92m[OK]\033[0m {rel_p:<44} ({f_sz} B)")
            except Exception as e:
                broken_files += 1
                print(f"  \033[91m[ERR]\033[0m {rel_p:<44} -> {e}")

    print(f"\n{CFG['color']}Проверка функций и структуры AST:{RST}")
    func_lines = {}
    dup_funcs = []
    stub_funcs = []
    missing_req = []
    try:
        tree = ast.parse(src, filename=fp)
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                if node.name in func_lines:
                    dup_funcs.append((node.name, func_lines[node.name], node.lineno))
                else:
                    func_lines[node.name] = node.lineno
                body_stmts = node.body
                if len(body_stmts) == 1 and isinstance(body_stmts[0], ast.Pass) and node.name not in ("log_message",):
                    stub_funcs.append((node.name, node.lineno))
        print(f"  Всего функций в netpulse.py: {len(func_lines)} | Дублей имён: {len(dup_funcs)} | Pass-заглушек: {len(stub_funcs)}")
        req = [
            "is_admin", "load_cfg", "save_cfg", "find_cores", "download_cores",
            "parse_text", "build_out", "build_sb_out", "run_batch_group",
            "connect_vpn", "failover_loop", "manage_servers", "manage_sources",
            "download_music_by_query", "integrity_check_ui", "show_menu"
        ]
        missing_req = [fn for fn in req if fn not in func_lines]
        for fn in req:
            if fn in func_lines:
                print(f"  \033[92m[OK]\033[0m {fn:<24} -> строка {func_lines[fn]}")
            else:
                print(f"  \033[91m[MISSING]\033[0m {fn:<24} -> функция отсутствует!")
        if dup_funcs:
            print(f"  \033[93m[WARN] Переопределённые функции (последняя в файле выигрывает):{RST}")
            for d_name, first_l, last_l in dup_funcs[:12]:
                print(f"    - {d_name}: впервые строка {first_l}, переопределена на {last_l}")
        if stub_funcs:
            print(f"  \033[93m[WARN] Функции с пустым телом (только pass):{RST}")
            for s_name, s_l in stub_funcs[:12]:
                print(f"    - {s_name}: строка {s_l}")
    except Exception as e:
        print(f"  \033[91m[ERR] Ошибка разбора AST: {e}{RST}")
        missing_req = ["AST_ERROR"]

    x_b, s_b = find_cores()
    print(f"\n{CFG['color']}Внешние компоненты:{RST}")
    x_st = f"\033[92mOK\033[0m ({x_b})" if (x_b and os.path.exists(x_b)) else "\033[91mНЕ НАЙДЕН\033[0m"
    s_st = f"\033[92mOK\033[0m ({s_b})" if (s_b and os.path.exists(s_b)) else "\033[91mНЕ НАЙДЕН\033[0m"
    conf_w = UI_CACHE.get("conf_w", "")
    c_st = f"\033[93mЗапущен {conf_w}\033[0m" if conf_w else "\033[92mЧисто (сторонних VPN не найдено)\033[0m"
    print(f"  Xray-core: {x_st}\n  sing-box:  {s_st}\n  Конфликты: {c_st}")
    sum_ok = ok_quick and broken_files == 0 and not missing_req
    sum_st = "\033[92mOK\033[0m" if sum_ok else "\033[93mЕСТЬ ЗАМЕЧАНИЯ\033[0m"
    print(f"\n  Итог полной проверки: файлов {scanned_files}, ошибок файлов {broken_files}, отсутствующих ключевых функций {len(missing_req)}, статус: {sum_st}")


def integrity_check_ui(mode: str = None):
    c = CFG["color"]
    _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(CFG.get("color", "\033[96m")) if "_get_visual_colors" in globals() else (CFG["color"], CFG["color"], CFG["color"], "auto")

    os.system("cls" if os.name == "nt" else "clear")
    fp = os.path.abspath(__file__)
    raw = open(fp, "rb").read()
    src = raw.decode("utf-8", errors="replace")

    print(f"{c}{b_line('top', 74)}\n{box_row('ПРОВЕРКА ЦЕЛОСТНОСТИ • INTEGRITY DIAGNOSTIC', c)}\n{b_line('bot', 74)}{RST}")
    chosen = (mode or "").strip().lower()
    if chosen not in ("1", "2", "quick", "full"):
        print(f"  {c}1.{RST} Быстрая проверка (файл, конфиг, история узлов, синтаксис/компиляция)")
        print(f"  {c}2.{RST} Полная проверка (все файлы проекта, все функции, дубли/заглушки, ядра)")
        sel = input("\nВыберите режим [1=Быстрая, 2=Полная, Enter=Быстрая] > ").strip().lower()
        chosen = "full" if sel in ("2", "full", "полная") else "quick"

    if chosen in ("2", "full"):
        _run_full_integrity(fp, raw, src)
    else:
        _run_quick_integrity(fp, raw, src)

    input(f"\n{tr('back')}")
# --- NETPULSE FFMPEG CHECK & DOWNLOAD ---




BOOKMARKS_FILE = Path(__file__).resolve().with_name("bookmarks.json")
DEFAULT_BOOKMARKS = [
    {"title": "YouTube", "url": "https://www.youtube.com/"},
    {"title": "GitHub", "url": "https://github.com/"},
    {"title": "Hacker News", "url": "https://news.ycombinator.com/"},
]

def load_bookmarks():
    import json
    if not BOOKMARKS_FILE.exists():
        save_bookmarks(DEFAULT_BOOKMARKS)
        return list(DEFAULT_BOOKMARKS)
    try:
        data = json.loads(BOOKMARKS_FILE.read_text(encoding="utf-8"))
        if isinstance(data, list):
            clean = []
            for item in data:
                if isinstance(item, dict) and str(item.get("url") or "").strip():
                    u = str(item["url"]).strip()
                    t = str(item.get("title") or u).strip()
                    clean.append({"title": t, "url": u})
            return clean
    except Exception:
        pass
    return list(DEFAULT_BOOKMARKS)

def save_bookmarks(items):
    import json
    BOOKMARKS_FILE.write_text(
        json.dumps(items, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

def _verify_ffmpeg_bin(bin_path: str) -> bool:


    if not bin_path:


        return False


    try:


        res = subprocess.run(


            [bin_path, "-version"],


            capture_output=True,


            text=True,


            encoding="utf-8",


            errors="replace",


            timeout=6,


        )


        return res.returncode == 0 and ("ffmpeg version" in (res.stdout or "").lower())


    except Exception:


        return False





def _find_ffmpeg_candidate() -> str | None:


    found = shutil.which("ffmpeg")


    if found and _verify_ffmpeg_bin(found):


        return found


    base_dir = Path(__file__).resolve().parent


    candidates = [


        base_dir / "_tools" / "ffmpeg" / "bin" / "ffmpeg.exe",


        base_dir / "_tools" / "ffmpeg" / "ffmpeg.exe",


        Path("C:/ffmpeg/bin/ffmpeg.exe"),


    ]


    local_app = os.environ.get("LOCALAPPDATA", "")


    if local_app:


        candidates.extend(Path(local_app).glob("Microsoft/WinGet/Packages/**/ffmpeg.exe"))


        candidates.extend(Path(local_app).glob("Microsoft/WinGet/Links/ffmpeg.exe"))


    prog_data = os.environ.get("ProgramData", "")


    if prog_data:


        candidates.append(Path(prog_data) / "chocolatey/bin/ffmpeg.exe")


    for cand in candidates:


        if cand.is_file() and _verify_ffmpeg_bin(str(cand)):


            return str(cand)


    return None





def _download_and_install_ffmpeg() -> str | None:


    import urllib.request


    import zipfile





    tools_dir = Path(__file__).resolve().parent / "_tools"


    tools_dir.mkdir(parents=True, exist_ok=True)


    zip_path = tools_dir / "ffmpeg-release-essentials.zip"


    extract_dir = tools_dir / "ffmpeg_unpack"


    target_dir = tools_dir / "ffmpeg"


    urls = [


        "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip",


        "https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-win64-gpl.zip",


    ]


    for url in urls:


        try:


            print(f"[*] Скачиваю ffmpeg: {url}")


            req = urllib.request.Request(url, headers={"User-Agent": "NETPULSE/3.2"})


            with urllib.request.urlopen(req, timeout=60) as resp, open(zip_path, "wb") as out_f:


                while True:


                    chunk = resp.read(65536)


                    if not chunk:


                        break


                    out_f.write(chunk)


            if not zip_path.exists() or zip_path.stat().st_size < 10_000_000:


                continue


            if extract_dir.exists():


                shutil.rmtree(extract_dir, ignore_errors=True)


            with zipfile.ZipFile(zip_path, "r") as zf:


                zf.extractall(extract_dir)


            exe_matches = list(extract_dir.rglob("ffmpeg.exe"))


            if exe_matches:


                bin_parent = exe_matches[0].parent


                if target_dir.exists():


                    shutil.rmtree(target_dir, ignore_errors=True)


                shutil.copytree(bin_parent, target_dir)


                shutil.rmtree(extract_dir, ignore_errors=True)


                zip_path.unlink(missing_ok=True)


                installed_exe = str(target_dir / "ffmpeg.exe")


                if _verify_ffmpeg_bin(installed_exe):


                    return installed_exe


        except Exception as e:


            dev_log(f"ffmpeg download error ({url}): {e}")


    winget_bin = shutil.which("winget")


    if winget_bin:


        try:


            print("[*] Пробую установить через winget (Gyan.FFmpeg)...")


            subprocess.run(


                [winget_bin, "install", "--id", "Gyan.FFmpeg", "-e", "--accept-package-agreements", "--accept-source-agreements"],


                timeout=180,


                check=False,


            )


            return _find_ffmpeg_candidate()


        except Exception as e:


            dev_log(f"winget ffmpeg error: {e}")


    return None





def ensure_ffmpeg(interactive: bool = True) -> str | None:


    bin_path = _find_ffmpeg_candidate()


    if bin_path:


        return bin_path


    if not interactive:


        return None


    ans = input("[!] ffmpeg не найден или повреждён. Скачать и установить сейчас? [y/N]: ").strip().lower()


    if ans in ("y", "yes", "д", "да"):


        installed = _download_and_install_ffmpeg()


        if installed:


            print(f"[+] ffmpeg готов и проверен: {installed}")


            return installed


        print("[!] Не удалось автоматически скачать или проверить ffmpeg.")


    return None





def dev_log(msg):


    if CFG.get("dev_mode", False):


        try:


            with LOG_LOCK:


                VPN_LOG.append(f"[DEV] {msg}")


        except Exception:


            pass





def _safe_dest_path(folder: Path, filename: str) -> Path:


    clean_name = Path(filename).name or "downloaded_file"


    dest = folder / clean_name


    if not dest.exists():


        return dest


    stem = dest.stem


    suffix = dest.suffix


    idx = 1


    while True:


        candidate = folder / f"{stem}_{idx}{suffix}"


        if not candidate.exists():


            return candidate


        idx += 1





def file_share_and_update_ui():


    c = CFG.get("color", "")


    os.system("cls" if os.name == "nt" else "clear")


    print(f"{c}=== ОБМЕН ФАЙЛАМИ И БЕЗОПАСНОЕ ОБНОВЛЕНИЕ ==={RST}")


    print("  1. Скачать файл по HTTP/HTTPS-ссылке в папку _shared")


    print("  2. Безопасно обновить netpulse.py из файла или URL (с бэкапом)")


    print("  0. Назад")


    choice = input("\n> ").strip()


    if choice == "0" or not choice:


        return


    shared_dir = Path("netpulse.py").resolve().parent / "_shared"


    shared_dir.mkdir(parents=True, exist_ok=True)


    if choice == "1":


        url = input("Введите HTTP/HTTPS-ссылку на файл: ").strip()


        if not (url.startswith("http://") or url.startswith("https://")):


            print("[!] Нужна ссылка, начинающаяся с http:// или https://")


            play_event_sound("done")
            input("Enter для возврата...")


            return


        custom_name = input("Имя файла [Enter = определить из ссылки]: ").strip()


        req = urllib.request.Request(url, headers={"User-Agent": "NETPULSE-V3.2"})


        try:


            with urllib.request.urlopen(req, timeout=20) as resp:


                data = resp.read()


                url_name = Path(urllib.parse.urlparse(url).path).name


                dest = _safe_dest_path(shared_dir, custom_name or url_name or "shared_item.bin")


                dest.write_bytes(data)


                print(f"[+] Сохранено: {dest} ({len(data)} Б)")


        except Exception as exc:


            print(f"[!] Ошибка загрузки: {exc}")


        input("Enter для возврата...")


    elif choice == "2":


        source = input("Путь к новому netpulse.py или HTTP/HTTPS-ссылка: ").strip().strip("\"\x27\"")


        if not source:


            return


        try:


            if source.startswith("http://") or source.startswith("https://"):


                req = urllib.request.Request(source, headers={"User-Agent": "NETPULSE-V3.2"})


                with urllib.request.urlopen(req, timeout=20) as resp:


                    new_bytes = resp.read()


            else:


                src_path = Path(source)


                if not src_path.is_file():


                    print("[!] Файл не найден.")


                    input("Enter для возврата...")


                    return


                new_bytes = src_path.read_bytes()


            if not new_bytes or len(new_bytes) < 100:


                print("[!] Файл обновления пустой или подозрительно мал. Отмена.")


                input("Enter для возврата...")


                return


            text_preview = new_bytes.decode("utf-8", errors="replace")


            compile(text_preview, "<netpulse_update>", "exec")


        except SyntaxError as syn_err:


            print(f"[!] Обновление содержит синтаксическую ошибку: {syn_err}. Отмена.")


            input("Enter для возврата...")


            return


        except Exception as exc:


            print(f"[!] Не удалось прочитать или проверить обновление: {exc}")


            input("Enter для возврата...")


            return





        target_script = Path("netpulse.py").resolve()


        stamp = time.strftime("%Y%m%d_%H%M%S")


        backup_path = target_script.parent / f"netpulse.bak_update_{stamp}.py"


        print(f"[*] Кандидат прошёл проверку синтаксиса ({len(new_bytes)} Б).")


        print(f"[*] Перед заменой будет создана резервная копия: {backup_path.name}")


        confirm = input("Применить обновление netpulse.py? [y/Н/N]: ").strip().lower()


        if "ru2en" in globals():


            confirm = ru2en(confirm).strip().lower()


        if confirm not in ("y", "yes", "д", "да", "н"):


            print("[*] Обновление отменено. Текущий скрипт не изменён.")


            input("Enter для возврата...")


            return


        backup_path.write_bytes(target_script.read_bytes())


        target_script.write_bytes(new_bytes)


        dev_log(f"Обновлён netpulse.py, бэкап: {backup_path.name}")


        print(f"[+] Обновление применено! Бэкап сохранён: {backup_path}")


        input("Enter для возврата...")





def _scan_installed_apps(query: str = ""):


        roots = [


            Path(os.environ.get("ProgramFiles", r"C:\Program Files")),


            Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")),


            Path(os.environ.get("LOCALAPPDATA", "")) / "Programs",


        ]


        found = []


        seen = set()


        q = query.strip().lower()


        for root in roots:


            if not root or not root.exists():


                continue


            try:


                for item in root.rglob("*.exe"):


                    low = item.name.lower()


                    if any(skip in low for skip in ("unins", "setup", "update", "crash", "helper", "redist")):


                        continue


                    if q and q not in low and q not in str(item.parent).lower():


                        continue


                    key = str(item).lower()


                    if key not in seen:


                        seen.add(key)


                        found.append({"name": item.name, "path": str(item)})


                    if len(found) >= 60:


                        return found


            except Exception:


                continue


        return found





def split_tunnel_ui():


        c = CFG.get("color", "")


        base_dir = Path("netpulse.py").resolve().parent


        st_file = base_dir / "_split_tunnel.json"


        rules = {"bypass": [], "vpn": []}


        if st_file.exists():


            try:


                loaded = json.loads(st_file.read_text(encoding="utf-8"))


                if isinstance(loaded, dict):


                    rules["bypass"] = list(loaded.get("bypass", []))


                    rules["vpn"] = list(loaded.get("vpn", []))


            except Exception:


                pass





        while True:


            os.system("cls" if os.name == "nt" else "clear")


            print(f"{c}=== ПОИСК ПРОГРАММ И SPLIT TUNNELING ==={RST}")


            print(f"  В обход VPN (напрямую): {len(rules['bypass'])} | Через VPN: {len(rules['vpn'])}")


            print("  1. Найти программы на ПК (с подтверждением доступа) и добавить в правило")


            print("  2. Показать текущие правила Split Tunneling")


            print("  3. Экспортировать правила для sing-box / Nekoray (_split_tunnel_singbox.json)")


            print("  4. Очистить правила Split Tunneling")


            print("  0. Назад")


            ch = input("\n> ").strip()


            if ch == "0" or not ch:


                break


            elif ch == "1":


                confirm = input("Разрешить сканирование папок программ (Program Files / AppData)? [y/Н/N]: ").strip().lower()


                if "ru2en" in globals():


                    confirm = ru2en(confirm).strip().lower()


                if confirm not in ("y", "yes", "д", "да", "н"):


                    print("[*] Доступ не подтверждён. Поиск отменён.")


                    time.sleep(0.9)


                    continue


                flt = input("Фильтр по названию (например chrome, discord, steam или Enter = все): ").strip()


                print("[*] Идёт поиск программ...")


                apps = _scan_installed_apps(flt)


                if not apps:


                    print("[!] Программы по запросу не найдены.")


                    input("Enter для возврата...")


                    continue


                for idx, app in enumerate(apps, 1):


                    print(f"  [{idx:2d}] {app['name']}  ->  {app['path']}")


                raw_nums = input("\nНомера через запятую (или Enter для отмены): ").strip()


                if not raw_nums:


                    continue


                picked = []


                for part in raw_nums.split(","):


                    part = part.strip()


                    if part.isdigit():


                        num = int(part)


                        if 1 <= num <= len(apps):


                            picked.append(apps[num - 1])


                if not picked:


                    continue


                print("Режим маршрутизации для выбранных программ:")


                print("  1 — В обход VPN (напрямую через провайдера)")


                print("  2 — Строго через VPN")


                mode = input("Выбор > ").strip()


                target_key = "bypass" if mode == "1" else ("vpn" if mode == "2" else "")


                if not target_key:


                    continue


                other_key = "vpn" if target_key == "bypass" else "bypass"


                for item in picked:


                    rules[other_key] = [x for x in rules[other_key] if x.get("path") != item["path"]]


                    if not any(x.get("path") == item["path"] for x in rules[target_key]):


                        rules[target_key].append(item)


                st_file.write_text(json.dumps(rules, ensure_ascii=False, indent=2), encoding="utf-8")


                print(f"[+] Сохранено в {st_file.name}: добавлено {len(picked)} шт.")


                input("Enter для продолжения...")


            elif ch == "2":


                print("\n--- В ОБХОД VPN (DIRECT) ---")


                for x in rules["bypass"] or [{"name": "(пусто)", "path": ""}]:


                    print(f"  • {x['name']} {x['path']}")


                print("\n--- ЧЕРЕЗ VPN (PROXY) ---")


                for x in rules["vpn"] or [{"name": "(пусто)", "path": ""}]:


                    print(f"  • {x['name']} {x['path']}")


                input("\nEnter для возврата...")


            elif ch == "3":


                out_path = base_dir / "_split_tunnel_singbox.json"


                sb_rules = []


                if rules["bypass"]:


                    sb_rules.append({


                        "process_name": sorted({x["name"] for x in rules["bypass"]}),


                        "outbound": "direct"


                    })


                if rules["vpn"]:


                    sb_rules.append({


                        "process_name": sorted({x["name"] for x in rules["vpn"]}),


                        "outbound": "proxy"


                    })


                out_path.write_text(json.dumps({"route": {"rules": sb_rules}}, ensure_ascii=False, indent=2), encoding="utf-8")


                print(f"[+] Готовый фрагмент маршрутизации sing-box сохранён: {out_path}")


                input("Enter для возврата...")


            elif ch == "4":


                rules = {"bypass": [], "vpn": []}


                st_file.write_text(json.dumps(rules, ensure_ascii=False, indent=2), encoding="utf-8")


                print("[*] Правила Split Tunneling очищены.")


                time.sleep(0.8)





def play_event_sound(event: str = "done"):


    mode = str(CFG.get("sound_mode", "classic")).lower()


    if mode == "silent":


        return


    def _worker():


        try:


            if mode == "soft":


                seq = [(440, 90), (554, 110)] if event != "warn" else [(440, 120), (392, 140)]


            elif mode == "retro":


                seq = [(587, 70), (784, 70), (988, 120)] if event != "warn" else [(330, 90), (262, 130)]


            else:


                seq = [(660, 100), (880, 140)] if event != "warn" else [(480, 120), (360, 150)]


            for freq, dur in seq:


                None


        except Exception:


            pass


    try:


        threading.Thread(target=_worker, daemon=True).start()


    except Exception:


        pass





def sound_modes_ui():


    c = CFG.get("color", "")


    modes = ["silent", "classic", "soft", "retro"]


    while True:


        os.system("cls" if os.name == "nt" else "clear")


        cur = str(CFG.get("sound_mode", "classic")).lower()


        print(f"{c}=== РЕЖИМЫ ЗВУЧАНИЯ ==={RST}")


        print(f"  Текущий режим: {c}{cur}{RST}")


        print("  1. silent (без звука)")


        print("  2. classic (классический сигнал)")


        print("  3. soft (мягкий сигнал)")


        print("  4. retro (ретро-сигнал)")


        print("  5. Проверить текущий звук")


        print("  0. Назад")


        ch = input("\n> ").strip()


        if ch == "0" or not ch:


            break


        elif ch in ("1", "2", "3", "4"):


            CFG["sound_mode"] = modes[int(ch) - 1]


            save_cfg()


            play_event_sound("done")


            print(f"[+] Режим звучания сохранён: {CFG['sound_mode']}")


            time.sleep(0.7)


        elif ch == "5":


            play_event_sound("done")


            time.sleep(0.4)





_ZAPRET_STOPPED_ITEMS = []





def _detect_zapret_status():


    procs = []


    services = []


    try:


        out = subprocess.check_output(


            ["tasklist", "/FO", "CSV", "/NH"],


            text=True, encoding="utf-8", errors="ignore"


        )


        for line in out.splitlines():


            low = line.lower()


            if "winws" in low or "zapret" in low:


                name = line.split(",")[0].strip().strip("\"")


                if name and name not in procs:


                    procs.append(name)


    except Exception:


        pass


    for svc in ("zapret", "winws", "WinDivert", "WinDivert14"):


        try:


            res = subprocess.run(


                ["sc", "query", svc],


                capture_output=True, text=True, encoding="utf-8", errors="ignore", timeout=4


            )


            if res.returncode == 0 and "RUNNING" in res.stdout.upper():


                services.append(svc)


        except Exception:


            pass


    return {"procs": procs, "services": services}





def zapret_manager_ui():


    global _ZAPRET_STOPPED_ITEMS


    c = CFG.get("color", "")


    while True:


        os.system("cls" if os.name == "nt" else "clear")


        st = _detect_zapret_status()


        print(f"{c}=== ZAPRET И ДРАЙВЕР (КОНТРОЛЬ НА ВРЕМЯ NETPULSE) ==={RST}")


        print(f"  Процессы zapret/winws: {st['procs'] or 'не найдены'}")


        print(f"  Активные службы/драйверы: {st['services'] or 'не найдены'}")


        print(f"  Остановлено через NETPULSE: {_ZAPRET_STOPPED_ITEMS or 'нет'}")


        print("  1. Временно закрыть zapret и остановить службы/драйвер на время работы NETPULSE")


        print("  2. Вернуть/запустить ранее остановленные службы zapret")


        print("  0. Назад")


        ch = input("\n> ").strip()


        if ch == "0" or not ch:


            break


        elif ch == "1":


            confirm = input("Закрыть zapret/winws и остановить службы/драйвер сейчас? [y/Н/N]: ").strip().lower()


            if "ru2en" in globals():


                confirm = ru2en(confirm).strip().lower()


            if confirm not in ("y", "yes", "д", "да", "н"):


                print("[*] Действие отменено.")


                time.sleep(0.7)


                continue


            stopped = []


            for p_name in st["procs"]:


                subprocess.run(["taskkill", "/F", "/IM", p_name], capture_output=True, text=True)


                stopped.append(f"proc:{p_name}")


            for s_name in st["services"]:


                subprocess.run(["sc", "stop", s_name], capture_output=True, text=True)


                stopped.append(f"svc:{s_name}")


            _ZAPRET_STOPPED_ITEMS = stopped


            dev_log(f"Остановлены элементы zapret: {stopped}")


            print(f"[+] Выполнено. Остановлено: {stopped or ['ничего не было запущено']}")


            input("Enter для возврата...")


        elif ch == "2":


            restored = []


            for item in _ZAPRET_STOPPED_ITEMS:


                if item.startswith("svc:"):


                    s_name = item.split(":", 1)[1]


                    subprocess.run(["sc", "start", s_name], capture_output=True, text=True)


                    restored.append(s_name)


            _ZAPRET_STOPPED_ITEMS = []


            print(f"[+] Попытка запуска служб: {restored or ['нет сохранённых служб']}")


            input("Enter для возврата...")





def _scan_game_exes(folder: Path, query: str = ""):


    found = []


    q = query.strip().lower()


    if not folder.exists():


        return found


    try:


        for exe in folder.rglob("*.exe"):


            low = exe.name.lower()


            if any(bad in low for bad in ("unins", "setup", "install", "crash", "unitycrash", "ue4prereq", "vc_redist", "dxsetup", "updater")):


                continue


            if q and q not in low and q not in str(exe.parent).lower():


                continue


            found.append({"title": exe.stem, "path": str(exe)})


            if len(found) >= 80:


                break


    except Exception:


        pass


    return found





def games_library_ui():


    c = CFG.get("color", "")


    lib_path = Path("netpulse.py").resolve().parent / "_games_library.json"


    games = []


    if lib_path.exists():


        try:


            data = json.loads(lib_path.read_text(encoding="utf-8"))


            if isinstance(data, list):


                games = data


        except Exception:


            pass





    def _save_games():


        lib_path.write_text(json.dumps(games, ensure_ascii=False, indent=2), encoding="utf-8")





    while True:


        os.system("cls" if os.name == "nt" else "clear")


        print(f"{c}=== БИБЛИОТЕКА ИГР ({len(games)}) ==={RST}")


        for idx, g in enumerate(games, 1):


            print(f"  [{idx}] {g.get('title', 'Игра')} -> {g.get('path', '')}")


        print("\n  A. Добавить игру по пути к .exe")


        print("  S. Сканировать папку на .exe файлы")


        print("  R. Запустить игру по номеру")


        print("  D. Удалить игру из библиотеки по номеру")


        print("  0. Назад")


        ch = input("\n> ").strip().lower()


        if "ru2en" in globals():


            ch = ru2en(ch).strip().lower()


        if ch == "0" or not ch:


            break


        elif ch == "a":


            raw_p = input("Путь к .exe игры: ").strip().strip("\"\x27\"")


            ep = Path(raw_p)


            if not ep.is_file() or ep.suffix.lower() != ".exe":


                print("[!] Укажите корректный путь к .exe файлу.")


                input("Enter для возврата...")


                continue


            title = input(f"Название игры [Enter = {ep.stem}]: ").strip() or ep.stem


            if not any(x.get("path") == str(ep) for x in games):


                games.append({"title": title, "path": str(ep)})


                _save_games()


                print(f"[+] Добавлено: {title}")


            else:


                print("[*] Эта игра уже есть в библиотеке.")


            time.sleep(0.8)


        elif ch == "s":


            raw_d = input("Папка для сканирования на .exe [Enter = C:\\Games]: ").strip().strip("\"\x27\"") or r"C:\Games"


            flt = input("Фильтр по названию (или Enter = все): ").strip()


            found = _scan_game_exes(Path(raw_d), flt)


            if not found:


                print("[!] Подходящих .exe файлов не найдено.")


                input("Enter для возврата...")


                continue


            for i, item in enumerate(found, 1):


                print(f"  [{i:2d}] {item['title']} ({item['path']})")


            nums = input("\nНомера через запятую для добавления (или Enter): ").strip()


            added = 0


            for part in nums.split(","):


                part = part.strip()


                if part.isdigit():


                    idx_n = int(part)


                    if 1 <= idx_n <= len(found):


                        cand = found[idx_n - 1]


                        if not any(x.get("path") == cand["path"] for x in games):


                            games.append(cand)


                            added += 1


            if added:


                _save_games()


            print(f"[+] Добавлено игр: {added}")


            input("Enter для возврата...")


        elif ch == "r":


            num_s = input("Номер игры для запуска: ").strip()


            if num_s.isdigit() and 1 <= int(num_s) <= len(games):


                target = Path(games[int(num_s) - 1]["path"])


                if target.is_file():


                    subprocess.Popen([str(target)], cwd=str(target.parent))


                    play_event_sound("done")


                    print(f"[+] Запущено: {target.name}")


                else:


                    print("[!] Файл игры не найден на диске.")


                time.sleep(0.9)


        elif ch == "d":


            num_s = input("Номер игры для удаления из списка: ").strip()


            if num_s.isdigit() and 1 <= int(num_s) <= len(games):


                removed = games.pop(int(num_s) - 1)


                _save_games()


                print(f"[*] Удалено из библиотеки: {removed.get('title')}")


                time.sleep(0.8)





def _apply_safe_autopatch(patch_id: str, script_path: Path):


    original_bytes = script_path.read_bytes()


    stamp = time.strftime("%Y%m%d_%H%M%S")


    bak_path = script_path.parent / f"netpulse.bak_autopatch_{stamp}.py"


    bak_path.write_bytes(original_bytes)


    text = original_bytes.decode("utf-8")


    changed = False


    desc = ""


    if patch_id == "1":


        desc = "Нормализация раскладки (ru2en) для подтверждений y/Н/д"



        needle = 'if confirm not in ("y", "yes", "д", "да", "н"):'


        if "ru2en" in text and needle in text:


            lines_t = text.splitlines(keepends=True)


            out_t = []


            for idx_l, ln in enumerate(lines_t):


                if needle in ln:


                    prev_ln = lines_t[idx_l - 1] if idx_l > 0 else ""


                    if "ru2en(confirm)" not in prev_ln:


                        indent = ln[:len(ln) - len(ln.lstrip(" "))]


                        out_t.append(f"{indent}confirm = ru2en(confirm).strip().lower()\n")


                        changed = True


                out_t.append(ln)


            if changed:


                text = "".join(out_t)


    elif patch_id == "2":


        desc = "Звуковое уведомление при завершении сканирования/обновления"


        old = 'input("Enter для возврата...")'


        if "play_event_sound" in text and old in text:


            lines_t = text.splitlines(keepends=True)


            out_t = []


            added_snd = False


            for ln in lines_t:


                if 'input("Enter для возврата...")' in ln and not added_snd:


                    indent = ln[:len(ln) - len(ln.lstrip(" "))]


                    out_t.append(f'{indent}play_event_sound("done")\n')


                    added_snd = True


                out_t.append(ln)


            if added_snd:


                text = "".join(out_t)


                changed = True


    elif patch_id == "3":


        desc = "Проверка целостности и авто-восстановление ключей CFG по умолчанию"


        if "def save_cfg(" in text and 'CFG.setdefault("sound_mode", "classic")' not in text:


            text = text.replace(


                "def save_cfg(",


                'def _ensure_cfg_defaults():\n    if isinstance(CFG, dict):\n        CFG.setdefault("sound_mode", "classic")\n        CFG.setdefault("dev_mode", False)\n\ndef save_cfg(',


                1,


            )


            changed = True


    if not changed:


        return True, bak_path, f"Патч ({desc}) не требовался или уже применён. Бэкап создан: {bak_path.name}"


    try:


        compile(text, str(script_path), "exec")


        script_path.write_text(text, encoding="utf-8")


        compile(script_path.read_text(encoding="utf-8"), str(script_path), "exec")


        return True, bak_path, f"Успешно применён патч: {desc}. Бэкап: {bak_path.name}"


    except Exception as exc:


        script_path.write_bytes(original_bytes)


        return False, bak_path, f"Патч вызвал ошибку ({exc}) -> выполнен автооткат из {bak_path.name}!"





def auto_patch_ui():


    c = CFG.get("color", "")


    script_path = Path("netpulse.py").resolve()


    while True:


        os.system("cls" if os.name == "nt" else "clear")


        print(f"{c}=== АВТО-ПАТЧ С БЭКАПОМ И АВТООТКАТОМ ==={RST}")


        print("  1. Нормализовать раскладку (ru2en) в подтверждениях")


        print("  2. Добавить звуковой сигнал перед возвратом в меню")


        print("  3. Добавить хелпер дефолтных ключей CFG")


        print("  0. Назад")


        ch = input("\n> ").strip()


        if ch == "0" or not ch:


            break


        if ch in ("1", "2", "3"):


            ok, bak, msg = _apply_safe_autopatch(ch, script_path)


            dev_log(msg)


            print(f"{'[+]' if ok else '[!]'} {msg}")


            input("Enter для возврата...")





def server_security_check_ui():


    c = CFG.get("color", "")


    os.system("cls" if os.name == "nt" else "clear")


    print(f"{c}=== ПРОВЕРКА СЕРВЕРА / СОЕДИНЕНИЯ И ПОДОЗРИТЕЛЬНЫХ ПРИЗНАКОВ ==={RST}")


    target = input("Введите URL (http/https), хост[:порт] или локальную папку сервера: ").strip().strip('"\'')


    if not target:


        return


    p_local = Path(target)


    if p_local.exists() and p_local.is_dir():


        suspicious = []


        scanned = 0


        for f in p_local.rglob("*"):


            if not f.is_file():


                continue


            scanned += 1


            reasons = []


            low = f.name.lower()


            if len(f.suffixes) >= 2 and low.endswith((".exe", ".bat", ".cmd", ".ps1", ".vbs", ".js")):


                reasons.append("двойное расширение исполняемого файла")


            if f.suffix.lower() in (".ps1", ".bat", ".cmd", ".vbs", ".py", ".sh"):


                try:


                    txt = f.read_text(encoding="utf-8", errors="ignore").lower()


                    for sig in ("frombase64string", "invoke-expression", "downloadstring", "curl ", "wget ", "nc -e"):


                        if sig in txt:


                            reasons.append(f"подозрительная строка: {sig}")


                except Exception:


                    pass


            if reasons:


                suspicious.append((str(f), ", ".join(reasons)))


        print(f"\nПроверено файлов в папке: {scanned} | Находок: {len(suspicious)}")


        for fp, rsn in suspicious[:25]:


            print(f"  [!] {fp} -> {rsn}")


        input("\nEnter для возврата...")


        return


    url = target if (target.startswith("http://") or target.startswith("https://")) else f"http://{target}"


    parsed = urllib.parse.urlparse(url)


    is_plain_http = (parsed.scheme.lower() == "http")


    print(f"\nЦель: {url}")


    print(f"  Шифрование канала: {'ОТКРЫТЫЙ HTTP (трафик не зашифрован!)' if is_plain_http else 'HTTPS (TLS)'}")


    try:


        req = urllib.request.Request(url, headers={"User-Agent": "NETPULSE-SecurityCheck/3.2"})


        with urllib.request.urlopen(req, timeout=8) as resp:


            status = getattr(resp, "status", 200)


            headers = dict(resp.headers.items())


            body_sample = resp.read(16384).decode("utf-8", errors="ignore").lower()


            print(f"  HTTP статус: {status}")


            if "index of /" in body_sample or "<title>directory listing" in body_sample:


                print("  [!] Обнаружен открытый листинг директорий (Index of /).")


            found_sigs = [s for s in ("eval(", "base64_decode", "fromcharcode", "powershell", "cmd.exe", "xmr", "xmrig") if s in body_sample]


            if found_sigs:


                print(f"  [!] Подозрительные сигнатуры в ответе: {found_sigs}")


            else:


                print("  [+] Явных подозрительных сигнатур в первых 16 КБ ответа не найдено.")


            print(f"  Заголовки сервера: Server={headers.get('Server', 'не указан')}, Content-Type={headers.get('Content-Type', 'не указан')}")


    except Exception as exc:


        print(f"  [!] Ошибка подключения/проверки: {exc}")


    input("\nEnter для возврата...")





def _inspect_vpn_uri_weaknesses(uri: str):
    weaknesses = []
    u = uri.strip()
    low = u.lower()
    scheme = low.split("://", 1)[0] if "://" in low else ""
    if scheme in ("vmess", "vless", "trojan", "ss", "hysteria2", "hy2", "tuic"):
        if "allowinsecure=1" in low or "insecure=true" in low:
            weaknesses.append("включён allowInsecure / insecure (риск MITM)")
        if scheme == "vless":
            if "security=none" in low or ("security=" not in low):
                weaknesses.append("VLESS без TLS/Reality (security=none или не задан)")
            if "security=reality" in low and ("pbk=" not in low or "sni=" not in low):
                weaknesses.append("VLESS Reality без pbk или sni")
        elif scheme == "vmess":
            if "\"tls\":\"\"" in u or "\"tls\":\"none\"" in u or ("tls" not in low and "security=tls" not in low):
                weaknesses.append("VMess без явного TLS")
        elif scheme == "ss":
            for weak_c in ("none", "rc4", "rc4-md5", "aes-128-cfb", "aes-192-cfb", "aes-256-cfb", "chacha20-ietf"):
                if f":{weak_c}@" in low or f"method={weak_c}" in low or f"cipher={weak_c}" in low:
                    weaknesses.append(f"слабый шифр Shadowsocks ({weak_c})")
                    break
    else:
        weaknesses.append(f"нестандартная/непроверенная схема ({scheme or "unknown"})")
    try:
        if "parse_row_info" in globals():
            _, _, _, ms, spd, _ = parse_row_info(u)
            if isinstance(ms, (int, float)) and ms > 800:
                weaknesses.append(f"высокий пинг ({int(ms)} мс)")
            if isinstance(spd, (int, float)) and spd <= 0:
                weaknesses.append("не измерена / нулевая скорость")
    except Exception:
        pass
    return weaknesses

def vpn_servers_weakness_ui():
    c = CFG.get("color", "")
    os.system("cls" if os.name == "nt" else "clear")
    print(f"{c}=== ПРОВЕРКА VPN-СЕРВЕРОВ ИЗ SERVER MANAGER НА СЛАБОСТИ ==={RST}")
    cfg_file = Path("best_configs.txt")
    if not cfg_file.exists():
        print("[!] Файл best_configs.txt не найден. Сначала выполните сканирование или импорт серверов.")
        input("\nEnter для возврата...")
        return
    rows = [ln.strip() for ln in cfg_file.read_text(encoding="utf-8", errors="ignore").splitlines() if ln.strip()]
    if not rows:
        print("[!] Список серверов в best_configs.txt пуст.")
        input("\nEnter для возврата...")
        return
    only_weak = input("Показывать только конфиги со слабостями? [Y/n]: ").strip().lower() not in ("n", "no", "н", "нет")
    weak_count = 0
    shown = 0
    print(f"\nВсего серверов в менеджере: {len(rows)}\n")
    for idx, ln in enumerate(rows, 1):
        try:
            base = ln.split("#", 1)[0].strip()
            host_lbl = base[:48]
            if "get_hp" in globals():
                _, h, prt = get_hp(base)
                if h:
                    host_lbl = f"{h}:{prt}" if prt else str(h)
        except Exception:
            host_lbl = ln[:48]
        issues = _inspect_vpn_uri_weaknesses(ln)
        if issues:
            weak_count += 1
        if only_weak and not issues:
            continue
        if shown < 35:
            shown += 1
            if issues:
                print(f"  [!] #{idx} {host_lbl} -> {chr(59).join(chr(32) + x if i else x for i, x in enumerate(issues))}")
            else:
                print(f"  [+] #{idx} {host_lbl} -> явных слабостей не найдено")
    print(f"\nИтого: {weak_count} из {len(rows)} серверов имеют замечания/слабости.")
    if "dev_log" in globals():
        dev_log(f"Проверка слабостей VPN: {weak_count}/{len(rows)} с замечаниями")
    input("\nEnter для возврата...")

def _is_critical_weakness(issues):
    if not issues: return False
    crit = ("allowinsecure", "insecure", "без tls", "слабый шифр", "нулевая скорость")
    return any(m in str(x).lower() for x in issues for m in crit)

def vpn_configs_autoclean_ui():
    c = CFG.get("color", "")
    os.system("cls" if os.name == "nt" else "clear")
    print(f"{c}=== АВТО-ОЧИСТКА BEST_CONFIGS.TXT С БЭКАПОМ ==={RST}")
    cfg_file = Path("best_configs.txt")
    if not cfg_file.exists():
        print("[!] Файл best_configs.txt не найден.")
        input("\nEnter для возврата...")
        return
    rows = [ln.strip() for ln in cfg_file.read_text(encoding="utf-8", errors="ignore").splitlines() if ln.strip()]
    if not rows:
        print("[!] Файл best_configs.txt пуст.")
        input("\nEnter для возврата...")
        return
    mode = input("Режим: [1] только критические (по умолч.), [2] любые замечания: ").strip()
    strict_all = (mode == "2")
    bak_name = f"best_configs.bak_{time.strftime('%Y%m%d_%H%M%S')}.txt"
    Path(bak_name).write_text(chr(10).join(rows) + chr(10), encoding="utf-8")
    kept, removed = [], []
    for ln in rows:
        if "_inspect_vpn_uri_weaknesses" in globals(): issues = _inspect_vpn_uri_weaknesses(ln)
        else:
            low = ln.lower(); issues = []
            if "allowinsecure=1" in low or "insecure=true" in low: issues.append("allowinsecure")
            for wc in ("none", "rc4", "rc4-md5", "aes-128-cfb", "aes-192-cfb", "aes-256-cfb", "chacha20-ietf"):
                if f":{wc}@" in low or f"method={wc}" in low: issues.append(f"слабый шифр {wc}"); break
        if (bool(issues) if strict_all else _is_critical_weakness(issues)): removed.append(ln)
        else: kept.append(ln)
    cfg_file.write_text((chr(10).join(kept) + chr(10)) if kept else "", encoding="utf-8")
    print(f"\n[OK] Бэкап: {bak_name} | Оставлено: {len(kept)} | Отсеяно: {len(removed)}")
    if "dev_log" in globals(): dev_log(f"Авто-очистка best_configs.txt: оставлено {len(kept)}, удалено {len(removed)}")
    input("\nEnter для возврата...")
def vpn_dns_ip_leak_ui():
    import json, socket, urllib.request
    c = CFG.get("color", "")
    os.system("cls" if os.name == "nt" else "clear")
    print(f"{c}=== ПРОВЕРКА ВНЕШНЕГО IP, СТРАНЫ И УТЕЧЕК DNS ==={RST}")
    ip, country, org = "н/д", "н/д", "н/д"
    try:
        req = urllib.request.Request("https://ipinfo.io/json", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=6) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="ignore"))
            ip = data.get("ip") or ip
            country = data.get("country") or country
            org = data.get("org") or org
    except Exception as e:
        print(f"[!] Не удалось получить данные IP/страны: {e}")
    local_ips = []
    try:
        infos = socket.getaddrinfo("cloudflare.com", 443, type=socket.SOCK_STREAM)
        for item in infos:
            addr = item[4][0]
            if addr not in local_ips: local_ips.append(addr)
    except Exception as e:
        print(f"[!] Ошибка локального DNS-запроса: {e}")
    doh_ips = []
    try:
        doh_url = "https://cloudflare-dns.com/dns-query?name=cloudflare.com&type=A"
        req2 = urllib.request.Request(doh_url, headers={"accept": "application/dns-json"})
        with urllib.request.urlopen(req2, timeout=6) as resp2:
            d2 = json.loads(resp2.read().decode("utf-8", errors="ignore"))
            for ans in d2.get("Answer", []):
                if ans.get("type") == 1 and ans.get("data"):
                    if ans["data"] not in doh_ips: doh_ips.append(ans["data"])
    except Exception as e:
        print(f"[!] Ошибка сверки через DoH: {e}")
    print(f"\nВнешний IP : {ip}")
    print(f"Страна     : {country}")
    print(f"Провайдер  : {org}")
    print(f"Локальный A: " + (", ".join(local_ips) if local_ips else "нет"))
    print(f"DoH A      : " + (", ".join(doh_ips) if doh_ips else "нет"))
    if local_ips and doh_ips and set(local_ips).isdisjoint(set(doh_ips)):
        print("[!] Возможная утечка или подмена DNS: ответы локального резолвера и DoH не совпадают.")
    elif local_ips and doh_ips:
        print("[OK] A-записи совпадают с ответом DoH.")
    if "dev_log" in globals(): dev_log(f"Проверка IP/DNS: IP={ip}, страна={country}, local={local_ips}, doh={doh_ips}")
    input("\nEnter для возврата...")
def dev_mode_ui():


    c = CFG["color"]
    _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(CFG.get("color", "\033[96m")) if "_get_visual_colors" in globals() else (CFG["color"], CFG["color"], CFG["color"], "auto")



    while True:


        os.system("cls" if os.name == "nt" else "clear")


        st = "ВКЛ" if CFG.get("dev_mode", False) else "ВЫКЛ"


        print(f"{c}{b_line('top', 72)}\n{box_row('DEV MODE • РЕЖИМ РАЗРАБОТЧИКА', c)}\n{b_line('bot', 72)}{RST}")


        print(f"  Статус Dev Mode: {c}{st}{RST} | SCAN_BUSY: {SCAN_BUSY} | VPN: {ACTIVE_NAME or 'OFF'}")


        print("  1. Включить / Выключить Dev Mode")


        print("  2. Показать текущие ключи CFG и UI_CACHE")


        print("  3. Отправить тестовую запись в LIVE LOG")


        print("  4. Аварийно сбросить SCAN_BUSY в False")


        print("  5. Удалить alive_cache.json (кэш проверки)")


        print("  7. Овердрайв енота [Секрет Dev Mode]")


        print("  8. [EXP] Видео-плеер по ссылке")


        print("  9. [EXP] Мессенджер через HTTP-ссылку")


        print("  10. [EXP] Безопасный сканер файлов (без автоудаления)")


        print("  11. Белый список сканера файлов")


        print("  14. [EXP] Обмен файлами и безопасное обновление")


        print("  16. [EXP] Поиск программ и Split Tunneling")


        print("  23. [EXP] Режимы звучания")


        print("  24. [EXP] Проверка zapret и драйвера (на время NETPULSE)")


        print("  25. [EXP] Библиотека игр (.exe)")


        print("  26. [EXP] Авто-патч с бэкапом и автооткатом")


        print("  27. [EXP] Проверка сервера на открытое соединение и угрозы")
        print("  28. [EXP] Проверка VPN-серверов из Server Manager на слабости")
        print("  29. [EXP] Авто-очистка best_configs.txt от слабых конфигов (с бэкапом)")
        print("  30. [EXP] Проверка внешнего IP, страны и утечек DNS")


        print("  0. Назад")


        sel = input("\n> ").strip()


        if sel == "0" or not sel:


            break


        elif sel == "1":


            if CFG.get("dev_mode", False):


                CFG["dev_mode"] = False


                save_cfg()


                dev_log("Режим разработчика выключен")


                print(f"{c}[*] Dev Mode выключен.{RST}")


                time.sleep(0.7)


            else:


                pwd = input("Введите код доступа разработчика (Enter — отмена): ").strip()


                if not pwd:


                    print(f"{DIM}[*] Вход отменён.{RST}")


                    time.sleep(0.5)


                elif pwd == "7937":


                    CFG["dev_mode"] = True


                    save_cfg()


                    dev_log("Режим разработчика активирован (код принят)")


                    print(f"{c}[+] Код 7937 принят! Добро пожаловать в Dev Mode.{RST}")


                    time.sleep(0.8)


                else:


                    fails = globals().get("_DEV_FAILS", 0) + 1


                    globals()["_DEV_FAILS"] = fails


                    roasts = [


                        "Неверный код! Попробуй угадать из 10 000 комбинаций.",


                        "Доступ отклонён: твой уровень допуска пока «Обычный парсер».",


                        "Сигнал тревоги! Енот с кабелем уже проверяет логи.",


                        "Снова мимо! Подсказка: это четыре цифры, а не магия."


                    ]


                    msg = roasts[(fails - 1) % len(roasts)]


                    dev_log(f"Неудачная попытка входа #{fails} в Dev Mode")


                    print(f"\033[91m[!] {msg} (попытка #{fails})\033[0m")


                    time.sleep(0.9)


        elif sel == "2":


            print(f"\n{c}--- CFG ---{RST}")


            for k in sorted(CFG.keys()):


                v = CFG[k]


                if k == "token" and v:


                    v = "***"


                print(f"  {k}: {v}")


            print(f"\n{c}--- UI_CACHE ---{RST}")


            print(f"  {UI_CACHE}")


            input(f"\n{tr('back')}")


        elif sel == "3":


            with LOG_LOCK:


                VPN_LOG.append("[DEV] Тестовое событие журнала LIVE LOG")


            print(f"{c}[+] Запись добавлена в VPN_LOG.{RST}")


            time.sleep(0.8)


        elif sel == "4":


            globals()["SCAN_BUSY"] = False


            dev_log("Принудительно сброшен SCAN_BUSY=False")


            print(f"{c}[+] SCAN_BUSY установлен в False.{RST}")


            time.sleep(0.8)


        elif sel == "12":
            _v_src = input("  Ссылка (YouTube/URL) или путь к видеофайлу (0/Enter — отмена): ").strip()
            if _v_src and _v_src != "0":
                _fn_pl = globals().get("play_terminal_video") or _np_mod_play_terminal_video
                if callable(_fn_pl):
                    _fn_pl(_v_src, "Хаб • Видеоплеер", 1)
            else:
                print("  Отменено.")
                input("  Нажмите Enter...")

        elif sel == "5":


            if os.path.exists(CACHE_FILE):


                try:


                    os.remove(CACHE_FILE)


                    print(f"{c}[+] Файл {CACHE_FILE} удалён.{RST}")


                except Exception as e:


                    print(f"\033[91m[!] Ошибка удаления: {e}{RST}")


            else:


                print(f"{DIM}Файл {CACHE_FILE} не найден.{RST}")


            time.sleep(0.9)


        elif sel == "8":
            if not CFG.get("dev_mode", False):
                print("\033[91m[!] Сначала активируй Dev Mode кодом 7937!\033[0m")
                time.sleep(0.9)
            else:
                _saved_urls = CFG.get("last_search_urls") or []
                if _saved_urls:
                    print("  Последние ссылки из поиска:")
                    for _idx, _u in enumerate(_saved_urls[:10], 1):
                        print(f"    [{_idx}] {_u}")
                _raw_src = input("Источник видео (#номер из поиска, файл/URL, Enter — демо): ").strip()
                if _raw_src.isdigit() and _saved_urls:
                    _pos = int(_raw_src) - 1
                    if 0 <= _pos < len(_saved_urls):
                        src_in = _saved_urls[_pos]
                        print(f"  Выбрана ссылка [{_pos + 1}]: {src_in}")
                    else:
                        src_in = "DEMO"
                else:
                    src_in = _raw_src or "DEMO"
                fps_in = input("Выбери FPS [1=12, 2=18, 3=24, 4=30 или своё число, Enter=18]: ").strip()
                fps_map = {"1": 12, "2": 18, "3": 24, "4": 30}
                fps_n = fps_map.get(fps_in, int(fps_in) if fps_in.isdigit() and 1 <= int(fps_in) <= 60 else 18)

                min_in = input("Длительность в минутах (например 0.5, 1; Enter=0.5): ").strip().replace(",", ".")
                try:
                    mins_v = float(min_in) if min_in else 0.5
                    if mins_v <= 0:
                        mins_v = 0.5
                except Exception:
                    mins_v = 0.5
                raw_f = max(1, int(round(mins_v * 60.0 * fps_n)))
                max_f = raw_f

                vol_in = input(f"Громкость 0-100 (0=без звука, Enter={CFG.get('music_vol', 60)}): ").strip()
                try:
                    vol_val = int(vol_in) if vol_in else int(CFG.get("music_vol", 60))
                    vol_val = max(0, min(100, vol_val))
                except Exception:
                    vol_val = max(0, min(100, int(CFG.get("music_vol", 60))))

                sz_sel = input("Размер окна [1=маленькое, 2=среднее, 3=полный экран, Enter=2]: ").strip() or "2"
                sz_map = {
                    "1": (88, 24, "МАЛЕНЬКОЕ"),
                    "2": (124, 34, "СРЕДНЕЕ"),
                    "3": (156, 42, "ПОЛНЫЙ ЭКРАН"),
                }
                cols, rows, sz_lbl = sz_map.get(sz_sel, sz_map["2"])
                ramp = " .:-=+*#%@"

                ff_bin = shutil.which("ffmpeg")
                fp_bin = shutil.which("ffplay")
                frames, tag = [], "DEMO"
                _hwnd, _orig_rect = None, None

                if os.name == "nt" and sz_sel == "3":
                    try:
                        import struct
                        _u32 = ctypes.windll.user32
                        _k32 = ctypes.windll.kernel32
                        _hwnd = _k32.GetConsoleWindow() or _u32.GetForegroundWindow()
                        _buf = ctypes.create_string_buffer(16)
                        if _hwnd and _u32.GetWindowRect(_hwnd, _buf):
                            l, t, r, b = struct.unpack("4i", _buf.raw)
                            _orig_rect = (l, t, max(200, r - l), max(150, b - t))
                        if _hwnd:
                            _u32.ShowWindow(_hwnd, 3)
                            _u32.SetWindowPos(_hwnd, 0, 0, 0, _u32.GetSystemMetrics(0), _u32.GetSystemMetrics(1), 0x0040)
                        _u32.keybd_event(0x5B, 0, 0, 0)
                        _u32.keybd_event(0x26, 0, 0, 0)
                        _u32.keybd_event(0x26, 0, 2, 0)
                        _u32.keybd_event(0x5B, 0, 2, 0)
                        _u32.keybd_event(0x12, 0, 0, 0)
                        _u32.keybd_event(0x0D, 0, 0, 0)
                        _u32.keybd_event(0x0D, 0, 2, 0)
                        _u32.keybd_event(0x12, 0, 2, 0)
                        time.sleep(0.15)
                        _ts = shutil.get_terminal_size(fallback=(160, 48))
                        cols = max(40, _ts.columns - 1)
                        rows = max(12, _ts.lines - 4)
                        sz_lbl = f"{cols}x{rows}"
                    except Exception as e:
                        dev_log(f"IN-APP fullscreen err: {e}")
                try:
                    if ff_bin and src_in != "DEMO":
                        cap_note = f" (ограничено до {max_f} кд)" if raw_f > max_f else ""
                        print(f"{DIM}[*] Декодирую {max_f} кд @ {fps_n} FPS ({cols}x{rows}){cap_note}...{RST}")
                        try:
                            vf = f"fps={fps_n},scale={cols}:{rows}:flags=fast_bilinear"
                            cmd = [
                                ff_bin, "-loglevel", "error", "-i", src_in,
                                "-vf", vf,
                                "-frames:v", str(max_f),
                                "-f", "rawvideo", "-pix_fmt", "rgb24", "-"
                            ]
                            dec_to = max(30, min(120, int(max_f / max(1, fps_n)) + 25))
                            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, creationflags=PROC_FLAGS)
                            sz = cols * rows * 3
                            t_dead = time.time() + dec_to
                            try:
                                while len(frames) < max_f and time.time() < t_dead:
                                    ch_b = proc.stdout.read(sz) if proc.stdout else b""
                                    if not ch_b or len(ch_b) < sz:
                                        break
                                    r_out = []
                                    mv = memoryview(ch_b)
                                    for r in range(rows):
                                        base = r * cols * 3
                                        row_chars = []
                                        for c_i in range(cols):
                                            k = base + c_i * 3
                                            cr, cg, cb = mv[k], mv[k + 1], mv[k + 2]
                                            lum = (cr * 77 + cg * 150 + cb * 29) >> 8
                                            ch = ramp[(lum * len(ramp)) >> 8]
                                            row_chars.append(f"\033[38;2;{cr};{cg};{cb}m{ch}")
                                        r_out.append("".join(row_chars) + "\033[0m")
                                    frames.append(r_out)
                            finally:
                                try:
                                    proc.terminate()
                                    proc.wait(timeout=0.5)
                                except Exception:
                                    pass
                            aud_note = f"AUD:{vol_val}%" if (src_in != "DEMO" and vol_val > 0 and fp_bin) else "AUD:OFF"
                            tag = f"RGB {fps_n}FPS | {aud_note} | {sz_lbl}" if frames else f"FALLBACK | {sz_lbl}"
                        except Exception as e:
                            tag = f"FALLBACK ({type(e).__name__}: {str(e)[:44]})"
                            dev_log(f"IN-APP ffmpeg error: {e}")

                    if not frames:
                        pal = ["\033[38;2;157;78;221m", "\033[38;2;0;212;255m", "\033[38;2;255;107;107m"]
                        n_demo = min(max_f, 24)
                        for st in range(n_demo):
                            ca = pal[st % len(pal)]
                            pct = int(((st + 1) / n_demo) * 100)
                            bw = min(44, max(16, cols - 32))
                            bl = int((pct / 100) * bw)
                            bar = ("█" * bl) + ("░" * (bw - bl))
                            r_list = [
                                f"{ca}  [▶ ПРЕВЬЮ] {bar} {pct:3d}%  Кадр {st+1:02d}/{n_demo:02d}  ({sz_lbl}){RST}",
                                f"{DIM}  Источник: {src_in[:56]} | {aud_note} | {max_f} кд @ {fps_n} FPS{RST}",
                            ]
                            while len(r_list) < rows:
                                r_list.append(f"{ca}  " + ("═" * min(cols - 4, 76)) + f"{RST}")
                            frames.append(r_list[:rows])

                finally:
                    pass
                aud_proc = None
                aud_note = "AUD:OFF"
                if src_in != "DEMO" and vol_val > 0:
                    if not fp_bin:
                        aud_note = "AUD:NO_FFPLAY"
                        dev_log("IN-APP audio: ffplay не найден")
                    else:
                        try:
                            aud_proc = subprocess.Popen(
                                [fp_bin, "-nodisp", "-autoexit", "-loglevel", "warning", "-volume", str(vol_val), src_in],
                                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE
                            )
                            time.sleep(0.25)
                            rc = aud_proc.poll()
                            if rc is not None:
                                err_b = aud_proc.stderr.read() if aud_proc.stderr else b""
                                err_t = err_b.decode("utf-8", errors="replace").strip().splitlines()
                                last_e = err_t[-1][:45] if err_t else f"rc={rc}"
                                aud_note = f"AUD:ERR({last_e})"
                                dev_log(f"IN-APP audio exited rc={rc}: {last_e}")
                                aud_proc = None
                            else:
                                aud_note = f"AUD:{vol_val}%"
                        except Exception as e:
                            aud_proc = None
                            aud_note = "AUD:ERR"
                            dev_log(f"IN-APP audio popen err: {e}")
                    paused = False
                aborted = False
                t_start = time.monotonic()
                paused_acc = 0.0
                pause_t0 = None
                last_idx = -1
                try:
                    while True:
                        if os.name == "nt" and msvcrt.kbhit():
                            ck = msvcrt.getch()
                            if ck in (b"q", b"Q", b"\x1b"):
                                aborted = True
                                break
                            if ck in (b"p", b"P", b" "):
                                if not paused:
                                    paused = True
                                    pause_t0 = time.monotonic()
                                    if aud_proc is not None:
                                        try:
                                            if os.name == "nt" and aud_proc.pid:
                                                subprocess.run(
                                                    ["taskkill", "/F", "/T", "/PID", str(aud_proc.pid)],
                                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=PROC_FLAGS
                                                )
                                            else:
                                                aud_proc.terminate()
                                            aud_proc.wait(timeout=0.6)
                                        except Exception:
                                            pass
                                        aud_proc = None
                                else:
                                    paused = False
                                    if pause_t0 is not None:
                                        paused_acc += time.monotonic() - pause_t0
                                        pause_t0 = None
                                    if src_in != "DEMO" and vol_val > 0 and fp_bin:
                                        try:
                                            cur_pos = max(0.0, time.monotonic() - t_start - paused_acc)
                                            aud_proc = subprocess.Popen(
                                                [fp_bin, "-nodisp", "-autoexit", "-loglevel", "quiet", "-ss", f"{cur_pos:.2f}", "-volume", str(vol_val), src_in],
                                                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=PROC_FLAGS
                                            )
                                        except Exception:
                                            aud_proc = None
                        if paused:
                            st_lbl = "ПАУЗА [P/Space=продолжить | Q/Esc=выход]"
                            cur_i = max(0, min(len(frames) - 1, last_idx if last_idx >= 0 else 0))
                            fr_body = frames[cur_i] if isinstance(frames[cur_i], str) else "\n".join(frames[cur_i])
                            hdr = f"\033[H{c}=== ПЛЕЕР NETPULSE [{tag}] ===  {st_lbl}{RST}\n{DIM}{src_in[:72]} | Кадр {cur_i+1}/{len(frames)} ({fps_n} FPS, {aud_note}){RST}\n"
                            sys.stdout.write(hdr + fr_body + "\n")
                            sys.stdout.flush()
                            time.sleep(0.08)
                            continue
                        elapsed = time.monotonic() - t_start - paused_acc
                        target_idx = int(elapsed * fps_n)
                        if target_idx >= len(frames):
                            break
                        if target_idx != last_idx:
                            last_idx = target_idx
                            fr_body = frames[target_idx] if isinstance(frames[target_idx], str) else "\n".join(frames[target_idx])
                            hdr = f"\033[H{c}=== ПЛЕЕР NETPULSE [{tag}] ===  ИГРАЕТ [P/Space=пауза | Q/Esc=выход]{RST}\n{DIM}{src_in[:72]} | Кадр {target_idx+1}/{len(frames)} ({fps_n} FPS, {aud_note}){RST}\n"
                            sys.stdout.write(hdr + fr_body + "\n")
                            sys.stdout.flush()
                        next_t = t_start + paused_acc + ((target_idx + 1) / fps_n)
                        rem = next_t - time.monotonic()
                        if rem > 0.004:
                            time.sleep(min(rem, 0.02))
                finally:
                    if aud_proc is not None:
                        try:
                            aud_proc.terminate()
                            aud_proc.wait(timeout=1.0)
                        except Exception:
                            pass
                    if os.name == "nt" and _hwnd and _orig_rect:
                        try:
                            _u32 = ctypes.windll.user32
                            _u32.ShowWindow(_hwnd, 9)
                            _u32.MoveWindow(_hwnd, _orig_rect[0], _orig_rect[1], _orig_rect[2], _orig_rect[3], True)
                        except Exception:
                            pass
                input(f"\n{c}[+] Воспроизведение завершено.{RST} " + tr("back"))

        elif sel == "9":


            while True:
                print("\n=== YOUTUBE ХАБ ===")
                print("  1. Подписки — видео (ytsub)")
                print("  2. Подписки — каналы (ytsubc)")
                print("  3. Рекомендации / главная (ytrec)")
                print("  4. Поиск каналов (ytc)")
                print("  5. Настроить cookies аккаунта (ytcookie)")
                print("  6. Открыть читалку")
                print("  7. Проверить / установить зависимости")
                print("  8. Поиск видео на YouTube")
                print("  0. Назад")
                _yt_ch = input("\nYouTube > ").strip()
                if _yt_ch == "0" or not _yt_ch:
                    break
                elif _yt_ch == "1":
                    _items = _np_fetch_yt_feed_items("https://www.youtube.com/feed/subscriptions", limit=60)
                    if not _items:
                        print("  [!] Лента подписок пуста или требует cookies.")
                        input("  Enter...")
                        continue
                    print(f"\n--- ПОДПИСКИ: ВИДЕО ({len(_items)}) ---")
                    for _i, (_t, _u) in enumerate(_items, 1):
                        print(f"  [{_i}] {_t} — {_u}")
                    _pick = input("\nНомер видео (или Enter): ").strip()
                    if _pick.isdigit() and 1 <= int(_pick) <= len(_items):
                        _sel_u = _items[int(_pick) - 1][1]
                        _np_open_in_reader(_sel_u)
                elif _yt_ch == "2":
                    _chs = _np_fetch_yt_sub_channels(limit=150)
                    if not _chs:
                        print("  [!] Каналы подписок не найдены или требуют cookies.")
                        input("  Enter...")
                        continue
                    print(f"\n--- ПОДПИСКИ: КАНАЛЫ ({len(_chs)}) ---")
                    for _i, (_t, _u) in enumerate(_chs, 1):
                        print(f"  [{_i}] {_t} — {_u}")
                    _pick = input("\nНомер канала (или Enter): ").strip()
                    if _pick.isdigit() and 1 <= int(_pick) <= len(_chs):
                        _sel_u = _chs[int(_pick) - 1][1]
                        _np_open_in_reader(_sel_u)
                elif _yt_ch == "3":
                    _items = _np_fetch_yt_feed_items("https://www.youtube.com/", limit=60)
                    if not _items:
                        print("  [!] Рекомендации пусты или требуют cookies.")
                        input("  Enter...")
                        continue
                    print(f"\n--- РЕКОМЕНДАЦИИ ({len(_items)}) ---")
                    for _i, (_t, _u) in enumerate(_items, 1):
                        print(f"  [{_i}] {_t} — {_u}")
                    _pick = input("\nНомер видео (или Enter): ").strip()
                    if _pick.isdigit() and 1 <= int(_pick) <= len(_items):
                        _sel_u = _items[int(_pick) - 1][1]
                        _np_open_in_reader(_sel_u)
                elif _yt_ch == "4":
                    _yt_q = input("Запрос для поиска канала: ").strip()
                    if _yt_q:
                        _found = _np_search_yt_channels(_yt_q, limit=20)
                        if not _found:
                            print("  [!] Каналы не найдены.")
                            input("  Enter...")
                            continue
                        print(f"\n--- КАНАЛЫ: {_yt_q} ({len(_found)}) ---")
                        for _i, (_t, _u) in enumerate(_found, 1):
                            print(f"  [{_i}] {_t} — {_u}")
                        _pick = input("\nНомер канала (или Enter): ").strip()
                        if _pick.isdigit() and 1 <= int(_pick) <= len(_found):
                            _sel_u = _found[int(_pick) - 1][1]
                            _np_open_in_reader(_sel_u)
                elif _yt_ch == "8":
                    _vq = input("Запрос для поиска видео на YouTube: ").strip()
                    if _vq:
                        import json as _j_vs, shutil as _sh_vs, subprocess as _sp_vs
                        _yt_b = _sh_vs.which("yt-dlp")
                        _v_items = []
                        if _yt_b:
                            try:
                                _c_fn = globals().get("_np_yt_cookie_args")
                                _c_a = _c_fn() if callable(_c_fn) else []
                                _cmd_vs = [
                                    _yt_b, "--no-warnings", "--flat-playlist", "--dump-single-json",
                                    "--playlist-end", "25", *_c_a, f"ytsearch25:{_vq}"
                                ]
                                _r_vs = _sp_vs.run(_cmd_vs, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=45)
                                if _r_vs.stdout:
                                    _d_vs = _j_vs.loads(_r_vs.stdout)
                                    for _ent in (_d_vs.get("entries") or []):
                                        if not isinstance(_ent, dict):
                                            continue
                                        _vid = str(_ent.get("id") or "").strip()
                                        _vurl = str(_ent.get("webpage_url") or _ent.get("url") or "").strip()
                                        if _vid and not _vurl.startswith(("http://", "https://")):
                                            _vurl = f"https://www.youtube.com/watch?v={_vid}"
                                        _vtitle = " ".join(str(_ent.get("title") or _vid or _vurl).split()).strip()
                                        _avail = _ent.get("availability")
                                        if _vurl.startswith(("http://", "https://")) and _avail not in ("private", "premium_only", "subscriber_only", "needs_auth"):
                                            _v_items.append((_vtitle, _vurl))
                            except Exception as _vs_ex:
                                print(f"  [!] Ошибка поиска видео: {_vs_ex}")
                        if not _v_items:
                            print("  [!] Видео не найдены.")
                            input("  Enter...")
                            continue
                        print(f"\n--- ВИДЕО: {_vq} ({len(_v_items)}) ---")
                        for _i, (_t, _u) in enumerate(_v_items, 1):
                            print(f"  [{_i}] {_t} — {_u}")
                        _pick = input("\nНомер видео для запуска в плеере (или Enter): ").strip()
                        if _pick.isdigit() and 1 <= int(_pick) <= len(_v_items):
                            _vt, _vu = _v_items[int(_pick) - 1]
                            _fn_pl = globals().get("play_terminal_video") or globals().get("_np_mod_play_terminal_video")
                            if callable(_fn_pl):
                                _fn_pl(_vu, _vt, int(_pick))
                elif _yt_ch == "5":
                    _cur = str(CFG.get("yt_cookie") or "")
                    print(f"  Текущий источник cookies: {_cur or ('./cookies.txt' if Path('cookies.txt').is_file() else 'не задан')}")
                    _ck_in = input("Путь к cookies.txt, browser:chrome или clear (Enter = оставить): ").strip().strip('"').strip("'")
                    if _ck_in:
                        if _ck_in.lower() in ("clear", "off", "none", "-"):
                            CFG["yt_cookie"] = ""
                            print("  [+] Настройка cookies сброшена.")
                        else:
                            CFG["yt_cookie"] = _ck_in
                            print(f"  [+] Сохранён источник cookies: {_ck_in}")
                        input("  Enter...")
                elif _yt_ch == "6":
                    text_search_browser_ui()
                elif _yt_ch == "7":
                    _np_mod_check_and_install_deps(interactive_install=True)
                    input("  Enter...")
                elif _yt_ch == "7":
                    _np_mod_check_and_install_deps(interactive_install=True)
                    input("  Enter...")
                elif _yt_ch == "7":
                    _np_mod_check_and_install_deps(interactive_install=True)
                    input("  Enter...")
                elif _yt_ch == "7":
                    _np_mod_check_and_install_deps(interactive_install=True)
                    input("  Enter...")


        elif sel == "10":


            if not CFG.get("dev_mode", False):


                print("\033[91m[!] Сначала активируй Dev Mode!\033[0m")


                time.sleep(0.9)


            else:


                safe_suspicious_scan_ui()


        elif sel == "11":


            if not CFG.get("dev_mode", False):


                print("\033[91m[!] Сначала активируй Dev Mode!\033[0m")


                time.sleep(0.9)


            else:


                manage_whitelist_ui()


        elif sel == "14":


            if not CFG.get("dev_mode", False):


                print("\033[91m[!] Сначала активируй Dev Mode!\033[0m")


                time.sleep(0.9)


            else:


                file_share_and_update_ui()


        elif sel == "16":


            if not CFG.get("dev_mode", False):


                print("\033[91m[!] Сначала активируй Dev Mode!\033[0m")


                time.sleep(0.9)


            else:


                split_tunnel_ui()


        elif sel == "23":


            if not CFG.get("dev_mode", False):


                print("\033[91m[!] Сначала активируй Dev Mode!\033[0m")


                time.sleep(0.9)


            else:


                sound_modes_ui()


        elif sel == "24":


            if not CFG.get("dev_mode", False):


                print("\033[91m[!] Сначала активируй Dev Mode!\033[0m")


                time.sleep(0.9)


            else:


                zapret_manager_ui()


        elif sel == "25":


            if not CFG.get("dev_mode", False):


                print("\033[91m[!] Сначала активируй Dev Mode!\033[0m")


                time.sleep(0.9)


            else:


                games_library_ui()


        elif sel == "26":


            if not CFG.get("dev_mode", False):


                print("\033[91m[!] Сначала активируй Dev Mode!\033[0m")


                time.sleep(0.9)


            else:


                auto_patch_ui()


        elif sel == "27":


            if not CFG.get("dev_mode", False):


                print("\033[91m[!] Сначала активируй Dev Mode!\033[0m")


                time.sleep(0.9)


            else:


                server_security_check_ui()


        elif sel == "28":
            if not CFG.get("dev_mode", False):
                print("\033[91m[!] Сначала активируй Dev Mode!\033[0m")
                time.sleep(0.9)
            else:
                vpn_servers_weakness_ui()
        elif sel == "29":
            if not CFG.get("dev_mode", False):
                print("\033[91m[!] Сначала активируй Dev Mode!\033[0m")
                time.sleep(0.9)
            else:
                vpn_configs_autoclean_ui()
        elif sel == "30":
            if not CFG.get("dev_mode", False):
                print("\033[91m[!] Сначала активируй Dev Mode!\033[0m")
                time.sleep(0.9)
            else:
                vpn_dns_ip_leak_ui()
        elif sel == "7":


            if not CFG.get("dev_mode", False):


                print("\033[91m[!] Сначала активируй Dev Mode кодом 7937!\033[0m")


                time.sleep(0.9)


            else:


                cur = globals().get("_RACCOON_OD", False)


                globals()["_RACCOON_OD"] = not cur


                st = "АКТИВИРОВАН" if globals()["_RACCOON_OD"] else "ОТКЛЮЧЁН"


                dev_log(f"Овердрайв енота -> {st}")


                print(f"{c}[+] Овердрайв енота {st}! Пакеты летят на турбо-тяге.{RST}")


                time.sleep(0.9)





def edit_code_ui():


    c = CFG["color"]


    fp = os.path.abspath(__file__)


    bak = fp + ".bak"


    shutil.copy2(fp, bak)


    print(f"\n{c}[*] Создана резервная копия: {bak}{RST}")


    print(f"{c}[*] Открываю редактор... После сохранения и закрытия файла выполнится проверка кода.{RST}")


    editor = "code" if shutil.which("code") else "notepad.exe"


    subprocess.run([editor, "--wait", fp] if editor == "code" else [editor, fp], check=False)


    try:


        compile(open(fp, encoding="utf-8").read(), fp, "exec")


        print(f"\033[92m[+] Синтаксис проверен — всё чисто! Перезапустите NETPULSE для применения.{RST}")


    except SyntaxError as e:


        print(f"\033[91m[!] Ошибка в строке {e.lineno}: {e.msg}. Восстанавливаю из .bak!{RST}")


        shutil.copy2(bak, fp)


    input(f"\n{tr('back')}")





def changelog_ui():


    c = CFG["color"]


    os.system("cls" if os.name == "nt" else "clear")


    print(f"{c}{b_line('top', 72)}\n{box_row('NETPULSE • ИСТОРИЯ ИЗМЕНЕНИЙ (CHANGELOG)', c)}\n{b_line('bot', 72)}{RST}")


    notes = [


        ("V3.1 (Текущая)", ["Failover в той же стране (DE->DE)", "4 стиля рамок (Double/Round/Bold/Cyber)", "Улучшенный 2-строчный HUD-оверлей", "Проверка целостности с точными строками", "Редактор кода с авто-бэкапом и проверкой", "Авто-приоритет ★ и детектор v2rayN/Hiddify"]),


        ("V2.0", ["QR-коды серверов в консоли", "Process Split-Tunneling по .exe (TUN)", "TLS Fragment против ТСПУ (Xray)", "Автозапуск Windows + автоконнект по стране"]),


        ("V1.6.8", ["Адаптивный LIVE DASHBOARD со спидометром", "Auto-Heal Топ-10 и обход белых списков RU-SNI"])


    ]


    for ver, items in notes:


        print(f"\n  {c}▸ {ver}{RST}")


        for it in items: print(f"    • {it}")


    input(f"\n{tr('back')}")





def hotkeys_help_ui():


    c = CFG["color"]


    os.system("cls" if os.name == "nt" else "clear")


    print(f"{c}{b_line('top', 72)}\n{box_row('ШПАРГАЛКА ГОРЯЧИХ КЛАВИШ (EN / RU РАСКЛАДКА)', c)}\n{b_line('bot', 72)}{RST}")


    keys_info = [


        ("1", "Запустить поиск серверов или допроверить кэш"),


        ("2", "Проверить серверы из буфера обмена (Clipboard Scan)"),


        ("3", "Менеджер серверов (VPN / TUN / Тесты 4K, Steam / QR-код)"),


        ("4", "Рейтинг репозиториев и ручной приоритет ★"),


        ("P / З", "Быстрые пресеты охоты (Белые списки / 4K / Свои слоты)"),


        ("T1-T5", "Мгновенное подключение к серверу из Топ-5 в LIVE DASHBOARD"),


        ("D / В", "Быстро отключить активный VPN-туннель"),


        ("O / Щ", "Включить / выключить плавающий HUD-оверлей"),


        ("M / Ь", "Включить / выключить фоновую музыку"),


        ("V / М", "Переключить Компактный / Полный вид главного меню"),


        ("W / Ц", "Свернуть программу в системный трей Windows"),


        ("H / Р", "Открыть эту шпаргалку горячих клавиш"),


        ("13", "Студия кастомизации (цвета, рамки, шрифты, музыка, оверлей)"),


        ("14", "Автозапуск, Туториал, Аудит VPN, Целостность, Редактор кода")


    ]


    for k, desc in keys_info:


        print(f"  {c}{k:<8}{RST} │ {desc}")


    input(f"\n{tr('back')}")





# --- NETPULSE SELF-CHECK ---


def self_check_netpulse() -> dict:


    src_path = Path(__file__).resolve()


    raw = src_path.read_text(encoding="utf-8")


    lines = raw.splitlines()


    report = {


        "file": str(src_path),


        "lines": len(lines),


        "ast_ok": False,


        "ast_error": None,


        "raw_esc_lines": [],


        "missing_markers": [],


        "ffmpeg_bin": None,


    }


    try:


        compile(raw, str(src_path), "exec")


        report["ast_ok"] = True


    except SyntaxError as e:


        report["ast_error"] = f"line {e.lineno}: {e.msg}"





    for idx, ln in enumerate(lines, 1):


        if any(ord(ch) < 32 and ch != "\t" for ch in ln):


            report["raw_esc_lines"].append(idx)





    for tok in ["_RACCOON_OD", "ensure_ffmpeg", "_EXP_MSG_URL"]:


        if tok not in raw:


            report["missing_markers"].append(tok)





    if "ensure_ffmpeg" in globals():


        try:


            report["ffmpeg_bin"] = ensure_ffmpeg(interactive=False)


        except Exception:


            report["ffmpeg_bin"] = None


    return report





# --- SAFE SUSPICIOUS FILE SCANNER (NO AUTO-DELETE) ---


def _safe_sha256(file_path: Path, max_bytes: int = 20 * 1024 * 1024) -> str:


    import hashlib


    h = hashlib.sha256()


    read_total = 0


    with file_path.open("rb") as f:


        while True:


            chunk = f.read(65536)


            if not chunk:


                break


            read_total += len(chunk)


            if read_total > max_bytes:


                return f"PARTIAL>{max_bytes // (1024 * 1024)}MB"


            h.update(chunk)


    return h.hexdigest()





def _inspect_candidate_file(fp: Path) -> list:


    reasons = []


    name = fp.name.lower()


    parts = [x.lower() for x in fp.parts]





    # Двойное расширение вроде doc.pdf.exe или archive.zip.bat


    if len(fp.suffixes) >= 2 and fp.suffix.lower() in {".exe", ".bat", ".cmd", ".ps1", ".vbs", ".js", ".scr"}:


        reasons.append(f"двойное расширение ({''.join(fp.suffixes[-2:])})")





    # Подозрительные имена-приманки в пользовательских папках


    if any(k in name for k in ("crack", "keygen", "activator", "patcher", "loader")) and fp.suffix.lower() in {".exe", ".ps1", ".vbs", ".bat", ".cmd"}:


        reasons.append("ключевое слово активатора/патчера рядом с исполняемым файлом")





    # Текстовые/скриптовые файлы: проверяем первые 256 КБ без агрессивных срабатываний


    if fp.suffix.lower() in {".ps1", ".bat", ".cmd", ".vbs", ".py", ".js"}:


        try:


            raw_txt = fp.read_bytes()[:262144].decode("utf-8", errors="ignore").lower()


            suspicious_tokens = [


                "frombase64string",


                "-enc ",


                "-encodedcommand",


                "invoke-expression",


                "iex(",


                "downloadstring(",


                "start-process -windowstyle hidden",


            ]


            hits = [tok for tok in suspicious_tokens if tok in raw_txt]


            if len(hits) >= 2:


                reasons.append(f"признаки скрытого/кодированного запуска ({', '.join(hits[:3])})")


        except Exception:


            pass





    # Игнорируем случайный шум внутри системных папок


    if "windows" in parts and fp.suffix.lower() not in {".ps1", ".bat", ".cmd", ".vbs"}:


        return []


    return reasons





# --- SAFE SCANNER WHITELIST & DEV MENU HOOKS ---


def _scan_whitelist_path() -> Path:


    return Path(__file__).resolve().parent / "_whitelist_scan.json"





def load_scan_whitelist() -> dict:


    import json


    wp = _scan_whitelist_path()


    default_data = {"hashes": [], "paths": []}


    if not wp.exists():


        return default_data


    try:


        data = json.loads(wp.read_text(encoding="utf-8"))


        if not isinstance(data, dict):


            return default_data


        hashes = [str(x).lower().strip() for x in data.get("hashes", []) if isinstance(x, str) and x.strip()]


        paths = [str(Path(x).resolve()) for x in data.get("paths", []) if isinstance(x, str) and x.strip()]


        return {"hashes": sorted(set(hashes)), "paths": sorted(set(paths))}


    except Exception:


        return default_data





def save_scan_whitelist(data: dict) -> Path:


    import json


    wp = _scan_whitelist_path()


    wp.parent.mkdir(parents=True, exist_ok=True)


    clean = {


        "hashes": sorted(set(str(x).lower().strip() for x in data.get("hashes", []) if str(x).strip())),


        "paths": sorted(set(str(Path(x).resolve()) for x in data.get("paths", []) if str(x).strip())),


    }


    wp.write_text(json.dumps(clean, ensure_ascii=False, indent=2), encoding="utf-8")


    return wp





def add_to_scan_whitelist(file_path_str: str = "", sha256_val: str = "") -> dict:


    wl = load_scan_whitelist()


    if sha256_val:


        h = sha256_val.strip().lower()


        if len(h) == 64 and all(c in "0123456789abcdef" for c in h):


            wl["hashes"].append(h)


    if file_path_str:


        fp = Path(file_path_str).expanduser().resolve()


        wl["paths"].append(str(fp))


        if fp.exists() and fp.is_file():


            try:


                wl["hashes"].append(_safe_sha256(fp).lower())


            except Exception:


                pass


    save_scan_whitelist(wl)


    return load_scan_whitelist()





def manage_whitelist_ui():


    rst = RST if "RST" in globals() else "\033[0m"


    c = CFG.get("color", "\033[96m") if "CFG" in globals() else "\033[96m"


    while True:


        os.system("cls" if os.name == "nt" else "clear")


        wl = load_scan_whitelist()


        print(f"{c}=== БЕЛЫЙ СПИСОК БЕЗОПАСНОГО СКАНЕРА ==={rst}")


        print(f"Файл списка: {_scan_whitelist_path()}\n")


        print("  [Хэши SHA-256 в белом списке]")


        if wl["hashes"]:


            for i, h in enumerate(wl["hashes"], 1):


                print(f"    H{i}: {h}")


        else:


            print("    (пусто)")


        print("\n  [Пути файлов в белом списке]")


        if wl["paths"]:


            for i, pt in enumerate(wl["paths"], 1):


                print(f"    P{i}: {pt}")


        else:


            print("    (пусто)")


        print("\n  1. Добавить файл по пути (запишет путь и SHA-256)")


        print("  2. Добавить SHA-256 вручную")


        print("  3. Удалить хэш по номеру (например: 1)")


        print("  4. Удалить путь по номеру (например: 1)")


        print("  0. Назад в настройки")


        choice = input("\nВыбор > ").strip()


        if choice == "0" or choice == "":


            break


        elif choice == "1":


            raw_p = input("Путь к файлу: ").strip().strip('"')


            if raw_p:


                add_to_scan_whitelist(file_path_str=raw_p)


                print("[OK] Файл добавлен в белый список.")


                input("Enter...")


        elif choice == "2":


            raw_h = input("SHA-256 (64 hex-символа): ").strip().lower()


            if len(raw_h) == 64 and all(ch in "0123456789abcdef" for ch in raw_h):


                add_to_scan_whitelist(sha256_val=raw_h)


                print("[OK] Хэш добавлен в белый список.")


            else:


                print("[!] Некорректный формат SHA-256.")


            input("Enter...")


        elif choice == "3":


            idx_s = input("Номер хэша для удаления: ").strip()


            if idx_s.isdigit():


                idx = int(idx_s) - 1


                if 0 <= idx < len(wl["hashes"]):


                    removed = wl["hashes"].pop(idx)


                    save_scan_whitelist(wl)


                    print(f"[OK] Удалён хэш: {removed}")


                else:


                    print("[!] Нет такого номера.")


            input("Enter...")


        elif choice == "4":


            idx_s = input("Номер пути для удаления: ").strip()


            if idx_s.isdigit():


                idx = int(idx_s) - 1


                if 0 <= idx < len(wl["paths"]):


                    removed = wl["paths"].pop(idx)


                    save_scan_whitelist(wl)


                    print(f"[OK] Удалён путь: {removed}")


                else:


                    print("[!] Нет такого номера.")


            input("Enter...")


def safe_suspicious_scan_ui():


    import hashlib


    import json


    import shutil


    from datetime import datetime





    c = CFG.get("color", "\033[96m") if "CFG" in globals() else "\033[96m"


    rst = RST if "RST" in globals() else "\033[0m"


    os.system("cls" if os.name == "nt" else "clear")


    print(f"{c}=== БЕЗОПАСНЫЙ ПОИСК ПОДОЗРИТЕЛЬНЫХ ФАЙЛОВ (БЕЗ АВТОУДАЛЕНИЯ) ==={rst}")


    print("Файлы НЕ удаляются автоматически. Вы сами выбираете номера и действие (пропуск / карантин / DELETE).")





    default_dir = str(Path.home() / "Downloads")


    raw_dir = input(f"Путь к папке для проверки [Enter = {default_dir}]: ").strip().strip('"')


    target_dir = Path(raw_dir) if raw_dir else Path(default_dir)


    target_dir = target_dir.expanduser().resolve()





    if not target_dir.exists() or not target_dir.is_dir():


        print(f"[!] Папка не найдена: {target_dir}")


        input("Enter для возврата...")


        return





    protected_roots = {


        Path("C:/Windows").resolve(),


        Path("C:/Program Files").resolve(),


        Path("C:/Program Files (x86)").resolve(),


    }


    if target_dir in protected_roots:


        print("[!] Корневые системные папки (Windows / Program Files) заблокированы для безопасности.")


        print("    Укажите конкретную папку (например, Загрузки или папку с проектами/архивами).")


        input("Enter для возврата...")


        return





    confirm = input(f"Подтвердить проверку папки '{target_dir}'? [y/Н/N]: ").strip().lower()


    if "ru2en" in globals():


        confirm = ru2en(confirm).strip().lower()


    if confirm not in ("y", "yes", "д", "да", "н"):


        print("[*] Проверка отменена.")


        input("Enter для возврата...")


        return





    _wl = load_scan_whitelist()


    _wl_hashes = set(_wl.get("hashes", []))


    _wl_paths = set(_wl.get("paths", []))


    _skipped_whitelisted = 0


    quarantine_root = Path(__file__).resolve().parent / "_quarantine"


    findings = []


    scanned_files = 0


    skipped_protected = 0


    max_depth = 4


    max_scan_files = 3000





    base_parts_len = len(target_dir.parts)


    for root, dirs, files in os.walk(target_dir):


        root_path = Path(root).resolve()


        depth = len(root_path.parts) - base_parts_len


        if depth > max_depth:


            dirs[:] = []


            continue





        # Пропускаем системные папки и собственный карантин


        kept_dirs = []


        for d in dirs:


            dp = (root_path / d).resolve()


            if dp == quarantine_root or any(dp == pr or pr in dp.parents for pr in protected_roots):


                skipped_protected += 1


            else:


                kept_dirs.append(d)


        dirs[:] = kept_dirs





        for fn in files:


            if scanned_files >= max_scan_files:


                break


            fp = root_path / fn


            try:


                if fp.is_symlink():


                    continue


                st = fp.stat()


            except OSError:


                skipped_protected += 1


                continue





            scanned_files += 1


            resolved_fp = str(fp.resolve())


            if resolved_fp in _wl_paths:


                _skipped_whitelisted += 1


                continue


            _digest = _safe_sha256(fp)


            if _digest.lower() in _wl_hashes:


                _skipped_whitelisted += 1


                continue


            reasons = _inspect_candidate_file(fp)


            if reasons:


                findings.append({


                    "index": len(findings) + 1,


                    "path": str(fp),


                    "size": st.st_size,


                    "sha256": _digest,


                    "reasons": reasons,


                })





        if scanned_files >= max_scan_files:


            break





    report_dir = Path(__file__).resolve().parent / "_reports"


    report_dir.mkdir(parents=True, exist_ok=True)


    ts = datetime.now().strftime("%Y%m%d_%H%M%S")


    report_file = report_dir / f"scan_report_{ts}.json"


    report_payload = {


        "timestamp": ts,


        "target_dir": str(target_dir),


        "scanned_files": scanned_files,


        "skipped_protected": skipped_protected,


        "skipped_whitelisted": _skipped_whitelisted,


        "findings_count": len(findings),


        "findings": findings,


    }


    report_file.write_text(json.dumps(report_payload, ensure_ascii=False, indent=2), encoding="utf-8")





    print(f"\nПроверено файлов: {scanned_files} | Пропущено защищённых: {skipped_protected} | В белом списке: {_skipped_whitelisted} | Находок: {len(findings)}")


    print(f"Отчёт сохранён: {report_file}")





    if not findings:


        print("[OK] Подозрительных признаков по правилам эвристики не найдено.")


        input("Enter для возврата...")


        return





    print("\nСписок находок (ничего не удалено):")


    for item in findings:


        print(f"  [{item['index']}] {item['path']} ({item['size']} Б)")


        print(f"      Причины: {'; '.join(item['reasons'])}")


        print(f"      SHA-256: {item['sha256']}")





    sel_raw = input("\nВведите номера через запятую для действия (или Enter чтобы оставить всё как есть): ").strip()


    if not sel_raw:


        print("[OK] Все файлы оставлены без изменений.")


        input("Enter для возврата...")


        return





    chosen_indices = set()


    for part in sel_raw.split(","):


        part = part.strip()


        if part.isdigit():


            idx_num = int(part)


            if 1 <= idx_num <= len(findings):


                chosen_indices.add(idx_num)





    if not chosen_indices:


        print("[*] Корректных номеров не выбрано. Изменений нет.")


        input("Enter для возврата...")


        return





    print("\nВыберите действие для выбранных номеров:", sorted(chosen_indices))


    print("  1 — Переместить в карантин (_quarantine, можно восстановить)")


    print("  2 — Удалить безвозвратно (потребуется ввести DELETE)")


    print("  3 — Добавить выбранные файлы/хэши в белый список")


    print("  0 / Enter — Ничего не делать (оставить файлы)")


    act = input("Действие > ").strip()





    if act == "1":


        batch_dir = quarantine_root / ts


        batch_dir.mkdir(parents=True, exist_ok=True)


        for idx_num in sorted(chosen_indices):


            item = findings[idx_num - 1]


            src = Path(item["path"])


            if not src.exists():


                continue


            q_name = f"{idx_num}_{src.name}"


            dst = batch_dir / q_name


            shutil.move(str(src), str(dst))


            meta = {


                "original_path": str(src),


                "quarantined_path": str(dst),


                "sha256": item["sha256"],


                "reasons": item["reasons"],


                "moved_at": ts,


            }


            (batch_dir / f"{q_name}.meta.json").write_text(


                json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"


            )


            print(f"  [КАРАНТИН] {src} -> {dst}")


    elif act == "2":


        confirm_del = input("Для подтверждения безвозвратного удаления введите слово DELETE: ").strip()


        if confirm_del != "DELETE":


            print("[*] Удаление отменено. Ни один файл не удалён.")


        else:


            for idx_num in sorted(chosen_indices):


                item = findings[idx_num - 1]


                src = Path(item["path"])


                if src.exists():


                    src.unlink()


                    print(f"  [УДАЛЕНО] {src}")


    elif act == "3":


        for idx_num in sorted(chosen_indices):


            item = findings[idx_num - 1]


            add_to_scan_whitelist(file_path_str=item["path"], sha256_val=item["sha256"])


            print(f"  [БЕЛЫЙ СПИСОК] {item['path']}")


    else:


        print("[OK] Файлы оставлены без изменений.")





    input("\nEnter для возврата...")





def tutorial_ui(first_run=False):


    c = CFG["color"]
    _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(CFG.get("color", "\033[96m")) if "_get_visual_colors" in globals() else (CFG["color"], CFG["color"], CFG["color"], "auto")



    steps = [


        ("ШАГ 1/4 • ДОБРО ПОЖАЛОВАТЬ В NETPULSE V3.2 • Интернет-мультитул", [


            "NETPULSE сам собирает сотни свежих VPN-серверов (VLESS, Hysteria2, Trojan)",


            "из GitHub и Telegram, проверяет их скорость и поднимает VPN в 1 клик.",


            "Все кнопки работают даже в русской раскладке клавиатуры (ЙЦУКЕН -> QWERTY)."


        ]),


        ("ШАГ 2/4 • КАК НАЙТИ ПЕРВЫЕ РАБОЧИЕ СЕРВЕРЫ", [


            "• Нажмите [1] в главном меню — программа сама скачает ядра (Xray / sing-box)",


            "  при необходимости и соберёт базу быстрых серверов.",


            "• Если у вас мобильный интернет с «белыми списками» — нажмите [P] и выберите",


            "  Пресет 1 (Строго RU-SNI)."


        ]),


        ("ШАГ 3/4 • ПОДКЛЮЧЕНИЕ И УМНЫЕ ФУНКЦИИ", [


            "• Самые быстрые 5 серверов сразу появятся справа в LIVE DASHBOARD.",


            "• Введите T1 (или T2..T5) для мгновенного старта VPN, или зайдите в [3]",


            "  (Менеджер серверов) для выбора режима Proxy / TUN-Split и QR-кода на телефон.",


            "• Если сервер отвалится — Auto-Failover сам переключит вас на другой в той же стране!"


        ]),


        ("ШАГ 4/4 • ВНЕШНИЙ ВИД И ПОМОЩЬ", [


            "• В пункте [13] можно менять цвета, шрифты, стиль рамок, оверлей и музыку.",


            "• Нажмите [H] в любой момент для списка горячих клавиш.",


            "• Повторить этот туториал можно через меню [14 -> 11]."


        ])


    ]


    for idx, (title, lines_st) in enumerate(steps, 1):


        os.system("cls" if os.name == "nt" else "clear")


        print(f"{c}{b_line('top', 72)}\n{box_row(title, c)}\n{b_line('bot', 72)}{RST}\n")


        for ln in lines_st: print(f"  {ln}")


        if idx < len(steps):


            ans = ru2en(input(f"\n{c}[Enter] Далее  |  [S] Пропустить обучение > {RST}").strip()).upper()


            if ans == "S": break


        else:


            # --- DEV MODE & SELF-CHECK APPENDIX IN TUTORIAL ---


            try:


                _chk = self_check_netpulse()


                print(f"\n  {c}▸ Dev Mode и экспериментальные пункты{RST}")


                print("    • Включается в Настройках (п.6) по коду доступа; открывает п.7, п.8 и п.9.")


                print("    • Пункт 7 переключает режим Raccoon Overdrive.")


                print("    • Пункт 8 проверяет ffmpeg и при отсутствии предлагает скачать и распаковать его.")


                print("    • Пункт 9 работает как цикл отправки/чтения с /nick <имя>, /r и /q (или Enter) для выхода.")


                print(f"\n  {c}▸ Самопроверка скрипта{RST}")


                print(f"    • Строк: {_chk['lines']} | AST: {'OK' if _chk['ast_ok'] else _chk['ast_error']}")


                print(f"    • ffmpeg: {_chk['ffmpeg_bin'] or 'не найден (скачается при входе в п.8)'}")


                print(f"    • Пропуски маркеров: {_chk['missing_markers'] or 'нет'} | Сырых ESC строк: {len(_chk['raw_esc_lines'])}")


            except Exception as _e:


                print(f"    • Самопроверка недоступна: {_e}")


            input(f"\n{c}[Enter] Начать работу с NETPULSE V3.2 • Интернет-мультитул! > {RST}")


    if first_run: save_cfg()





def audit_installed_vpns_ui():


    c = CFG["color"]
    _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(CFG.get("color", "\033[96m")) if "_get_visual_colors" in globals() else (CFG["color"], CFG["color"], CFG["color"], "auto")



    os.system("cls" if os.name == "nt" else "clear")


    print(f"{c}{b_line('top', 72)}\n{box_row('АУДИТ УСТАНОВЛЕННЫХ VPN-КЛИЕНТОВ НА ПК', c)}\n{b_line('bot', 72)}{RST}")


    print("  Программа проверит стандартные папки Program Files / AppData / C:\\ и сетевые")


    print("  адаптеры на наличие других VPN-клиентов, которые могут мешать работе туннеля.")


    if ru2en(input(f"\n{c}Разрешить проверку установленных VPN на этом ПК? (Y/N) > {RST}").strip()).upper() != "Y":


        return


    known = [


        ("v2rayN", ["v2rayN.exe"]), ("Hiddify", ["Hiddify.exe"]), ("NekoBox / Nekoray", ["nekobox.exe", "nekoray.exe"]),


        ("AmneziaVPN", ["AmneziaVPN.exe"]), ("WireGuard", ["wireguard.exe"]), ("OpenVPN", ["openvpn-gui.exe", "openvpn.exe"]),


        ("Outline", ["Outline.exe"]), ("Clash Verge", ["clash-verge.exe"])


    ]


    roots = [os.environ.get("ProgramFiles", ""), os.environ.get("ProgramFiles(x86)", ""), os.environ.get("LOCALAPPDATA", ""), r"C:\vpns"]


    found_apps = list()


    for name, exes in known:


        for rt in roots:


            if not rt or not os.path.exists(rt): continue


            for dp, dn, fn in os.walk(rt):


                if dp.count(os.sep) - rt.count(os.sep) > 2: del dn[:]


                if any(e.lower() in [x.lower() for x in fn] for e in exes):


                    found_apps.append((name, dp)); break


            if any(a.__getitem__(0) == name for a in found_apps): break


    print(f"\n{c}Результаты проверки:{RST}")


    if not found_apps: print("  \033[92m[+] Сторонних VPN-клиентов не обнаружено — конфликтов не будет.\033[0m")


    else:


        for nm, path in found_apps: print(f"  \033[93m[!] Найден: {nm:<20}\033[0m -> {path}")


    input(f"\n{tr('back')}")





def make_shortcut():


    desk = os.path.join(os.path.expanduser("~"), "Desktop")


    if not os.path.exists(desk): desk = os.path.join(os.path.expanduser("~"), "OneDrive", "Desktop")


    work_dir = os.path.dirname(os.path.abspath(first(sys.argv, "netpulse.py")))


    script_path = os.path.join(work_dir, os.path.basename(first(sys.argv, "netpulse.py")))


    ico_path = os.path.join(work_dir, "netpulse.ico")


    if not os.path.exists(ico_path):


        try:


            px = bytearray()


            for y in range(16):


                for x in range(16):


                    border = x in (0, 15) or y in (0, 15)


                    let_n = (x in (4, 5, 10, 11) and 3 <= y <= 12) or (x - y == 2 and 4 <= y <= 11)


                    if border: px += b"\xff\x4f\x8a\xff"


                    elif let_n: px += b"\xff\xe5\x00\xff"


                    else: px += b"\x18\x11\x11\xff"


            hdr = struct.pack("<HHHBBBBHHII", 0, 1, 1, 16, 16, 0, 0, 1, 32, 40 + len(px) + 64, 22)


            bmp = struct.pack("<IIIHHIIIIII", 40, 16, 32, 1, 32, 0, len(px) + 64, 0, 0, 0, 0)


            with open(ico_path, "wb") as f: f.write(hdr + bmp + px + (b"\x00" * 64))


        except Exception: pass


    lnk_path = os.path.join(desk, "NETPULSE.lnk")


    ps_cmd = (


        f"$ws = New-Object -ComObject WScript.Shell; "


        f"$sc = $ws.CreateShortcut('{lnk_path}'); "


        f"$sc.TargetPath = '{sys.executable}'; "


        f"$sc.Arguments = '\"{script_path}\"'; "


        f"$sc.WorkingDirectory = '{work_dir}'; "


        f"$sc.Description = 'NETPULSE V3.2 • Интернет-мультитул VPN & Proxy Manager'; "


        f"if (Test-Path '{ico_path}') {{ $sc.IconLocation = '{ico_path},0' }}; "


        f"$sc.Save()"


    )


    subprocess.run(["powershell", "-NoProfile", "-Command", ps_cmd], check=False)


    old_bat = os.path.join(desk, "NETPULSE.bat")


    if os.path.exists(old_bat):


        try: os.remove(old_bat)


        except Exception: pass


    print(f"\n{CFG['color']}[+] Ярлык NETPULSE.lnk с иконкой создан на Рабочем столе!{RST}")





def finalize_results(work, all_sources, bl, append_existing=False, run_collected=None, auto_bg=False):
    work = [x for x in (work or []) if x is not None]


    global SUB_MAP


    c_col, db = CFG["color"], load_src_db()


    if run_collected:


        for s, cnt in run_collected.items():


            ent = db.setdefault(s, {"collected": 0, "working": 0, "prio": False}); ent["collected"] = ent.get("collected", 0) + cnt


    for s, wk_cnt in SRC_STATS.items():


        if wk_cnt > 0:


            ent = db.setdefault(s, {"collected": 0, "working": 0, "prio": False}); ent["working"] = ent.get("working", 0) + wk_cnt


            if ent["working"] >= 5: ent["prio"] = True


    save_src_db(db)


    strict_filter = bool(CFG["countries"]) or bool(parse_proto_set(CFG.get("proto", ""))) or CFG.get("wl_mode", 0) == 2


    if CFG.get("blacklist", True) and all_sources and not STOP_EVENT.is_set() and not strict_filter:


        dead_cnt = 0


        for s in all_sources:


            if SRC_STATS.get(s, -1) == 0 and db.get(s, {}).get("working", 0) == 0: bl[s] = time.time() + 86400; dead_cnt += 1


        save_bl(bl)


        if dead_cnt and not auto_bg: print(f"{DIM}{c_col}[*] Quarantine (24h): {dead_cnt} empty sources{RST}")


    by_cc = {}
    early_old = []
    checked_old = []
    work_bases = {first(cfg.split("#"), cfg) for _, _, cfg in work}

    if os.path.exists("best_configs.txt"):
        try:
            old_rows = [ln.strip() for ln in open("best_configs.txt", "r", encoding="utf-8") if ln.strip()]
            if old_rows:
                Path(f"best_configs.bak_{time.strftime('%Y%m%d_%H%M%S')}.txt").write_text("\n".join(old_rows) + "\n", encoding="utf-8")

            cutoff_idx = max(1, (len(old_rows) * 4) // 5) if old_rows else 0
            tail_old = old_rows[cutoff_idx:] if append_existing else old_rows
            seen_old = set(work_bases)
            _old_cands = []
            for _order_i, ln in enumerate(tail_old):
                b_uri = first(ln.split("#"), ln)
                if not b_uri or b_uri in seen_old:
                    continue
                seen_old.add(b_uri)
                _old_cands.append((_order_i, b_uri, ln))

            if _old_cands:
                if not auto_bg:
                    print(f"\n{c_col}[4.5/5] Проверка старых серверов ({len(_old_cands)})...{RST}")
                _alive_map = {}
                _done_old = 0
                _t_old = time.time()
                _old_to = max(float(TIMEOUT) * 1.2 + 2.0, 5.0)
                _ex_old = ThreadPoolExecutor(max_workers=32)
                try:
                    _fut_map = {_ex_old.submit(run_single_test, b_uri, False, False): (_order_i, b_uri, ln) for _order_i, b_uri, ln in _old_cands}
                    for _fut in as_completed(_fut_map):
                        _oi, _bu, _rln = _fut_map[_fut]
                        _done_old += 1
                        try:
                            if _fut.result() is not None:
                                _alive_map[_oi] = _rln
                        except Exception:
                            pass
                        if not auto_bg:
                            draw_bar(_done_old, len(_old_cands), f"Alive: {len(_alive_map)}", _t_old)
                except Exception:
                    pass
                finally:
                    try:
                        _ex_old.shutdown(wait=False, cancel_futures=True)
                    except TypeError:
                        _ex_old.shutdown(wait=False)
                for _oi in sorted(_alive_map.keys()):
                    rln = _alive_map[_oi]
                    checked_old.append(rln)
                    work.append((9500 + _oi, "FAST", rln))

            if append_existing:
                early_old = [x for x in old_rows[:cutoff_idx] if first(x.split("#"), x) not in seen_old]
        except Exception:
            pass

    if work:
        if not auto_bg:
            print(f"\n{c_col}[4.7/5] Замер пинга узлов ({len(work or [])})...{RST}")
        _ping_to = 15.0
        _t_pg = time.time()
        _done_pg = 0
        _ping_map = {}
        _ex_pg = ThreadPoolExecutor(max_workers=min(24, max(4, len(work or []))))
        try:
            _pg_futs = {_ex_pg.submit(tcp_ping_node, cfg, _ping_to): idx for idx, (_, _, cfg) in enumerate(work)}
            for _pf in as_completed(_pg_futs):
                _p_idx = _pg_futs[_pf]
                _done_pg += 1
                try:
                    _p_val = _pf.result()
                    if _p_val is not None:
                        _ping_map[_p_idx] = _p_val
                except Exception:
                    pass
                if not auto_bg:
                    draw_bar(_done_pg, len(work or []), f"Pinged: {len(_ping_map)}", _t_pg)
        except Exception:
            pass
        finally:
            try:
                _ex_pg.shutdown(wait=False, cancel_futures=True)
            except TypeError:
                _ex_pg.shutdown(wait=False)
        for _i, (_old_ms, _cc, _cfg) in enumerate(work):
            if _i in _ping_map:
                _new_ms = _ping_map[_i]
                work[_i] = (_new_ms, _cc, _replace_tag_ms(_cfg, _new_ms))

    if CFG["speed"] and work:
        if not auto_bg: print(f"\n{c_col}{tr('s5')} ({len(work or [])})...{RST}")
        scored, t_sp = list(), time.time()
        _sp_lock = threading.Lock()
        _sp_done = 0
        try:
            min_s = float(CFG.get("min_speed", 0.0))
            _sp_to = min(max(float(TIMEOUT) * 2.0 + 2.0, 4.0), 6.0)
            def _test_sp_item(item):
                _i, (_ms, _cc, _cfg) = item
                try:
                    _mb = run_single_test(_cfg, True, False)
                except Exception:
                    _mb = 0.0
                return _i, _cc, _cfg, (0.0 if _mb is None else float(_mb))
            _sp_w = min(12, max(4, len(work)))
            with ThreadPoolExecutor(max_workers=_sp_w) as _pool_sp:
                _futs_sp = [_pool_sp.submit(_test_sp_item, it) for it in enumerate(work, 1)]
                for _fut_sp in as_completed(_futs_sp):
                    if STOP_EVENT.is_set(): break
                    try:
                        _idx_r, _cc_r, _cfg_r, _mb_r = _fut_sp.result(timeout=_sp_to + 1.5)
                    except Exception:
                        _mb_r = 0.0; _cc_r = ""; _cfg_r = ""
                    with _sp_lock:
                        _sp_done += 1
                        if min_s > 0 and _mb_r < min_s:
                            if not auto_bg: draw_bar(_sp_done, len(work or []), f"| Skip {_mb_r}Mbps", t_sp)
                            continue
                        if _cfg_r:
                            _tag_r = f"{_cfg_r}_{_mb_r}Mbps"
                            scored.append((_mb_r, _cc_r, _tag_r))
                            if not auto_bg:
                                sys.stdout.write(f"\r\033[K  {c_col}-> {_tag_r.split('#').pop()}{RST}\n")
                                draw_bar(_sp_done, len(work or []), "", t_sp)
        except KeyboardInterrupt:
            for ms, cc, cfg in work[len(scored):]: scored.append((0.0, cc, cfg))
        scored.sort(key=lambda x: first(x, 0.0), reverse=True)
        fin = list((c for _, _, c in scored))
        for _, cc, c in scored:
            if cc != "FAST": by_cc.setdefault(cc.lower(), list()).append(c)
    else:
        work.sort(key=lambda x: first(x, 9999))
        fin = list((c for _, _, c in work))
        for _, cc, c in work:
            if cc != "FAST": by_cc.setdefault(cc.lower(), list()).append(c)

    if early_old:
        fin = fin + early_old

    favs = load_favs()
    if favs:
        fav_bases = {first(x.split("#"), x) for x in favs}
        fin = favs + [x for x in fin if first(x.split("#"), x) not in fav_bases]

    if fin:
        _seen_fin = set()
        _uniq_fin = []
        for _item in fin:
            _b = first(_item.split("#"), _item).strip()
            if _b and _b not in _seen_fin:
                _seen_fin.add(_b)
                _uniq_fin.append(_item)
        fin = _uniq_fin

    # Пересобираем by_cc по итоговому уникальному списку fin
    by_cc = {}
    for _c in (fin or []):
        _, _sc, _cc, _, _, _ = parse_row_info(_c)
        if _cc and _cc.upper() not in ("FAST", "IMP", "UNK", ""):
            by_cc.setdefault(_cc.split("+")[0].lower(), list()).append(_c)

    if fin:
        with open("best_configs.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(fin) + "\n")
        _fc = globals().get("FOUND_COUNT")
        _fc_part = f" (потоковых срабатываний [4/5]: {_fc})" if _fc is not None else ""
        add_log(f"{'Авто-поиск' if auto_bg else 'Поиск'} завершён: {len(fin)} серверов{_fc_part}")


    c_yaml, sb_json = build_clash_sub(fin), build_sb_sub(fin)


    open("sub_clash.yaml", "w", encoding="utf-8").write(c_yaml); open("sub_singbox.json", "w", encoding="utf-8").write(sb_json)


    SUB_MAP = {"sub": base64.b64encode("\n".join(fin).encode("utf-8")).decode("utf-8"), "clash": c_yaml, "sb": sb_json}


    if by_cc:


        os.makedirs("configs_by_country", exist_ok=True)


        for cc, items in by_cc.items():


            open(os.path.join("configs_by_country", f"best_{cc.upper()}.txt"), "w", encoding="utf-8").write("\n".join(items))


            SUB_MAP[cc], SUB_MAP[f"clash/{cc}"], SUB_MAP[f"sb/{cc}"] = base64.b64encode("\n".join(items).encode("utf-8")).decode("utf-8"), build_clash_sub(items), build_sb_sub(items)


    if auto_bg: return


    try: None; None


    except Exception: pass


    s_port = CFG.get("sub_port", 18080)


    top_spd = f"{max([float(m) for _s in (fin or []) for m in re.findall(r'([0-9]+(?:\.[0-9]+)?)Mbps', _s)], default=0.0):.1f}Mbps" if any("Mbps" in _s for _s in (fin or [])) else "-"


    top_ccs = ", ".join(k.upper() for k in list(by_cc.keys())[:4]) or "MIX"


    print(f"\n{c_col}╔{'═' * 72}╗\n║  \033[92m✔ {tr('done')} {len(fin):<6}\033[0m {c_col}│ Рекорд: \033[96m{top_spd:<10}\033[0m {c_col}│ Страны: \033[93m{top_ccs:<16}\033[0m{c_col}║\n║  {tr('url')} http://127.0.0.1:{s_port}/sub | /clash | /sb{' ' * 16}║\n╚{'═' * 72}╝{RST}")


    if by_cc: print(f"{c_col}By country: [{' | '.join(f'/{cc}' for cc in sorted(by_cc.keys()))}]{RST}")


    srv = ThreadingHTTPServer(("127.0.0.1", s_port), SubHandler); threading.Thread(target=srv.serve_forever, daemon=True).start()


    print("Enter -> Menu")


    try: input()


    except KeyboardInterrupt: pass


    srv.shutdown(); srv.server_close()





def execute_batch_pool(alive, b_workers, b_size, silent=False):


    global CHECKED, FOUND_COUNT


    work, xray_items, sb_items = list(), list(), list()


    for src, uri in alive:


        sc, _, _ = get_hp(uri)


        (sb_items if sc in ("hy2", "tuic") else xray_items).append((src, uri))


    _eff_xbs = max(int(b_size or 20), 22)
    _eff_sbs = 16
    batches = [(xray_items[i:i + _eff_xbs], False) for i in range(0, len(xray_items), _eff_xbs)] + [(sb_items[i:i + _eff_sbs], True) for i in range(0, len(sb_items), _eff_sbs)]
    t4_tm, c_col, unit_lbl = time.time(), CFG["color"], tr("unit")
    _eff_bw = min(26, max(int(b_workers or 4), 14))
    ex = ThreadPoolExecutor(max_workers=_eff_bw)
    try:
        futs = {ex.submit(run_batch_group, b, is_sb): len(b) for b, is_sb in batches}
        batch_to = min(max(float(TIMEOUT) * 2.5 + 3.0, 8.0), 12.0)


        try:
            for f in as_completed(futs):
    
    
                if STOP_EVENT.is_set():
    
    
                    break
    
    
                b_len = futs[f]
    
    
                try:
    
    
                    for src, ms, cc, clean in f.result(timeout=batch_to):
    
    
                        with LOCK:
    
    
                            if FOUND_COUNT >= max(int(CFG.get("limit") or 0), 250): STOP_EVENT.set(); break
    
    
                            FOUND_COUNT += 1; SRC_STATS[src] = SRC_STATS.get(src, 0) + 1
    
    
                            if not silent: sys.stdout.write(f"\r\033[K  {c_col}[+] {clean.split('#').pop()}{RST}\n")
    
    
                            work.append((ms, cc, clean))
    
    
                except Exception: pass
    
    
                with LOCK:
    
    
                    CHECKED += b_len
    
    
                    if not silent: draw_bar(len(alive) if STOP_EVENT.is_set() else min(CHECKED, len(alive)), len(alive), f"| {int(CHECKED / max(time.time() - t4_tm, 0.1))} {unit_lbl} | Found: {FOUND_COUNT}", t4_tm)
    
    
                if STOP_EVENT.is_set():
    
    
                    for pending in futs: pending.cancel()
    
    
                    break
    
    
        except TimeoutError:
            for pending_f in futs:
                if not pending_f.done(): pending_f.cancel()
    finally:
        try:
            for _pf in futs:
                if not _pf.done():
                    _pf.cancel()
        except Exception:
            pass
        try:
            ex.shutdown(wait=False, cancel_futures=True)
        except TypeError:
            ex.shutdown(wait=False)
        try:
            sys.stdout.flush()
        except KeyboardInterrupt:
            sys.stdout.flush()
        except Exception:
            pass
    return work

def run_tcp_filter(filtered, t_tcp, silent=False):
    alive, done = list(), 0
    if not filtered:
        return alive
    _w = min(TCP_WORKERS, max(1, len(filtered)))
    _ex_tcp = ThreadPoolExecutor(max_workers=_w)
    try:
        futs = [_ex_tcp.submit(tcp_ok, item) for item in filtered]
        for f in as_completed(futs):
            if STOP_EVENT.is_set():
                break
            done += 1
            try:
                r = f.result(timeout=6.0)
            except Exception:
                r = None
            if r:
                alive.append(r)
            if not silent and (done % 300 == 0 or done == len(filtered)):
                draw_bar(done, len(filtered), f"| OK: {len(alive)}", t_tcp)
    finally:
        try:
            _ex_tcp.shutdown(wait=False, cancel_futures=True)
        except TypeError:
            _ex_tcp.shutdown(wait=False)
    return alive
def run_clipboard_scan():


    global CHECKED, FOUND_COUNT, PROC_FLAGS, SRC_STATS, REAL_HOME_IP, SCAN_BUSY


    if SCAN_BUSY: return


    xray_bin, sb_bin = find_cores()


    if not xray_bin and not sb_bin:


        if ru2en(input(f"\033[93m{tr('no_xray')}{RST}").strip()).upper() == "Y" and download_cores(False): pass


        else: return


        c_col, raw_txt = CFG["color"], ""


        try:


            if os.name == "nt":


                try:


                    u32 = ctypes.windll.user32


                    k32 = ctypes.windll.kernel32


                    CF_UNICODETEXT = 13


                    if u32.OpenClipboard(None):


                        try:


                            h_mem = u32.GetClipboardData(CF_UNICODETEXT)


                            if h_mem:


                                k32.GlobalLock.restype = ctypes.c_void_p


                                k32.GlobalLock.argtypes = [ctypes.c_void_p]


                                k32.GlobalUnlock.argtypes = [ctypes.c_void_p]


                                ptr = k32.GlobalLock(h_mem)


                                if ptr:


                                    try:


                                        raw_txt = ctypes.wstring_at(ptr)


                                    finally:


                                        k32.GlobalUnlock(h_mem)


                        finally:


                            u32.CloseClipboard()


                except Exception:


                    raw_txt = ""


            if not raw_txt:


                raw_txt = subprocess.check_output(["powershell", "-NoProfile", "-command", "Get-Clipboard"], text=True, encoding="utf-8", errors="ignore")


        except Exception:


            pass


    found = parse_text(raw_txt)


    if not found: print(f"\033[91m[!] В буфере обмена не найдено ссылок.{RST}"); return


    SCAN_BUSY, CHECKED, FOUND_COUNT, SRC_STATS = True, 0, 0, {}; STOP_EVENT.clear(); work = list()


    try:


        if CFG.get("strict_ip", True): _, REAL_HOME_IP, _ = fetch_trace_info(None, 5.0, False)


        b_workers, b_size, PROC_FLAGS = (6, 12, 0x00004000) if CFG["mode"] == 1 else ((10, 14, 0) if CFG["mode"] == 2 else (12, 14, 0))


        filtered = smart_prefilter([("clip", u) for u in found])


        print(f"{c_col}[1/2] Буфер обмена: {len(found)} -> {len(filtered)}, TCP-отсев...{RST}")


        alive = run_tcp_filter(filtered, time.time())


        if not alive: print("\033[91m[!] Нет ответа по TCP.\033[0m"); return


        print(f"{c_col}[2/2] Турбо-проверка ({len(alive)})...{RST}")


        work = []
        work = execute_batch_pool(alive, b_workers, b_size, silent=auto_bg) or []
        try:
            if len(alive) <= 500:
                _ok_uris = set()
                for _item in (work or []):
                    if isinstance(_item, str):
                        _ok_uris.add(_item)
                    elif isinstance(_item, (list, tuple)) and len(_item) >= 2:
                        _ok_uris.add(_item[1] if isinstance(_item[1], str) and "://" in _item[1] else _item[0])
                for _src, _uri in alive:
                    if len(alive) <= 250:
                        _update_node_liveness(_uri, _uri in _ok_uris)
        except Exception:
            pass
    except KeyboardInterrupt:
        STOP_EVENT.set(); time.sleep(0.1); _w = work or []; print(f"\n{c_col}[!] Стоп. Найдено: {len(_w)}{RST}")
        if not _w: return


    finally: SCAN_BUSY = False


    finalize_results(work, set(), {}, append_existing=True)





def run_scan(from_cache=False, auto_bg=False):


    global CHECKED, FOUND_COUNT, PROC_FLAGS, SRC_STATS, REAL_HOME_IP, SCAN_BUSY


    if SCAN_BUSY: return


    xray_bin, sb_bin = find_cores()


    if not xray_bin and not sb_bin:


        if auto_bg: return


        if ru2en(input(f"\033[93m{tr('no_xray')}{RST}").strip()).upper() == "Y" and download_cores(False): pass


        else: return


    SCAN_BUSY, CHECKED, FOUND_COUNT, SRC_STATS = True, 0, 0, {}; STOP_EVENT.clear(); _ui_c = CFG.get("color", "\033[96m")
    _base_c = CFG.get("color", "\033[96m")
    _ui_c, _txt_c, _bg_c, _s_k = _np_visual_palette(_base_c) if "_np_visual_palette" in globals() else (_base_c, _base_c, _base_c, "auto")
    c_col = _ui_c


    if not auto_bg:


        bg_line = "".join(render_bg(CFG.get("bg", 6), 3, w=74, h=6).__getitem__(2))


        print(f"{DIM}{_bg_c}{bg_line}{RST}")


        if not CFG.get("ui_color") and _ui_c in ("\033[38;2;16;185;129m", "\x1b[38;2;16;185;129m"):
            _ui_c = "\033[96m"
        if not CFG.get("bg_color") and _bg_c in ("\033[38;2;16;185;129m", "\x1b[38;2;16;185;129m"):
            _bg_c = "\033[38;5;39m"
        print(f"{_ui_c}{b_line('top', 72)}\n{box_row(style_txt('NETPULSE SCANNER ENGINE • TURBO DISCOVERY') + RST, _ui_c)}\n{b_line('bot', 72)}{RST}")


        print(render_pulse_bar(4, 74, _ui_c))


    work, all_sources, bl, by_src = list(), set(), load_bl(), {}


    try:


        if CFG.get("strict_ip", True): _, REAL_HOME_IP, _ = fetch_trace_info(None, 5.0, False)


        b_workers, b_size, PROC_FLAGS = (6, 12, 0x00004000) if CFG["mode"] == 1 else ((10, 14, 0) if CFG["mode"] == 2 else (12, 14, 0))


        cap = CFG.get("batch_cap", 5000)


        if from_cache:


            c_data = load_cache(); c_nodes, off = c_data.get("nodes", list()), c_data.get("offset", 0)


            if off >= len(c_nodes):


                if not auto_bg: print(f"\033[93m[!] Весь кэш ({len(c_nodes)}) проверен!{RST}")


                return


            alive = [tuple(x) for x in c_nodes[off:off + cap]]; save_cache(c_nodes, off + len(alive))


            if not auto_bg: print(f"\n{_ui_c}[КЭШ] Допроверка {off + 1}..{off + len(alive)} из {len(c_nodes)}...{RST}")


        else:


            if not auto_bg: print(f"\n{_txt_c}{tr('s1')}{RST}")


            urls, t1, db = list(), time.time(), load_src_db()


            prio_tags = {k for k, v in db.items() if v.get("prio", False)}
            if CFG.get("blacklist", True) and bl:
                if "alive" in locals() and alive:
                    alive = [x for x in alive if not any(k in str(x) for k in bl)]



            if CFG.get("src", 0) in (0, 2, 3):


                tg_urls = get_tg_and_web(bl)


                for s, _ in tg_urls: all_sources.add(s)


                urls.extend(tg_urls)


            if CFG.get("src", 0) in (0, 1, 3):


                gl = CFG.get("gh_lang", 0)


                q_list = SEARCH_QUERIES_RU if gl == 1 else (SEARCH_QUERIES_EN if gl == 2 else (SEARCH_QUERIES_EN + SEARCH_QUERIES_RU))


                repos_dict, pinned = {}, [k[3:] for k in prio_tags if k.startswith("gh:")] + (PINNED_REPOS_RU if gl in (0, 1) else [])


                if os.path.exists(CUSTOM_FILE):


                    try:


                        for ln in open(CUSTOM_FILE, "r", encoding="utf-8"):


                            s = ln.strip()


                            if s and not s.startswith(("#", "http://", "https://", "@")) and "/" in s: pinned.append(s.strip("/"))


                    except Exception: pass


                for full_n in dict.fromkeys(pinned):


                    prio_tags.add(f"gh:{full_n}")


                    if full_n not in repos_dict and "/" in full_n:


                        o_n, r_n = full_n.split("/", 1)


                        repos_dict[full_n] = {"owner": {"login": o_n}, "name": r_n, "default_branch": "main", "full_name": full_n}


                _q_pool = list(q_list) if q_list else []; random.shuffle(_q_pool); q_cap_list = _q_pool[:10]
                target_cnt, per_q = CFG.get("repos", 40) + len(repos_dict), max(15, min(100, (CFG.get("repos", 40) // max(1, len(q_cap_list))) + 10))
                for q_str in q_cap_list:
                    if len(repos_dict) >= target_cnt or (time.time() - t1) > 8.0: break


                    got_api = False


                    try:


                        r = requests.get(f"{GH}/search/repositories", params={"q": q_str, "sort": "updated", "order": "desc", "per_page": min(100, per_q)}, headers=get_hdr(), proxies=get_px(), timeout=3.5)


                        if r.status_code == 200:


                            for it in r.json().get("items", list()):


                                fn = it.get("full_name")


                                if fn and fn not in repos_dict and len(repos_dict) < target_cnt: repos_dict[fn] = it


                            got_api = True


                    except Exception: pass


                    if not got_api:


                        for pg in (1,):


                            if len(repos_dict) >= target_cnt: break


                            try:


                                wr = requests.get(f"{GH_HOST}/search", params={"q": q_str, "type": "repositories", "s": "updated", "o": "desc", "p": pg}, headers={"User-Agent": "Mozilla/5.0"}, proxies=get_px(), timeout=6)


                                found_pg = 0


                                for o_n, r_n in re.findall(r'"hl_name":"([^"/]+)/([^"]+)"', wr.text) + re.findall(r'href="/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)"', wr.text):


                                    o_n, r_n = re.sub(r'<[^>]+>', '', o_n), re.sub(r'<[^>]+>', '', r_n)


                                    fn = f"{o_n}/{r_n}"


                                    if o_n.lower() not in ("search", "topics", "collections", "sponsors", "login", "signup", "features", "enterprise", "pricing", "about", "site", "settings") and fn not in repos_dict and len(repos_dict) < target_cnt:


                                        repos_dict[fn] = {"owner": {"login": o_n}, "name": r_n, "default_branch": "main", "full_name": fn}


                                        found_pg += 1


                                if found_pg == 0: break


                            except Exception: break


                repos = [r for r in repos_dict.values() if not CFG.get("blacklist", True) or f"gh:{r.get('full_name')}" not in bl]


                for r in repos: all_sources.add(f"gh:{r.get('full_name')}")


                with ThreadPoolExecutor(max_workers=24) as ex:


                    for idx, f_urls in enumerate(ex.map(get_files, repos), 1):


                        urls.extend(f_urls)


                        if not auto_bg: draw_bar(idx, len(repos), f"| URLs: {len(urls)}", t1)


            if not auto_bg: print(f"{_txt_c}{tr('s2')} ({len(urls)})...{RST}")


            raw, done, t2, by_cat = list(), 0, time.time(), {"GitHub": 0, "Web": 0, "TG": 0}


            with ThreadPoolExecutor(max_workers=50) as ex:


                futs = {ex.submit(fetch_url, u_list): s for s, u_list in urls}


                for f in as_completed(futs):


                    done += 1; s = futs[f]


                    try:


                        items = f.result()


                        for c in items: raw.append((s, c))


                        if items: by_src[s] = by_src.get(s, 0) + len(items); by_cat["GitHub" if s.startswith("gh:") else ("TG" if s.startswith("tg:") else "Web")] += len(items)


                    except Exception: pass


                    if not auto_bg and (done % 10 == 0 or done == len(urls)): draw_bar(done, len(urls), "", t2)


            if not auto_bg: print(f"  {_ui_c}-> Собрано: GitHub: {by_cat['GitHub']} | Web: {by_cat['Web']} | TG: {by_cat['TG']}{RST}")


            filtered = smart_prefilter(raw)


            for src, _ in filtered: SRC_STATS[src] = 0


            if not auto_bg: print(f"{_txt_c}{tr('s3')} ({len(raw)} -> {len(filtered)})...{RST}")


            alive_all = run_tcp_filter(filtered, time.time(), silent=auto_bg)


            _live_map = _load_liveness()
            _dead_tail = []
            prio, mid_rest, tail_rest, src_cap = list(), list(), list(), {}; random.shuffle(alive_all)

            for src, uri in alive_all:
                _le = _live_map.get(uri, {})
                _ok_c = int(_le.get("ok", 0))
                _fl_c = int(_le.get("fail", 0))
                if _fl_c >= 3 and _ok_c == 0:
                    _dead_tail.append((src, uri))
                    continue
                if src in prio_tags or (CFG.get("wl_mode", 0) == 1 and is_whitelist_sni(uri)) or _ok_c > 0:
                    prio.append((src, uri))
                elif src_cap.get(src, 0) < 800:
                    mid_rest.append((src, uri))
                    src_cap[src] = src_cap.get(src, 0) + 1
                else:
                    tail_rest.append((src, uri))

            ordered_all = prio + mid_rest + tail_rest + _dead_tail
            alive = ordered_all[:cap]
            save_cache([list(x) for x in ordered_all], len(alive))


        if not auto_bg: print(f"{_txt_c}{tr('s4')} ({len(alive)})...{RST}")


        work = execute_batch_pool(alive, b_workers, b_size, silent=auto_bg)
        try:
            _ok_uris = set()
            if isinstance(work, (list, tuple, set)):
                for _item in work:
                    if isinstance(_item, str):
                        _ok_uris.add(_item)
                    elif isinstance(_item, (list, tuple)) and len(_item) >= 2:
                        _ok_uris.add(_item[1] if isinstance(_item[1], str) and "://" in _item[1] else _item[0])
            for _src, _uri in alive:
                if len(alive) <= 250:
                    _update_node_liveness(_uri, _uri in _ok_uris)
        except Exception:
            pass


    except KeyboardInterrupt:


        STOP_EVENT.set(); time.sleep(0.2); print(f"\n{_ui_c}[!] Стоп. Найдено: {len(work or [])}{RST}")


        if not work: return


    finally: SCAN_BUSY = False


    try:
        finalize_results(work, all_sources, bl, append_existing=from_cache, run_collected=by_src, auto_bg=auto_bg)
    except Exception as _fin_err:
        if not auto_bg:
            print(f"\n\033[91m[!] Ошибка сохранения результатов: {_fin_err}\033[0m")
            try: input("Нажмите Enter...")
            except Exception: pass



class CONSOLE_FONT_INFOEX(ctypes.Structure):


    _fields_ = [("cbSize", wintypes.ULONG), ("nFont", wintypes.DWORD), ("dwFontSize", wintypes._COORD), ("FontFamily", wintypes.UINT), ("FontWeight", wintypes.UINT), ("FaceName", wintypes.WCHAR * 32)]





def apply_win_font(face="Consolas"):


    try:


        h_out = ctypes.windll.kernel32.GetStdHandle(-11)


        cfi = CONSOLE_FONT_INFOEX()


        cfi.cbSize = ctypes.sizeof(CONSOLE_FONT_INFOEX)


        cfi.dwFontSize.X = 0


        cfi.dwFontSize.Y = 18


        cfi.FontFamily = 54


        cfi.FontWeight = 700 if CFG.get("tstyle", 1) == 2 else 400


        cfi.FaceName = face


        ctypes.windll.kernel32.SetCurrentConsoleFontEx(h_out, False, ctypes.byref(cfi))


    except Exception: pass





def style_txt(txt):


    st = CFG.get("tstyle", 1)


    if st == 2: return f"\033[1m{txt}"


    if st == 3: return f"\033[3m{txt}"


    if st == 4: return f"\033[1m» {txt}"


    if st == 5: return f"\033[1;3m» {txt}"


    if st == 6: return f"\033[4m{txt}"


    return txt





TSTYLE_NAMES = {1: "Normal", 2: "Bold", 3: "Italic", 4: "Cyber»", 5: "Glow", 6: "HUD-Line"}





def colorize_logo(b_lines, tick, c):


    gm = CFG.get("grad", 1)


    if gm == 0: return [f"{c}{ln}{RST}" for ln in b_lines]


    res = list()


    for r_i, ln in enumerate(b_lines):


        if gm == 1:


            t = r_i / max(1, len(b_lines) - 1)


            rv, gv, bv = int(138 * (1 - t)), int(79 + 150 * t), 255


            res.append(f"\033[38;2;{rv};{gv};{bv}m{ln}{RST}")


        else:


            out_ch = list()


            for c_i, ch in enumerate(ln):


                if ch == " ": out_ch.append(" ")


                else:


                    ph = (c_i + r_i * 3 + tick * 2) % 24


                    pal = [(138,79,255),(90,140,255),(0,229,255),(0,255,170),(120,255,120),(255,215,0),(255,105,180),(190,80,255)]


                    rv, gv, bv = pal[(ph // 3) % len(pal)]


                    out_ch.append(f"\033[38;2;{rv};{gv};{bv}m{ch}")


            res.append("".join(out_ch) + RST)


    return res





def fmt_ping(ms_str):


    v = int(ms_str[:-2]) if ms_str.endswith("ms") and ms_str[:-2].isdigit() else 9999


    col = "\033[92m" if v <= 250 else ("\033[93m" if v <= 650 else "\033[91m")


    return f"{col}{ms_str:<8}{RST}"





def fmt_spd(spd_str):


    try: v = float(spd_str.rstrip("Mbps"))


    except Exception: v = 0.0


    col = "\033[96m" if v >= 30 else ("\033[92m" if v >= 12 else ("\033[97m" if v > 0 else DIM))


    return f"{col}{spd_str:<10}{RST}"





B_STYLES = {


    1: ("Double", "╔", "═", "╗", "║", "╠", "╣", "╟", "─", "╢", "╚", "╝"),


    2: ("Round",  "╭", "─", "╮", "│", "├", "┤", "├", "─", "┤", "╰", "╯"),


    3: ("Bold",   "┏", "━", "┓", "┃", "┣", "┫", "┠", "─", "┨", "┗", "┛"),


    4: ("Cyber",  "◢", "▀", "◣", "▌", "╠", "═", "╟", "─", "╢", "◥", "◤")


}





def b_ch(idx):


    return B_STYLES.get(CFG.get("bstyle", 1), B_STYLES.get(1)).__getitem__(idx)





def b_line(kind, w=72):


    m = {"top": (1, 2, 3), "mid": (5, 2, 6), "sub": (7, 8, 9), "bot": (10, 2, 11)}.get(kind, (1, 2, 3))


    return f"{b_ch(m.__getitem__(0))}{b_ch(m.__getitem__(1)) * w}{b_ch(m.__getitem__(2))}"





def check_vpn_conflicts():


    try:


        out = subprocess.check_output(["tasklist", "/FO", "CSV", "/NH"], text=True, errors="ignore").lower()


        found = [p for p in ("v2rayn.exe", "hiddify.exe", "nekobox.exe", "nekoray.exe", "clash-verge.exe") if p in out]


        return found.__getitem__(0) if found else ""


    except Exception: return ""





def box_row(txt, c, w=72):


    vis = len(re.sub(r'\033\[[0-9;]*m', '', txt))


    side = b_ch(4)


    return f"{c}{side} {txt}{' ' * max(0, w - 1 - vis)}{c}{side}{RST}"





TRAY_HWND = None





class MIB_IFROW(ctypes.Structure):


    _fields_ = [("wszName", wintypes.WCHAR * 256), ("dwIndex", wintypes.DWORD), ("dwType", wintypes.DWORD), ("dwMtu", wintypes.DWORD), ("dwSpeed", wintypes.DWORD), ("dwPhysAddrLen", wintypes.DWORD), ("bPhysAddr", ctypes.c_ubyte * 8), ("dwAdminStatus", wintypes.DWORD), ("dwOperStatus", wintypes.DWORD), ("dwLastChange", wintypes.DWORD), ("dwInOctets", wintypes.DWORD), ("dwOutOctets", wintypes.DWORD), ("dwInUcastPkts", wintypes.DWORD), ("dwInNUcastPkts", wintypes.DWORD), ("dwInDiscards", wintypes.DWORD), ("dwInErrors", wintypes.DWORD), ("dwInUnknownProtos", wintypes.DWORD), ("dwOutOctets_hi", wintypes.DWORD), ("dwOutUcastPkts", wintypes.DWORD), ("dwOutNUcastPkts", wintypes.DWORD), ("dwOutDiscards", wintypes.DWORD), ("dwOutErrors", wintypes.DWORD), ("dwOutQLen", wintypes.DWORD), ("dwDescrLen", wintypes.DWORD), ("bDescr", ctypes.c_char * 256)]





NET_STATE = {"t": 0.0, "rx": 0, "tx": 0, "base_rx": 0, "base_tx": 0, "dl": 0.0, "ul": 0.0}


UI_CACHE = {"rem_c": 0, "prio_c": 0, "tot_db": 0, "ban_c": 0, "conf_w": ""}





def read_sys_net_bytes():


    try:


        iphlp = ctypes.windll.iphlpapi


        sz = wintypes.DWORD(0)


        iphlp.GetIfTable(None, ctypes.byref(sz), False)


        if sz.value == 0: return 0, 0


        buf = ctypes.create_string_buffer(sz.value)


        if iphlp.GetIfTable(buf, ctypes.byref(sz), False) != 0: return 0, 0


        cnt = struct.unpack_from("<I", buf, 0).__getitem__(0)


        rx_tot, tx_tot, off = 0, 0, 4


        row_sz = ctypes.sizeof(MIB_IFROW)


        for _ in range(min(cnt, 64)):


            if off + row_sz > sz.value: break


            row = MIB_IFROW.from_buffer_copy(buf, off)


            off += row_sz


            if row.dwType in (6, 71, 53) and row.dwOperStatus == 1:


                rx_tot += int(row.dwInOctets)


                tx_tot += int(row.dwOutOctets)


        return rx_tot, tx_tot


    except Exception: return 0, 0





def get_vpn_traffic():


    if not ACTIVE_PROC or ACTIVE_PROC.poll() is not None:


        NET_STATE.update({"t": 0.0, "rx": 0, "tx": 0, "base_rx": 0, "base_tx": 0, "dl": 0.0, "ul": 0.0})


        return "0.0M", "0.0M", "0MB"


    rx, tx = read_sys_net_bytes()


    now = time.time()


    if NET_STATE["t"] > 0 and rx >= NET_STATE["rx"] and tx >= NET_STATE["tx"] and now - NET_STATE["t"] >= 0.4:


        dt = now - NET_STATE["t"]


        NET_STATE["dl"] = max(0.0, ((rx - NET_STATE["rx"]) * 8) / (dt * 1_000_000))


        NET_STATE["ul"] = max(0.0, ((tx - NET_STATE["tx"]) * 8) / (dt * 1_000_000))


        NET_STATE.update({"t": now, "rx": rx, "tx": tx})


    elif NET_STATE["t"] == 0 and rx > 0:


        NET_STATE.update({"t": now, "rx": rx, "tx": tx, "base_rx": rx, "base_tx": tx})


    tot_mb = max(0, (rx - NET_STATE["base_rx"]) + (tx - NET_STATE["base_tx"])) / (1024 * 1024)


    return f"{NET_STATE['dl']:.1f}M", f"{NET_STATE['ul']:.1f}M", f"{tot_mb:.1f}MB"





def ui_telemetry_worker():


    while True:


        try:


            ci, db = load_cache(), load_src_db()


            UI_CACHE["rem_c"] = max(0, len(ci.get("nodes", list())) - ci.get("offset", 0))


            UI_CACHE["prio_c"] = sum(1 for v in db.values() if v.get("prio", False))


            UI_CACHE["tot_db"] = len(db)


            UI_CACHE["ban_c"] = len(load_bl())


            UI_CACHE["conf_w"] = check_vpn_conflicts()


            ts = shutil.get_terminal_size((120, 30))


            UI_CACHE["rpanel"] = build_right_panel(_get_visual_colors(CFG.get("color", "\033[96m"))[0] if "_get_visual_colors" in globals() else CFG["color"], min(54, max(80, ts.columns) - 81)) if ts.columns >= 116 else list()


        except Exception: pass


        time.sleep(0.8)





def notify_tray(title, msg):


    add_log(f"{title}: {msg}")


    if not TRAY_HWND: return


    try:


        nid = NOTIFYICONDATAW(cbSize=ctypes.sizeof(NOTIFYICONDATAW), hWnd=TRAY_HWND, uID=1, uFlags=0x10, szInfo=msg[:250], szInfoTitle=title[:60], dwInfoFlags=1)


        ctypes.windll.shell32.Shell_NotifyIconW(1, ctypes.byref(nid))


    except Exception: pass





MUSIC_TRACKS = {1: "Cyber Night", 2: "8-Bit Arcade", 3: "Retro Wave", 4: "Deep Focus"}





def build_synth_wav():


    trk = CFG.get("music_track", 1)


    vol_k = max(0.0, min(1.0, int(CFG.get("music_vol", 60)) / 100.0))


    wav_p = os.path.abspath(f"netpulse_bgm_long_{trk}.wav")


    sr = 22050


    melodies = {


        1: (0.55, [


            (220.0, 110.0), (261.63, 110.0), (329.63, 110.0), (293.66, 110.0), (246.94, 98.0), (261.63, 98.0), (293.66, 98.0), (246.94, 98.0),


            (196.0, 87.31), (246.94, 87.31), (293.66, 87.31), (349.23, 87.31), (329.63, 82.41), (293.66, 82.41), (261.63, 82.41), (246.94, 82.41),


            (220.0, 110.0), (329.63, 110.0), (392.0, 110.0), (349.23, 110.0), (329.63, 98.0), (293.66, 98.0), (261.63, 98.0), (293.66, 98.0),


            (174.61, 87.31), (220.0, 87.31), (261.63, 87.31), (329.63, 87.31), (293.66, 82.41), (246.94, 82.41), (220.0, 110.0), (0.0, 110.0),


            (261.63, 130.81), (329.63, 130.81), (392.0, 130.81), (440.0, 130.81), (392.0, 110.0), (349.23, 110.0), (329.63, 110.0), (293.66, 110.0),


            (246.94, 98.0), (293.66, 98.0), (349.23, 98.0), (329.63, 98.0), (293.66, 82.41), (246.94, 82.41), (220.0, 110.0), (220.0, 110.0)


        ]),


        2: (0.28, [


            (329.63, 164.81), (0.0, 164.81), (261.63, 130.81), (329.63, 164.81), (392.0, 196.0), (0.0, 196.0), (196.0, 98.0), (0.0, 98.0),


            (261.63, 130.81), (0.0, 130.81), (196.0, 98.0), (0.0, 98.0), (164.81, 82.41), (0.0, 82.41), (220.0, 110.0), (246.94, 123.47),


            (233.08, 116.54), (220.0, 110.0), (196.0, 98.0), (329.63, 164.81), (392.0, 196.0), (440.0, 220.0), (349.23, 174.61), (392.0, 196.0),


            (0.0, 164.81), (329.63, 164.81), (261.63, 130.81), (293.66, 146.83), (246.94, 123.47), (0.0, 123.47), (261.63, 130.81), (0.0, 130.81),


            (392.0, 196.0), (369.99, 185.0), (349.23, 174.61), (311.13, 155.56), (329.63, 164.81), (0.0, 164.81), (207.65, 103.83), (220.0, 110.0),


            (261.63, 130.81), (0.0, 130.81), (220.0, 110.0), (261.63, 130.81), (293.66, 146.83), (0.0, 146.83), (196.0, 98.0), (0.0, 98.0),


            (392.0, 196.0), (369.99, 185.0), (349.23, 174.61), (311.13, 155.56), (329.63, 164.81), (0.0, 164.81), (523.25, 261.63), (0.0, 261.63),


            (523.25, 261.63), (523.25, 261.63), (0.0, 196.0), (392.0, 196.0), (329.63, 164.81), (261.63, 130.81), (220.0, 110.0), (0.0, 110.0)


        ]),


        3: (0.40, [


            (146.83, 73.42), (220.0, 73.42), (293.66, 73.42), (349.23, 73.42), (329.63, 73.42), (293.66, 73.42), (220.0, 73.42), (261.63, 73.42),


            (130.81, 65.41), (196.0, 65.41), (261.63, 65.41), (329.63, 65.41), (293.66, 65.41), (261.63, 65.41), (196.0, 65.41), (220.0, 65.41),


            (110.0, 55.0), (164.81, 55.0), (220.0, 55.0), (261.63, 55.0), (293.66, 55.0), (261.63, 55.0), (220.0, 55.0), (196.0, 55.0),


            (123.47, 61.74), (185.0, 61.74), (246.94, 61.74), (293.66, 61.74), (329.63, 61.74), (293.66, 61.74), (246.94, 61.74), (220.0, 61.74),


            (293.66, 73.42), (349.23, 73.42), (440.0, 73.42), (523.25, 73.42), (440.0, 73.42), (392.0, 73.42), (349.23, 73.42), (329.63, 73.42),


            (261.63, 65.41), (329.63, 65.41), (392.0, 65.41), (440.0, 65.41), (392.0, 65.41), (329.63, 65.41), (293.66, 65.41), (261.63, 65.41)


        ]),


        4: (0.85, [


            (174.61, 87.31), (220.0, 87.31), (261.63, 87.31), (329.63, 87.31), (293.66, 98.0), (246.94, 98.0), (196.0, 98.0), (220.0, 98.0),


            (164.81, 82.41), (196.0, 82.41), (246.94, 82.41), (293.66, 82.41), (261.63, 110.0), (220.0, 110.0), (196.0, 110.0), (174.61, 110.0),


            (146.83, 73.42), (174.61, 73.42), (220.0, 73.42), (261.63, 73.42), (246.94, 98.0), (220.0, 98.0), (196.0, 98.0), (164.81, 98.0),


            (130.81, 65.41), (164.81, 65.41), (196.0, 65.41), (246.94, 65.41), (220.0, 110.0), (196.0, 110.0), (174.61, 110.0), (0.0, 110.0)


        ])


    }


    step_dur, seq = melodies.get(trk, melodies.get(1))


    tot_samples = int(sr * step_dur * len(seq))


    buf = bytearray()


    for i in range(tot_samples):


        t = i / sr


        idx = int(t / step_dur) % len(seq)


        local_t = t - int(t / step_dur) * step_dur


        f_lead, f_bass = seq.__getitem__(idx)


        att = min(1.0, local_t / 0.02)


        dec = max(0.2, 1.0 - (local_t / step_dur) * 0.55)


        lead = (1.0 if math.sin(2 * math.pi * f_lead * t) >= 0 else -1.0) if (trk == 2 and f_lead > 0) else (math.sin(2 * math.pi * f_lead * t) if f_lead > 0 else 0.0)


        bass = math.sin(2 * math.pi * f_bass * t) if f_bass > 0 else 0.0


        sample = int(3800 * vol_k * att * dec * (0.52 * lead + 0.48 * bass))


        buf += struct.pack("<h", max(-32767, min(32767, sample)))


    with open(wav_p, "wb") as f:


        f.write(b"RIFF" + struct.pack("<I", 36 + len(buf)) + b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, 1, sr, sr * 2, 2, 16) + b"data" + struct.pack("<I", len(buf)) + buf)


    return wav_p





import queue


PLAYLIST_FILES, PLAYLIST_IDX, NOW_PLAYING = list(), 0, ""


MUSIC_Q = queue.Queue()





def scan_playlist():


    global PLAYLIST_FILES, PLAYLIST_IDX


    app_music = os.path.abspath("music")


    os.makedirs(app_music, exist_ok=True)


    d = CFG.get("music_dir", "").strip().strip('"')


    target_dir = d if (d and os.path.isdir(d)) else app_music


    exts = (".mp3", ".wav", ".wma", ".mid")


    files = [os.path.join(target_dir, f) for f in sorted(os.listdir(target_dir)) if f.lower().endswith(exts)]


    if CFG.get("music_shuffle", True): random.shuffle(files)


    PLAYLIST_FILES = files


    PLAYLIST_IDX = 0





def playlist_folders_ui():


    c = CFG["color"]
    _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(CFG.get("color", "\033[96m")) if "_get_visual_colors" in globals() else (CFG["color"], CFG["color"], CFG["color"], "auto")



    root_m = os.path.abspath("music")


    os.makedirs(root_m, exist_ok=True)


    while True:


        os.system("cls" if os.name == "nt" else "clear")


        subs = [d for d in sorted(os.listdir(root_m)) if os.path.isdir(os.path.join(root_m, d))]


        cur_d = os.path.abspath(CFG.get("music_dir", "")) if CFG.get("music_dir", "").strip() else root_m


        print(f"{c}{b_line('top', 72)}\n{box_row('МЕНЕДЖЕР ПАПОК-ПЛЕЙЛИСТОВ (MUSIC FOLDERS)', c)}\n{b_line('bot', 72)}{RST}")


        cnt0 = len([f for f in os.listdir(root_m) if f.lower().endswith((".mp3", ".wav", ".wma", ".mid"))])


        act0 = f" {c}◀ АКТИВНА{RST}" if cur_d == root_m else ""


        print(f"  {c}0.{RST} Общая папка music\\ ({cnt0} трек.){act0}")


        for idx, name in enumerate(subs, 1):


            fp = os.path.join(root_m, name)


            cnt = len([f for f in os.listdir(fp) if f.lower().endswith((".mp3", ".wav", ".wma", ".mid"))])


            act_m = f" {c}◀ АКТИВНА{RST}" if cur_d == fp else ""


            print(f"  {c}{idx}.{RST} {name} ({cnt} трек.){act_m}")


        print(f"\n{c}Команды:{RST} [0..{len(subs)}] Выбрать | [N] Создать папку | [R №] Переименовать | [O] Открыть в Проводнике | [Enter] Назад")


        cmd = ru2en(input("\n> ").strip()).upper()


        if not cmd: break


        elif cmd == "O": os.startfile(cur_d)


        elif cmd == "N":


            nm = re.sub(r'[\\/:*?"<>|]', '', input("Название новой папки-плейлиста > ").strip())


            if nm:


                new_p = os.path.join(root_m, nm)


                os.makedirs(new_p, exist_ok=True)


                CFG["music_dir"] = new_p; CFG["music_file"] = ""; CFG["music"] = True


                scan_playlist(); save_cfg(); apply_music_state()


                print(f"{c}[+] Папка «{nm}» создана и выбрана!{RST}"); time.sleep(0.9)


        elif cmd.startswith("R"):


            num_s = "".join(ch for ch in cmd if ch.isdigit())


            if num_s and 1 <= int(num_s) <= len(subs):


                old_name = subs.__getitem__(int(num_s) - 1)


                new_name = re.sub(r'[\\/:*?"<>|]', '', input(f"Новое название для «{old_name}» > ").strip())


                if new_name and new_name != old_name:


                    old_p, new_p = os.path.join(root_m, old_name), os.path.join(root_m, new_name)


                    os.rename(old_p, new_p)


                    if cur_d == old_p: CFG["music_dir"] = new_p; CFG["music_file"] = ""; scan_playlist(); save_cfg(); apply_music_state()


        elif cmd.isdigit() and 0 <= int(cmd) <= len(subs):


            target_p = root_m if int(cmd) == 0 else os.path.join(root_m, subs.__getitem__(int(cmd) - 1))


            CFG["music_dir"] = "" if int(cmd) == 0 else target_p


            scan_playlist()


            CFG["music_file"] = PLAYLIST_FILES.__getitem__(0) if PLAYLIST_FILES else ""


            CFG["music"] = True; save_cfg(); apply_music_state()


            if PLAYLIST_FILES: print(f"{c}[+] Играет ({len(PLAYLIST_FILES)} трек.): {os.path.basename(CFG['music_file'])}{RST}")


            else: print("\033[93m[!] В этой папке пока нет треков — нажмите [O] и закиньте .mp3/.wav!\033[0m")


            time.sleep(1.1)





def next_music_track():


    global PLAYLIST_IDX


    if not PLAYLIST_FILES: scan_playlist()


    if PLAYLIST_FILES:


        PLAYLIST_IDX = (PLAYLIST_IDX + 1) % len(PLAYLIST_FILES)


        CFG["music_file"] = PLAYLIST_FILES.__getitem__(PLAYLIST_IDX)


    apply_music_state()





def apply_music_state():


    MUSIC_Q.put("APPLY")





def playlist_watcher_loop():


    global NOW_PLAYING


    ps_proc = None


    def _stop_all():


        nonlocal ps_proc


        winsound.PlaySound(None, 0)


        if ps_proc:


            try: ps_proc.kill()


            except Exception: pass


            ps_proc = None


    def _do_apply():


        nonlocal ps_proc


        global NOW_PLAYING


        _stop_all()


        if not CFG.get("music", False):


            NOW_PLAYING = ""


            return


        if not PLAYLIST_FILES:


            scan_playlist()


            if PLAYLIST_FILES: CFG["music_file"] = PLAYLIST_FILES.__getitem__(0)


        custom = CFG.get("music_file", "").strip().strip('"')


        vol = max(0, min(100, int(CFG.get("music_vol", 60)))) / 100.0


        if custom and os.path.exists(custom):


            NOW_PLAYING = os.path.basename(custom)


            if custom.lower().endswith(".wav"):


                winsound.PlaySound(custom, winsound.SND_FILENAME | winsound.SND_ASYNC | (0 if len(PLAYLIST_FILES) >= 2 else winsound.SND_LOOP))


            else:


                uri_p = pathlib.Path(custom).as_uri() if "pathlib" in globals() else ("file:///" + os.path.abspath(custom).replace("\\", "/"))


                ps_code = f"Add-Type -AssemblyName presentationCore; $p = New-Object System.Windows.Media.MediaPlayer; $p.Volume = {vol:.2f}; $p.Open([uri]'{uri_p}'); $p.Play(); while($true){{ Start-Sleep -Milliseconds 500; if($p.NaturalDuration.HasTimeSpan -and $p.Position -ge $p.NaturalDuration.TimeSpan){{ break }} }}"


                _cf = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)


                ps_proc = subprocess.Popen(["powershell", "-NoProfile", "-WindowStyle", "Hidden", "-Command", ps_code], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=_cf)


        else:


            path = build_synth_wav()


            NOW_PLAYING = MUSIC_TRACKS.get(CFG.get("music_track", 1), "Cyber Night")


            winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)


    while True:


        try:


            cmd = MUSIC_Q.get(timeout=1.0)


            if cmd == "APPLY": _do_apply()


        except queue.Empty:


            if CFG.get("music", False) and ps_proc and ps_proc.poll() is not None and len(PLAYLIST_FILES) >= 2:


                next_music_track()


        except Exception: pass





GAME_QUOTES = [


    "«Если жизнь даёт тебе серверы — не делай VPN, СОЖГИ ИХ! Заставь жизнь забрать их обратно!» — Cave Johnson",


    "«Просыпайся, Самурай. Нам нужно пробить этот фаервол.» — Cyberpunk 2077",


    "«Нужный прокси в ненужном месте может перевернуть весь интернет.» — G-Man",


    "«Туннель. Туннель никогда не меняется...» — Fallout",


    "«Иди своей дорогой, Сталкер. Пинг 200ms — это ещё не аномалия.» — S.T.A.L.K.E.R.",


    "«Ветер воет... Похоже, ТСПУ снова штормит.» — Весьмак 3",


    "«СОЕДИНЕНИЕ ВОССТАНОВЛЕНО» — Dark Souls",


    "«Тортик — это ложь, а вот VLESS Reality на 40 Mbps — чистая правда.» — GLaDOS",


    "«Если не мы, то кто? Пробиваемся на поверхность сети!» — Metro Exodus",


    "«Следуй за белым пакетом, Нео...» — The Matrix"


]


BOOT_QUOTE = random.choice(GAME_QUOTES)





def easter_egg_ui():


    c = CFG["color"]
    _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(CFG.get("color", "\033[96m")) if "_get_visual_colors" in globals() else (CFG["color"], CFG["color"], CFG["color"], "auto")



    os.system("cls" if os.name == "nt" else "clear")


    print(f"{c}{b_line('top', 72)}\n{box_row('NETPULSE • СЕКРЕТНЫЙ АРХИВ ПАСХАЛОК (EASTER EGGS)', c)}\n{b_line('bot', 72)}{RST}\n")


    for idx, q in enumerate(GAME_QUOTES, 1):


        print(f"  {c}{idx:02d}.{RST} {q}")


    input(f"\n{tr('back')}")





def splash_screen():


    if "--tray" in sys.argv: return


    c = CFG["color"]


    b_lines = list(BANNERS.get(CFG.get("font", 1), list(BANNERS.values()))).__getitem__(1)


    _phrase_pool = [


        "Инициализация ядер Xray & sing-box...",


        "Загрузка фильтров белых списков (RU-SNI)...",


        "Подготовка телеметрии и HUD-интерфейса...",


        "Калибровка шлюзов Aperture & Black Mesa...",


        "Aperture Science напоминает: торт — это ложь, а пинг лучше держать низким...",


        "Сектор C Black Mesa готов к тесту каскадного резонанса сокетов...",


        "Прогрев туннельных каналов и сокетов...",


        "Синхронизация плейлистов и модулей мультитула...",


        "Проверка целостности маршрутов и буферов...",


        "Активация протоколов обхода и контроля трафика...",


        "Запуск диагностических узлов и кэш-буферов..."


    ]


    try:


        import random as _rnd


        _picked = _rnd.sample(_phrase_pool[:-1], 3)


        _boot_line = _rnd.choice(_phrase_pool)


    except Exception:


        _picked = _phrase_pool[:3]


        _boot_line = _phrase_pool[3]


    steps = _picked + ["Готово к запуску NETPULSE V3.2 • Интернет-мультитул!"]


    os.system("cls" if os.name == "nt" else "clear")


    sys.stdout.write("\033[?25l")


    threading.Thread(target=lambda: (None, None, None), daemon=True).start()


    try:


        for i in range(1, 21):


            ts = shutil.get_terminal_size((120, 30))


            pad_y = max(2, (ts.lines - 14) // 2)


            pad_x = " " * max(2, (ts.columns - 74) // 2)


            logo = colorize_logo(b_lines, i, c)


            pct = i * 5


            fill = int(56 * i // 20)


            bar = ("█" * fill) + (f"{DIM}━{RST}{c}" * (56 - fill))


            st_txt = steps.__getitem__(min(3, (i - 1) // 5))


            out = ["\033[H", "\n" * pad_y]


            for ln in logo: out.append(f"{pad_x}{ln}\n")


            out.append(f"\n{pad_x}{c}  ┫{bar}┣ {pct:3d}%{RST}\n")


            _q_disp = _boot_line if ((i - 1) // 5) < 3 else BOOT_QUOTE


            out.append(f"{pad_x}  {DIM}{st_txt:<50}{RST}\n{' ' * max(1, (ts.columns - len(_q_disp)) // 2)}{c}{_q_disp[:ts.columns - 2]}{RST}\n")


            sys.stdout.write("".join(out))


            sys.stdout.flush()


            time.sleep(0.15)


    finally:


        sys.stdout.write("\033[?25h")





def start_hud_overlay():


    def _run():


        import tkinter as tk


        u32 = ctypes.windll.user32


        root = tk.Tk()


        root.overrideredirect(True)


        root.attributes("-topmost", True)


        root.configure(bg="#090910", highlightthickness=2, highlightbackground="#8A4FFF")


        frm = tk.Frame(root, bg="#090910", padx=12, pady=5)


        frm.pack()


        lbl_top = tk.Label(frm, text="⚡ NETPULSE V3.2 • Интернет-мультитул", font=("Consolas", 10, "bold"), fg="#8A4FFF", bg="#090910", anchor="w")


        lbl_top.pack(fill="x")


        lbl_bot = tk.Label(frm, text="VPN: OFF", font=("Consolas", 9, "bold"), fg="#7A7A9A", bg="#090910", anchor="w")


        lbl_bot.pack(fill="x")


        root.update_idletasks()


        hwnd = u32.GetParent(root.winfo_id()) or root.winfo_id()


        ex = u32.GetWindowLongW(hwnd, -20)


        u32.SetWindowLongW(hwnd, -20, ex | 0x80000 | 0x20 | 0x08000000)


        def tick_hud():


            if not CFG.get("overlay", True):


                root.withdraw()


            else:


                root.deiconify()


                root.attributes("-alpha", max(0.5, min(1.0, CFG.get("ov_alpha", 100) / 100.0)))


                hx = CFG.get("cname", "#8A4FFF")


                fg_c = hx if hx.startswith("#") else "#9D4EDD"


                root.configure(highlightbackground=fg_c)


                ost = CFG.get("ov_style", 1)


                if ACTIVE_NAME:


                    rx_s, tx_s, tot_s = get_vpn_traffic()


                    up_m = int((time.time() - ACTIVE_START) // 60) if ACTIVE_START > 0 else 0


                    cc_t = ACTIVE_CC if ACTIVE_CC else "VPN"


                    if ost == 2:


                        lbl_top.config(text=f"⚡ {cc_t} │ ↓{rx_s} ↑{tx_s} │ {up_m}m", fg="#00FFAA")


                        lbl_bot.pack_forget()


                    else:


                        if not lbl_bot.winfo_ismapped(): lbl_bot.pack(fill="x")


                        lbl_top.config(text=f"● LIVE │ {cc_t} │ UP {up_m}m │ {tot_s}", fg="#00FFAA")


                        lbl_bot.config(text=f"↓ {rx_s}   ↑ {tx_s}", fg=fg_c)


                else:


                    if ost == 2:


                        lbl_top.config(text="◈ NETPULSE • VPN OFF", fg=fg_c)


                        lbl_bot.pack_forget()


                    else:


                        if not lbl_bot.winfo_ismapped(): lbl_bot.pack(fill="x")


                        lbl_top.config(text="◈ NETPULSE V3.2 • Интернет-мультитул • IDLE", fg=fg_c)


                        lbl_bot.config(text="VPN: OFF (T1–T5 Пуск)", fg="#7A7A9A")


                root.update_idletasks()


                sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()


                w, h = root.winfo_reqwidth(), root.winfo_reqheight()


                pos = CFG.get("ov_pos", 1)


                gx = (sw - w - 16) if pos in (1, 3) else 16


                gy = 44 if pos in (1, 2) else (sh - h - 54)


                root.geometry(f"+{gx}+{gy}")


            root.after(1000, tick_hud)


        tick_hud()


        root.mainloop()


    threading.Thread(target=_run, daemon=True).start()


def auto_heal_top(force=False):
    c = CFG.get("color", "")
    if not os.path.exists("best_configs.txt"):
        if force:
            print(f"\033[93m[!] Файл best_configs.txt не найден.\033[0m")
            input("\nEnter для возврата...")
        return 0
    try:
        with open("best_configs.txt", "r", encoding="utf-8") as f:
            rows = [ln.strip() for ln in f if ln.strip()]
    except Exception as exc:
        if force:
            print(f"\033[91m[!] Ошибка чтения best_configs.txt: {exc}\033[0m")
            input("\nEnter для возврата...")
        return 0
    if len(rows) < 2 and not force:
        return 0
    if force:
        os.system("cls" if os.name == "nt" else "clear")
        print(f"{c}=== АВТО-ЛЕЧЕНИЕ ТОП-СЕРВЕРОВ ==={RST}")
        print(f"[*] Проверяю Топ-{min(10, len(rows))} узлов...")
    top_n, rest = rows[:10], rows[10:]
    fav_bases = {first(x.split("#"), x) for x in load_favs()} if "load_favs" in globals() else set()
    alive_top = []
    removed_cnt = 0
    for ln in top_n:
        uri_clean = first(ln.split("#"), ln)
        is_ok = run_single_test(uri_clean, False, False) is not None
        if is_ok or uri_clean in fav_bases:
            alive_top.append(ln)
        else:
            removed_cnt += 1
    if removed_cnt > 0:
        with open("best_configs.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(alive_top + rest) + ("\n" if (alive_top + rest) else ""))
        notify_tray("NETPULSE Auto-Heal", f"Удалено мёртвых из Топ-{len(top_n)}: {removed_cnt}")
    if force:
        print(f"[+] Готово! Удалено мёртвых: {removed_cnt}, осталось в списке: {len(alive_top + rest)}")
        input("\nEnter для возврата...")
    return removed_cnt

def auto_heal_loop():


    while True:


        time.sleep(1200)


        if SCAN_BUSY or not os.path.exists("best_configs.txt"): continue


        try:


            rows = [ln.strip() for ln in open("best_configs.txt", encoding="utf-8") if ln.strip()]


            if len(rows) < 3: continue


            top_n, rest = rows[:10], rows[10:]


            alive_top = [ln for ln in top_n if run_single_test(first(ln.split("#"), ln), False, False) is not None]


            if len(alive_top) < len(top_n):


                with open("best_configs.txt", "w", encoding="utf-8") as f: f.write("\n".join(alive_top + rest))


                notify_tray("NETPULSE Auto-Heal", f"Удалено мёртвых из Топ-10: {len(top_n) - len(alive_top)}")


        except Exception: pass





def _ensure_utf8_console():


    if os.name == 'nt':


        try:


            k32 = ctypes.windll.kernel32


            k32.SetConsoleOutputCP(65001)


            k32.SetConsoleCP(65001)


        except Exception:


            pass





def render_pulse_bar(tick, width, c):


    _ensure_utf8_console()


    bars = "▁▂▃▄▅▆▇█"


    if CFG.get("music", False):


        eq = list()


        for i in range(width):


            v = abs(math.sin(i * 0.42 + tick * 0.55) * 4.2 + math.cos(i * 0.95 - tick * 0.85) * 2.8)


            if (i + tick) % 7 == 0: v += 1.8


            eq.append(bars.__getitem__(min(7, max(0, int(v)))))


        tag = f" ♪ {NOW_PLAYING[:24]} " if NOW_PLAYING else ""


        if tag and len(tag) < width - 8:


            mid = (width - len(tag)) // 2


            line = "".join(eq[:mid]) + f"\033[97m{tag}{c}" + "".join(eq[mid + len(tag):])


            return f"{c}{line}{RST}"


        return f"{c}{''.join(eq)}{RST}"


    wave_bars = "▁▂▃▄▅▆▇█▇▆▅▄▃▂"


    step = 2 if (ACTIVE_NAME or SCAN_BUSY) else 1


    return f"{c}{''.join(wave_bars.__getitem__((i + tick * step) % len(wave_bars)) for i in range(width))}{RST}"






import datetime as _dt_vis

_SEASON_PALETTE = {
    "winter": {
        "ui": "\033[38;5;39m",
        "txt": "\033[97m",
        "bg": "\033[38;5;117m",
        "chars": ("*", ".", "+", "·", "❄"),
        "label": "Зима",
    },
    "spring": {
        "ui": "\033[92m",
        "txt": "\033[38;5;120m",
        "bg": "\033[38;5;48m",
        "chars": ("~", "+", ".", "^", "*"),
        "label": "Весна",
    },
    "summer": {
        "ui": "\033[38;2;255;215;0m",
        "txt": "\033[93m",
        "bg": "\033[38;5;214m",
        "chars": ("*", "~", "+", ".", ":"),
        "label": "Лето",
    },
    "autumn": {
        "ui": "\033[38;5;208m",
        "txt": "\033[38;2;255;80;80m",
        "bg": "\033[38;5;166m",
        "chars": (",", "/", "~", ".", "*"),
        "label": "Осень",
    },
}

def _resolve_season_key() -> str:
    s = str(CFG.get("season", "auto") or "auto").strip().lower()
    if s in _SEASON_PALETTE:
        return s
    m = _dt_vis.datetime.now().month
    if m in (12, 1, 2):
        return "winter"
    if m in (3, 4, 5):
        return "spring"
    if m in (6, 7, 8):
        return "summer"
    return "autumn"

def _resolve_custom_color(key_name: str, fallback: str) -> str:
    val = str(CFG.get(key_name, "") or "").strip()
    if not val or val == "auto":
        return fallback
    if "COLORS" in globals() and val in COLORS:
        entry = COLORS[val]
        if isinstance(entry, (list, tuple)) and entry:
            return str(entry[0])
    low = val.lower()
    if "COLORS" in globals():
        for _k, _entry in COLORS.items():
            if isinstance(_entry, (list, tuple)) and len(_entry) >= 2:
                if low in str(_entry[1]).lower():
                    return str(_entry[0])
    alias_map = {
        "green": "\033[92m", "cyan": "\033[96m", "purple": "\033[95m",
        "amber": "\033[93m", "yellow": "\033[93m", "white": "\033[97m",
        "red": "\033[91m", "blue": "\033[38;5;39m", "mint": "\033[38;5;48m",
        "orange": "\033[38;5;208m", "pink": "\033[38;5;198m", "violet": "\033[38;2;138;43;226m",
        "gold": "\033[38;2;255;215;0m", "aqua": "\033[38;2;0;255;170m", "coral": "\033[38;2;255;80;80m",
    }
    if low in alias_map:
        return alias_map[low]
    hx = low.lstrip("#")
    if len(hx) == 6 and all(c in "0123456789abcdef" for c in hx):
        return f"\033[38;2;{int(hx[0:2],16)};{int(hx[2:4],16)};{int(hx[4:6],16)}m"
    if val.startswith("\033"):
        return val
    return fallback

def _get_visual_colors(base_c: str = ""):
    s_key = _resolve_season_key()
    s_cfg = _SEASON_PALETTE.get(s_key, {})
    s_mode = str(CFG.get("season", "auto") or "auto").strip().lower()
    use_season_col = (s_mode != "off")
    ui_fb = s_cfg.get("ui", base_c or CFG.get("color", "\033[96m")) if use_season_col else (base_c or CFG.get("color", "\033[96m"))
    txt_fb = s_cfg.get("txt", base_c or CFG.get("color", "\033[96m")) if use_season_col else (base_c or CFG.get("color", "\033[96m"))
    bg_fb = s_cfg.get("bg", base_c or CFG.get("color", "\033[96m")) if use_season_col else (base_c or CFG.get("color", "\033[96m"))
    return (
        _resolve_custom_color("ui_color", ui_fb),
        _resolve_custom_color("txt_color", txt_fb),
        _resolve_custom_color("bg_color", bg_fb),
        s_key,
    )

def _apply_seasonal_bg_grid(grid, bg_type, tick):
    if not grid or str(CFG.get("season", "auto") or "auto").strip().lower() == "off":
        return grid
    s_key = _resolve_season_key()
    chars = _SEASON_PALETTE.get(s_key, {}).get("chars")
    if not chars:
        return grid
    out = []
    for r_i, row in enumerate(grid):
        row_chars = list(row) if not isinstance(row, list) else list(row)
        for c_i, ch in enumerate(row_chars):
            if ch not in (" ", ""):
                row_chars[c_i] = chars[(r_i * 3 + c_i + int(tick)) % len(chars)]
        out.append("".join(row_chars) if isinstance(row, str) else row_chars)
    return out


def render_bg(bg_type, tick, w=78, h=28):
    w = max(10, int(w))


    h = max(4, int(h))


    grid = list((list((" " * w)) for _ in range(h)))


    if bg_type == 1:


        for x in range(w): grid[h - 2][x] = "─────────╲╱╲──/\\──╲/─────────"[(x + tick) % 29]


    elif bg_type == 2:


        for col in range(2, w - 2, 4):


            y = (tick + col * 3) % h; grid[y][col], grid[(y - 1) % h][col] = "01011001"[(col + tick) % 8], "01011001"[(col + tick + 1) % 8]


    elif bg_type == 3:


        for row in range(1, h - 1, 3):


            x = (tick * 2 + row * 7) % (w - 4); grid[row][x], grid[row][x + 1], grid[row][x + 2] = "·", "•", "»"


    elif bg_type == 4:


        for i in range(18): grid[(i * 7) % (h - 2)][(i * 17 + (tick if i % 2 == 0 else 0)) % w] = "+" if (tick + i) % 3 == 0 else "."


    elif bg_type == 5:


        for r in range(1, 12):


            x, y = int(w // 2 + r * 2.2 * (1 if (tick % 4) in (0, 1) else -1)), int(h // 2 + (r // 2) * (1 if (tick % 4) in (1, 2) else -1))


            if 0 <= x < w and 0 <= y < h - 1: grid[y][x] = "o"


    elif bg_type == 6:


        for y in range(h - 1):


            p1 = (y + tick) % 12; off = p1 if p1 < 6 else 12 - p1;


            x1, x2 = 2 + off * 2, w - 4 - off * 2;


            if 0 <= x1 < w: grid[y][x1] = "●"


            if 0 <= x2 < w: grid[y][x2] = "○"


            if off == 3:


                for mx in range(x1 + 1, x2, 3): grid[y][mx] = "·"


    elif bg_type == 7:


        for i in range(28): grid[(i * 5 + tick * 2) % (h - 1)][(i * 13 + tick) % (w - 2)] = "/"


    elif bg_type == 8:


        for x in range(w):


            y = (h // 2) + [0, 1, 2, 2, 1, 0, -1, -2, -2, -1][(x + tick) % 10] * 2


            if 0 <= y < h - 1: grid[y][x] = "~"


    elif bg_type == 9:


        for i in range(24): grid[(i * 13 + (tick // 3) * 7) % (h - 1)][(i * 29 + (tick // 2) * 11) % w] = "*✦·+°"[(i + tick) % 5]


    elif bg_type == 10:


        span = h - 2; pos = tick % (span * 2); y = pos if pos < span else (span * 2 - pos)


        for x in range(1, w - 1): grid[y][x] = "═" if x % 2 == 0 else "─"


    _g_out = grid
    return _apply_seasonal_bg_grid(_g_out, bg_type, tick) if '_apply_seasonal_bg_grid' in globals() else _g_out




def section_pulse_line(width=None, c=None):


    col = c or CFG.get("color", "\033[96m")


    try:


        term_w = os.get_terminal_size().columns


    except Exception:


        term_w = 80


    bar_w = width if width is not None else min(74, max(24, term_w - 4))


    bar_w = max(12, min(int(bar_w), max(12, term_w - 2)))


    return render_pulse_bar(int(time.time() * 4), bar_w, col)





def section_bg_strip(row_idx=0, width=None, c=None, rows=2):


    bg_t = CFG.get("bg", 6)


    if not bg_t:


        return ""


    col = c or CFG.get("color", "\033[96m")


    try:


        term_w = os.get_terminal_size().columns


    except Exception:


        term_w = 80


    bw = width if width is not None else min(74, max(24, term_w - 4))


    bw = max(12, min(int(bw), max(12, term_w - 2)))


    tick = int(time.time() * 6)


    grid = render_bg(bg_t, tick, w=bw, h=8)


    if not grid:


        return ""


    out_lines = []


    for r_off in range(max(1, int(rows))):


        line_txt = "".join(grid[(row_idx + r_off) % len(grid)]).rstrip()


        if line_txt:


            out_lines.append(f"  {DIM}{col}{line_txt}{RST}")


    return "\n".join(out_lines)








def apply_preset_ui():


    c = CFG["color"]


    keys = ("wl_mode", "proto", "max_ping", "min_speed", "limit", "src", "repos", "gh_lang", "speed", "mode", "target")


    while True:


        os.system("cls" if os.name == "nt" else "clear")


        up = CFG.setdefault("user_presets", {})


        print(c + "╔" + "═" * 72 + "╗" + RST + "\n" + box_row(style_txt("HUNT PRESETS • БЫСТРЫЕ ПРОФИЛИ ОХОТЫ И СВОИ СЛОТЫ") + RST, c) + "\n" + c + "╚" + "═" * 72 + "╝" + RST)


        print("  1. Мобильный / Белые списки (Строго RU-SNI • VLESS+HY2 • Пинг < 800ms)")


        print("  2. Турбо-сбор (Максимум баз • Все протоколы • Лимит 300 • Без порогов)")


        print("  3. Гейминг / Стриминг 4K (Скорость > 20 Mbps • Пинг < 350ms • Без SS)")


        print("  4. Сбалансированный стандарт (АВТО CDN • Лимит 150 • Все протоколы)")
        print("  5. Лёгкий сёрфинг / Белые списки (Приоритет RU-SNI/CDN • Пинг < 600ms)")
        print("  6. Тяжёлый трафик / Видео и торренты (Скорость > 35 Mbps • Лимит 200)")
        print("  7. Ультра-низкий пинг / Игры и звонки (Пинг < 220ms • Быстрые протоколы)")
        print("  8. Глубокий поиск и кэш (Максимум источников • Широкий лимит 400)")


        print(f"\n{c}Свои сохранённые профили:{RST}")


        for slot in ("5", "6", "7"):


            if slot in up:


                d = up[slot]


                cc_lbl = ",".join(d.get("countries", list())) or "ALL"


                pr_lbl = d.get("proto", "").upper() or "ВСЕ"


                print(f"  {c}{slot}. {d.get('name', f'Слот #{slot}')}{RST} ({cc_lbl} • {pr_lbl} • L:{d.get('limit', 150)} • >{d.get('min_speed', 0)}M • <{d.get('max_ping', 0)}ms)")


            else:


                print(f"  {DIM}{slot}. [ Пустой слот — нажмите S{slot} чтобы сохранить текущие настройки ]{RST}")


        print(f"\n{c}Команды:{RST} [1-7] Загрузить | [S5 / S6 / S7] Сохранить текущие в слот | [D5 / D6 / D7] Удалить | [Enter] Меню")


        ps = input("\n> ").strip().upper()


        if not ps: break


        elif ps == "1": CFG.update({"wl_mode": 2, "proto": "hy2+vless", "max_ping": 800, "min_speed": 0.0, "limit": 100, "src": 0})


        elif ps == "2": CFG.update({"wl_mode": 0, "proto": "", "max_ping": 0, "min_speed": 0.0, "limit": 300, "src": 0, "repos": 60})


        elif ps == "3": CFG.update({"wl_mode": 0, "proto": "hy2+trojan+tuic+vless", "max_ping": 350, "min_speed": 20.0, "limit": 80})


        elif ps == "4": CFG.update({"wl_mode": 0, "proto": "", "max_ping": 0, "min_speed": 0.0, "limit": 150, "src": 0})


        elif ps in ("5", "6", "7") and ps in up:


            d = up[ps]


            for k in keys:


                if k in d: CFG[k] = d[k]


            CFG["countries"] = set(d.get("countries", list()))


        elif ps in ("S5", "S6", "S7"):


            slot = ps[1:]


            nm = input(f"Название для слота #{slot} (Enter = Мой профиль #{slot}) > ").strip() or f"Мой профиль #{slot}"


            snap = {k: CFG[k] for k in keys if k in CFG}


            snap["countries"] = sorted(list(CFG.get("countries", set())))


            snap["name"] = nm


            up[slot] = snap


            save_cfg(); print(f"{c}[+] Профиль «{nm}» сохранён в слот #{slot}!{RST}"); time.sleep(1.0); continue


        elif ps in ("D5", "D6", "D7") and ps[1:] in up:


            del up[ps[1:]]; save_cfg(); continue


        else: continue


        save_cfg(); print(f"{c}[+] Профиль применён!{RST}"); time.sleep(0.9); break






def _pick_element_color_or_season():
    if "_get_visual_colors" not in globals():
        return False
    while True:
        _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(CFG.get("color", "\033[96m"))
        s_lbl = _SEASON_PALETTE.get(_s_k, {}).get("label", _s_k) if "_SEASON_PALETTE" in globals() else _s_k
        print(f"\n{_ui_c}--- ЦВЕТА ЭЛЕМЕНТОВ И СЕЗОН (текущий сезон: {s_lbl} [{CFG.get('season', 'auto')}]) ---{RST}")
        print(f"  1. Общий цвет темы        [{CFG.get('cname', 'Cyan')}]")
        print(f"  2. Цвет рамок и заголовков  [{CFG.get('ui_color', 'auto')}]")
        print(f"  3. Цвет текста пунктов      [{CFG.get('txt_color', 'auto')}]")
        print(f"  4. Цвет анимированного фона [{CFG.get('bg_color', 'auto')}]")
        print(f"  5. Сезон (фон и палитра)    [{CFG.get('season', 'auto')}]")
        print(f"  6. Сбросить раздельные цвета и сезон в авто")
        print(f"  0. Назад")
        ch = input("Выбор > ").strip().lower()
        if ch in ("", "0"):
            return True
        if ch == "1":
            return False
        if ch in ("2", "3", "4"):
            key_map = {"2": "ui_color", "3": "txt_color", "4": "bg_color"}
            cfg_k = key_map[ch]
            if "COLORS" in globals():
                opts = ", ".join(f"{k}:{v[1].split('/')[0].strip()}" for k, v in list(COLORS.items())[:10])
                print(f"  Цвета: {opts} | auto (сброс)")
            val = input("Номер цвета из палитры или 'auto' > ").strip().lower()
            if val in ("auto", "reset", "сброс", ""):
                CFG[cfg_k] = "auto"
            else:
                CFG[cfg_k] = val
            save_cfg()
        elif ch == "5":
            print("  Сезоны: 1=auto (по дате), 2=winter (зима), 3=spring (весна), 4=summer (лето), 5=autumn (осень), 6=off (выкл)")
            s_in = input("Выбор сезона > ").strip().lower()
            s_map = {"1": "auto", "auto": "auto", "2": "winter", "winter": "winter", "зима": "winter",
                     "3": "spring", "spring": "spring", "весна": "spring",
                     "4": "summer", "summer": "summer", "лето": "summer",
                     "5": "autumn", "autumn": "autumn", "осень": "autumn",
                     "6": "off", "off": "off", "выкл": "off"}
            if s_in in s_map:
                CFG["season"] = s_map[s_in]
                save_cfg()
        elif ch == "6":
            CFG["ui_color"] = "auto"
            CFG["txt_color"] = "auto"
            CFG["bg_color"] = "auto"
            CFG["season"] = "auto"
            save_cfg()



def _elements_and_season_ui():
    while True:
        c = CFG.get("color", "\033[96m")
        _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(c) if "_get_visual_colors" in globals() else (c, c, c, "auto")
        s_lbl = _SEASON_PALETTE.get(_s_k, {}).get("label", _s_k) if "_SEASON_PALETTE" in globals() else _s_k
        print(f"\n{_ui_c}=== ЦВЕТА ЭЛЕМЕНТОВ И СЕЗОН (активен: {s_lbl} [{CFG.get('season', 'auto')}]) ==={RST}")
        print(f"  1. Цвет рамок / заголовков  [{CFG.get('ui_color', 'auto')}]")
        print(f"  2. Цвет текста / пунктов    [{CFG.get('txt_color', 'auto')}]")
        print(f"  3. Цвет фона и анимации     [{CFG.get('bg_color', 'auto')}]")
        print(f"  4. Сезон (фон + палитра)    [{CFG.get('season', 'auto')}]")
        print(f"  5. Сбросить всё в авто")
        print(f"  0. Назад")
        ch = input("\n> ").strip().lower()
        if not ch or ch == "0":
            break
        if ch in ("1", "2", "3"):
            key_map = {"1": "ui_color", "2": "txt_color", "3": "bg_color"}
            cfg_key = key_map[ch]
            for k, (col, nm) in COLORS.items():
                print(f"  {k:<2}. {col}{nm}{RST}")
            val = input("Номер цвета из палитры или 'auto' > ").strip().lower()
            CFG[cfg_key] = "auto" if val in ("", "auto", "сброс", "reset") else val
            save_cfg()
        elif ch == "4":
            print("  1. auto (по дате) | 2. winter (зима) | 3. spring (весна) | 4. summer (лето) | 5. autumn (осень) | 6. off (выкл)")
            s_in = input("Сезон > ").strip().lower()
            s_map = {
                "1": "auto", "auto": "auto", "авто": "auto",
                "2": "winter", "winter": "winter", "зима": "winter",
                "3": "spring", "spring": "spring", "весна": "spring",
                "4": "summer", "summer": "summer", "лето": "summer",
                "5": "autumn", "autumn": "autumn", "осень": "autumn",
                "6": "off", "off": "off", "выкл": "off",
            }
            if s_in in s_map:
                CFG["season"] = s_map[s_in]
                save_cfg()
        elif ch == "5":
            CFG["ui_color"] = "auto"
            CFG["txt_color"] = "auto"
            CFG["bg_color"] = "auto"
            CFG["season"] = "auto"
            save_cfg()


def customize_ui():


    c = CFG["color"]


    while True:

        c = CFG["color"]
        _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(c) if "_get_visual_colors" in globals() else (c, c, c, "auto")

        os.system("cls" if os.name == "nt" else "clear")

        f_name = first(BANNERS.get(CFG.get("font", 1), ("Block 3D", None)), "Block 3D")

        ts_n = TSTYLE_NAMES.get(CFG.get("tstyle", 1), "Normal")

        b_str = tr("bgs").get(CFG.get("bg", 6), "ДНК")

        g_lbl = ['Выкл', 'Неон-Градиент', 'Живая волна'][CFG.get('grad', 1)]

        for prev_ln in colorize_logo(list(BANNERS.get(CFG.get("font", 1), list(BANNERS.values())))[-1], 4, _ui_c): print(prev_ln)

        ch_row = f"{_txt_c}{style_txt('CUSTOMIZATION STUDIO')}{RST}{_ui_c} │ Цвет: \x1b[97m{CFG['cname']}\x1b[0m{_ui_c} │ Фон: \x1b[96m{b_str}\x1b[0m{_ui_c} │ Град: \x1b[93m{g_lbl}\x1b[0m"

        print(f"{_ui_c}╔{'═' * 72}╗{RST}\n{box_row(ch_row, _ui_c)}\n{_ui_c}╚{'═' * 72}╝{RST}")

        print(f"  {_ui_c}1.{RST} {_txt_c}{style_txt('Изменить ЦВЕТ интерфейса')}{RST}       {DIM}(Палитра + свой RGB / HEX){RST}")

        print(f"  {_ui_c}2.{RST} {_txt_c}{style_txt('Изменить АНИМАЦИЮ ФОНА')}{RST}         {DIM}(10 режимов + Выкл){RST}")

        print(f"  {_ui_c}3.{RST} {_txt_c}{style_txt('Изменить ШРИФТ ЛОГОТИПА')}{RST}        {DIM}({f_name}){RST}")

        print(f"  {_ui_c}4.{RST} {_txt_c}{style_txt('Изменить СТИЛЬ ТЕКСТА')}{RST}           {DIM}({ts_n}){RST}")

        print(f"  {_ui_c}5.{RST} {_txt_c}{style_txt('Готовые ТЕМЫ в 1 клик')}{RST}          {DIM}(4 авторских пресета){RST}")

        print(f"  {_ui_c}6.{RST} {_txt_c}{style_txt('Режим ГРАДИЕНТА логотипа')}{RST}       {_ui_c}[{g_lbl}]{RST}")

        bs_nm = B_STYLES.get(CFG.get("bstyle", 1), B_STYLES.get(1)).__getitem__(0)

        print(f"  {_ui_c}7.{RST} {_txt_c}{style_txt('Стиль РАМОК карточек')}{RST}         {_ui_c}[{bs_nm}]{RST}")

        wf_nm = CFG.get("winfont", "Consolas")

        mu_s = f"ВКЛ ({CFG.get('music_vol', 60)}%)" if CFG.get("music", False) else "ВЫКЛ"

        ov_nm = ["2-строчный", "1-строчный"].__getitem__(0 if CFG.get("ov_style", 1) == 1 else 1)

        print(f"  {_ui_c}8.{RST} {_txt_c}{style_txt('Шрифт ОКНА терминала')}{RST}       {_ui_c}[{wf_nm}]{RST}")

        print(f"  {_ui_c}9.{RST} {_txt_c}{style_txt('Фоновая МУЗЫКА и громкость')}{RST}  {_ui_c}[{mu_s}]{RST}")

        print(f"  {_ui_c}10.{RST} {_txt_c}{style_txt('Настройка HUD-ОВЕРЛЕЯ')}{RST}       {_ui_c}[{ov_nm} | {CFG.get('ov_alpha', 100)}%]{RST}")

        _s_now = str(CFG.get("season", "auto") or "auto")
        print(f"  {_ui_c}11.{RST} {_txt_c}{style_txt('Цвета элементов и Сезон')}{RST}     {_ui_c}[{_s_now} | UI:{CFG.get('ui_color','auto')} | BG:{CFG.get('bg_color','auto')}][0m")
        print(f"  {_ui_c}0.{RST} {_txt_c}{style_txt('Назад в главное меню')}{RST}")


        act = input("\n> ").strip()


        if not act or act == "0": break
        elif act == "11":
            if "_elements_and_season_ui" in globals():
                _elements_and_season_ui()


        elif act == "1":


            for k, (col, nm) in COLORS.items(): print(f"  {k:<2}. {col}{nm}{RST}")


            sel = input(f"  15. {c}Свой RGB / HEX{RST}\n> ").strip()


            if sel in COLORS: CFG["color"], CFG["cname"] = COLORS[sel]


            elif sel == "15":


                raw_rgb = input("RGB (R G B) или #HEX > ").strip().lstrip("#")


                if len(raw_rgb) == 6 and re.fullmatch(r'[0-9a-fA-F]{6}', raw_rgb):


                    r_v, g_v, b_v = int(raw_rgb[0:2], 16), int(raw_rgb[2:4], 16), int(raw_rgb[4:6], 16)


                    CFG["color"], CFG["cname"] = f"\033[38;2;{r_v};{g_v};{b_v}m", f"#{raw_rgb.upper()}"


                else:


                    nums = [int(x) for x in re.findall(r'\d+', raw_rgb)]


                    if len(nums) >= 3 and all(0 <= v <= 255 for v in nums[:3]):


                        CFG["color"], CFG["cname"] = f"\033[38;2;{nums.__getitem__(0)};{nums.__getitem__(1)};{nums.__getitem__(2)}m", f"RGB({nums.__getitem__(0)},{nums.__getitem__(1)},{nums.__getitem__(2)})"


        elif act == "2":


            bsel = input("\nФон: 1.Пульс 2.Матрица 3.Поток 4.Звезды 5.Радар 6.ДНК 7.Дождь 8.Волны 9.Искры 10.Сканер 0.Выкл > ").strip()


            if bsel.isdigit() and 0 <= int(bsel) <= 10: CFG["bg"] = int(bsel)


        elif act == "3":


            fsel = input("\nШрифт лого: 1.Block 3D | 2.Cyber Slant | 3.Double Neon | 4.Cyber Blade | 5.Heavy Block > ").strip()


            if fsel.isdigit() and int(fsel) in BANNERS: CFG["font"] = int(fsel)


        elif act == "4":


            tsel = input("\nСтиль текста: 1.Normal | 2.Bold | 3.Italic | 4.Cyber» | 5.Glow | 6.HUD-Line > ").strip()


            if tsel.isdigit() and int(tsel) in TSTYLE_NAMES: CFG["tstyle"] = int(tsel)


        elif act == "6": CFG["grad"] = (CFG.get("grad", 1) + 1) % 3


        elif act == "7": CFG["bstyle"] = 1 if CFG.get("bstyle", 1) >= 4 else CFG.get("bstyle", 1) + 1


        elif act == "8":


            f_map = {"1": "Consolas", "2": "Comic Sans MS", "3": "Cascadia Code", "4": "Lucida Console", "5": "Courier New"}


            fs = input("\nШрифт окна: 1.Consolas | 2.Comic Sans MS | 3.Cascadia Code | 4.Lucida Console | 5.Courier New > ").strip()


            if fs in f_map: CFG["winfont"] = f_map.get(fs); apply_win_font(CFG["winfont"])


        elif act == "9":


            cur_f = os.path.basename(CFG.get("music_file", "")) if CFG.get("music_file") else MUSIC_TRACKS.get(CFG.get("music_track", 1), "Cyber Night")


            pl_tag = f" | Плейлист: {len(PLAYLIST_FILES)} трек." if PLAYLIST_FILES else ""


            ms = input(f"\nМузыка [{cur_f}{pl_tag}]:\n  1.Вкл/Выкл  2.Громкость  3.Встроенный трек (1..4)  4.Один файл  5.Папки-плейлисты (Создать/Выбрать)  6.След. трек  7.Shuffle [{'ВКЛ' if CFG.get('music_shuffle', True) else 'ВЫКЛ'}]  8.Открыть папку приложения > ").strip()


            if ms == "1": CFG["music"] = not CFG.get("music", False); apply_music_state()


            elif ms == "2":


                vv = input("Громкость (0-100) > ").strip()


                if vv.isdigit() and 0 <= int(vv) <= 100: CFG["music_vol"] = int(vv); apply_music_state()


            elif ms == "3":


                ts_in = input("Трек: 1.Cyber Night  2.8-Bit Arcade  3.Retro Wave  4.Deep Focus > ").strip()


                if ts_in in ("1", "2", "3", "4"): CFG["music_track"] = int(ts_in); CFG["music_file"] = ""; CFG["music_dir"] = ""; PLAYLIST_FILES.clear(); CFG["music"] = True; apply_music_state()


            elif ms == "4":


                CFG["music_dir"] = ""; PLAYLIST_FILES.clear(); CFG["music_file"] = input("Путь к файлу > ").strip().strip('"'); CFG["music"] = True; apply_music_state()


            elif ms == "5":


                playlist_folders_ui()


            elif ms == "6": next_music_track()


            elif ms == "7": CFG["music_shuffle"] = not CFG.get("music_shuffle", True); scan_playlist()


            elif ms == "8": os.startfile(os.path.abspath("music"))


        elif act == "10":


            osel = input("\nОверлей: 1.Стиль (2-строчный / 1-строчный)  2.Позиция угла (1..4)  3.Непрозрачность (50-100%) > ").strip()


            if osel == "1": CFG["ov_style"] = 2 if CFG.get("ov_style", 1) == 1 else 1


            elif osel == "2":


                ps = input("Угол: 1.Справа сверху | 2.Слева сверху | 3.Справа снизу | 4.Слева снизу > ").strip()


                if ps in ("1", "2", "3", "4"): CFG["ov_pos"] = int(ps)


            elif osel == "3":


                al = input("Непрозрачность (50-100) > ").strip()


                if al.isdigit() and 50 <= int(al) <= 100: CFG["ov_alpha"] = int(al)


        elif act == "5":


            print("\n  1. Cyber Violet (Неон #8A4FFF + Double Neon + Glow + ДНК)")


            print("  2. Matrix Hacker (Изумрудный + Cyber Slant + Cyber» + Матрица)")


            print("  3. Crimson Blade (Красный + Cyber Blade + Bold + Сканер)")


            print("  4. Arctic Ghost (Ледяной синий + Block 3D + Italic + Звезды)")


            th = input("> ").strip()


            if th == "1": CFG.update({"color": "\033[38;2;138;79;255m", "cname": "#8A4FFF", "font": 3, "tstyle": 5, "bg": 6})


            elif th == "2": CFG.update({"color": "\033[92m", "cname": "Green", "font": 2, "tstyle": 4, "bg": 2})


            elif th == "3": CFG.update({"color": "\033[91m", "cname": "Red", "font": 4, "tstyle": 2, "bg": 10})


            elif th == "4": CFG.update({"color": "\033[38;5;39m", "cname": "Ice Blue", "font": 1, "tstyle": 3, "bg": 4})


        save_cfg(); c = CFG["color"]





def build_right_panel(c, panel_w):


    if panel_w < 38: return list()


    w = panel_w - 2


    rows = [ln.strip() for ln in open("best_configs.txt", encoding="utf-8") if ln.strip()] if os.path.exists("best_configs.txt") else list()


    favs = load_favs()


    x_ok = bool(CFG.get("xray") and os.path.exists(CFG.get("xray", "")))


    s_ok = bool(CFG.get("singbox") and os.path.exists(CFG.get("singbox", "")))


    conf_w = check_vpn_conflicts()


    cores_s = f"Конфликт: {conf_w}" if conf_w else f"Xray:{'OK' if x_ok else 'NO'} | SB:{'OK' if s_ok else 'NO'}"


    mode_s = ("TUN-Split" if CFG.get("tun", False) else f"Proxy :{CFG.get('px_port', 10809)}") + (" | [DEV]" if CFG.get("dev_mode", False) else "") + (" | [RACCOON-OD]" if globals().get("_RACCOON_OD", False) else "")


    up_s = f"{int((time.time() - ACTIVE_START) // 60)}m" if ACTIVE_NAME and ACTIVE_START > 0 else "-"


    ip_s = f"{ACTIVE_CC} ({ACTIVE_IP})" if ACTIVE_IP else ("TUN Active" if ACTIVE_NAME else "Не подключен")


    rx_s, tx_s, tot_s = get_vpn_traffic()


    import textwrap





    def _trim_vis(s, max_len):


        if max_len <= 0:


            return ""


        out_ch = []


        vis_n = 0


        idx = 0


        n = len(s)


        while idx < n and vis_n < max_len:


            if s[idx] == "\033":


                end_m = s.find("m", idx)


                if end_m != -1:


                    out_ch.append(s[idx:end_m + 1])


                    idx = end_m + 1


                    continue


            out_ch.append(s[idx])


            vis_n += 1


            idx += 1


        return "".join(out_ch) + RST





    safe_w = max(10, w - 2)


    box = [


        f"{c}{b_line('top', w)}{RST}",


        box_row(_trim_vis("LIVE DASHBOARD • TELEMETRY", safe_w), c, w),


        f"{c}{b_line('mid', w)}{RST}",


        box_row(_trim_vis(f"{RST}Режим: {mode_s} | {cores_s}", safe_w), c, w),


        box_row(_trim_vis(f"{RST}Статус: {ip_s} | Up: {up_s}", safe_w), c, w),


        box_row(_trim_vis(f"{RST}Сеть: DL {rx_s} | UL {tx_s} | Всего: {tot_s}", safe_w), c, w),


        f"{c}{b_line('mid', w)}{RST}",


        box_row(_trim_vis(f"TOP СЕРВЕРОВ (стр. {UI_CACHE.get('top_page', 0) + 1}/{max(1, (len(rows) + 4) // 5)}) [T1-T5 Пуск | [ ] Стр | D Стоп]", safe_w), c, w),


        f"{c}{b_line('sub', w)}{RST}"


    ]


    if not rows:


        box.append(box_row(_trim_vis(f"{DIM}Список пуст — запустите поиск{RST}", safe_w), c, w))


    else:


        _tp = max(0, int(UI_CACHE.get("top_page", 0)))
        _max_p = max(0, (len(rows) - 1) // 5) if rows else 0
        if _tp > _max_p:
            _tp = _max_p
            UI_CACHE["top_page"] = _tp
        _start_i = _tp * 5
        for i in range(5):
            _idx = _start_i + i
            if _idx < len(rows):
                _, sc, cc, ms, spd, _ = parse_row_info(rows[_idx])
                act_m = " *" if ACTIVE_NAME and f"#{_idx + 1} " in ACTIVE_NAME else ""


                sc_c = "\033[96m" if sc == "VLESS" else ("\033[95m" if sc == "HY2" else "\033[93m")


                p_v = int(ms[:-2]) if ms.endswith("ms") and ms[:-2].isdigit() else 9999


                ms_c = "\033[92m" if p_v <= 250 else ("\033[93m" if p_v <= 650 else "\033[91m")


                row_s = f"\033[97mT{i + 1}{RST} | {sc_c}{sc:<6}{RST} | \033[92m{cc:<4}{RST} | {ms_c}{ms:<6}{RST} | \033[96m{spd.replace('Mbps', 'M'):<6}{RST}{c}{act_m}{RST}"


                box.append(box_row(_trim_vis(row_s, safe_w), c, w))


            else:


                box.append(box_row("", c, w))


    box.append(f"{c}{b_line('mid', w)}{RST}")


    box.append(box_row(_trim_vis("ЖУРНАЛ СОБЫТИЙ (LIVE LOG)", safe_w), c, w))


    box.append(f"{c}{b_line('sub', w)}{RST}")





    inner_w = max(12, w - 2)


    with LOG_LOCK: snap = list(VPN_LOG[-4:])


    src_lines = snap if snap else ([BOOT_QUOTE] if BOOT_QUOTE else [])


    wrapped_log = []


    for item in src_lines:


        plain_item = re.sub(r"\033\[[0-9;]*m", "", str(item)).strip()


        if not plain_item:


            continue


        for chunk in textwrap.wrap(plain_item, width=inner_w, break_long_words=True, break_on_hyphens=False):


            wrapped_log.append(_trim_vis(f"{DIM}{chunk}{RST}", inner_w))


            if len(wrapped_log) >= 4:


                break


        if len(wrapped_log) >= 4:


            break


    for i in range(4):


        lg = wrapped_log[i] if i < len(wrapped_log) else ""


        box.append(box_row(lg, c, w))


    box.append(f"{c}{b_line('bot', w)}{RST}")


    return box





def show_menu():


    apply_win_font(CFG.get("winfont", "Consolas"))


    global NEXT_AUTO_SCAN


    b_lines = list(BANNERS.get(CFG.get("font", 1), list(BANNERS.values())[0]))[-1]


    tick, buf, last_sz, r_panel_cache, last_draw, force_draw = 0, "", (0, 0), list(), 0.0, True


    if CFG.get("auto_scan_min", 0) > 0 and NEXT_AUTO_SCAN <= 0: NEXT_AUTO_SCAN = time.time() + CFG["auto_scan_min"] * 60


    os.system("cls" if os.name == "nt" else "clear"); sys.stdout.write("\033[?25l")


    try:


        while True:


            if TRAY_HIDDEN: time.sleep(0.2); continue


            now_t = time.time()


            if now_t - last_draw >= 0.05 or force_draw:


                force_draw, last_draw = False, now_t


                ts = shutil.get_terminal_size((120, 30))


                term_w, term_h = max(80, ts.columns), max(28, ts.lines)


                if (term_w, term_h) != last_sz:


                    os.system("cls" if os.name == "nt" else "clear")


                    last_sz = (term_w, term_h)


                c = CFG["color"]


                rem_c = UI_CACHE.get("rem_c", 0)


                cache_tag = f" [Кэш: {rem_c}]" if rem_c > 0 else ""


                repo_tag = f" [★{UI_CACHE.get('prio_c', 0)} / {UI_CACHE.get('tot_db', 0)}]"


                r_panel_cache = UI_CACHE.get("rpanel", list()) if term_w >= 116 else list()


                c_str = ", ".join(sorted(CFG["countries"])) if CFG["countries"] else tr("all")


                p_set = parse_proto_set(CFG.get("proto", ""))


                p_str = "+".join(x.upper() for x in sorted(p_set)) if p_set else "ВСЕ"


                wl_str, s_src = tr("wl_m")[CFG.get("wl_mode", 0)], f"{tr('srcs')[CFG.get('src', 0)]} [{tr('gh_l')[CFG.get('gh_lang', 0)]}] | Ban:{UI_CACHE.get('ban_c', 0)}"


                px_s = f"{tr('on')} (:{CFG.get('px_port', 10809)})" if CFG.get("use_px", False) else tr("off")


                g_str = f"Geo:{tr('on') if (CFG.get('geoip', True) or bool(CFG['countries'])) else tr('off')} | IP:{tr('on') if CFG.get('strict_ip', True) else tr('off')}"


                _, t_name = TARGETS.get(CFG.get("target", 1), ("", "Basic"))


                sp_cpu = f"Speed:{tr('on') if CFG['speed'] else tr('off')} | {tr('modes')[CFG['mode']]}"


                b_str, iv = tr("bgs")[CFG.get("bg", 6)], CFG.get("auto_scan_min", 0)


                tm_str = (f"{iv}m (след. ~{max(0, int((NEXT_AUTO_SCAN - time.time()) // 60))}m)" if not SCAN_BUSY else "ИДЁТ СКАН...") if iv > 0 else tr("off")


                if ACTIVE_NAME:


                    up_m = int((time.time() - ACTIVE_START) // 60) if ACTIVE_START > 0 else 0


                    ip_part = f" • {ACTIVE_CC}:{ACTIVE_IP}" if ACTIVE_IP else ""


                    vpn_tag = f" | VPN: {ACTIVE_NAME}{ip_part} • {up_m}m • FO:{FAILOVER_CNT}"


                else: vpn_tag = f" | VPN: OFF (FO:{FAILOVER_CNT})"


                b_lines = list(BANNERS.get(CFG.get("font", 1), list(BANNERS.values())))[-1]


                f_name = first(BANNERS.get(CFG.get("font", 1), ("Block 3D", None)), "Block 3D")


                ms_tag = f"{CFG.get('min_speed', 0.0)}M" if CFG.get("min_speed", 0.0) > 0 else "0"


                mp_tag = f"{CFG.get('max_ping', 0)}ms" if CFG.get("max_ping", 0) > 0 else "∞"


                ts_n = TSTYLE_NAMES.get(CFG.get("tstyle", 1), "Normal")


                lim_c = CFG["limit"]


                _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(c) if "_get_visual_colors" in globals() else (c, c, c, "auto")

                l0, l1, l2, l3, l4, l5 = colorize_logo(b_lines, tick, _ui_c)

                hdr_lines = [l0, l1, l2, l3, l4, l5, f"{_ui_c}{' ' * 14}:: {_txt_c}{style_txt(tr('sub'))}{RST}{_ui_c} ::{RST}", f"{_ui_c}{' ' * 12}[ {tr('auth')}{vpn_tag} ]{RST}", f"{_ui_c}{'=' * 74}{RST}"]

                body_lines = [

                    f"  {_txt_c}{style_txt('1. VPN / Прокси / Сканер')}{RST}{_ui_c}{cache_tag}{repo_tag}{RST}",

                    f"  {_txt_c}{style_txt('2. Музыка и Плейлисты')}{RST}        {_ui_c}[Треков: {len(PLAYLIST_FILES)} | {CFG.get('custom_music_query') or 'synthwave lofi'}]{RST}",

                    f"  {_txt_c}{style_txt('3. Настройки')}{RST}                 {_ui_c}[Прокси: {px_s} | {CFG.get('lang', 'RU')} | :{CFG.get('sub_port', 18080)}]{RST}",

                    f"  {_txt_c}{style_txt('4. Кастомизация')}{RST}              {_ui_c}[{CFG['cname']} | {f_name} | {ts_n} | {b_str}]{RST}",

                    f"  {_txt_c}{style_txt('5. Мультитул (VLC / Браузер / P2P / Запросы)')}{RST}",

                    f"  {_txt_c}{style_txt('Авто-Админ [A]: ' + ('ВКЛ' if CFG.get('auto_admin', False) else 'ВЫКЛ') + ' | Права: ' + ('ADMIN' if is_admin() else 'USER'))}{RST}",

                    f"  {_txt_c}{style_txt('0. Выход | [P] Пресет | [O] HUD | [M] Муз | [W] Трей')}{RST}"

                ]


                grid_h = max(28, term_h - 1)


                grid_w = min(term_w - 1, 130)


                grid = render_bg(CFG.get("bg", 6), tick, w=grid_w, h=grid_h)


                bg_on = CFG.get("bg", 6) != 0


                pulse_ln = render_pulse_bar(tick, 74, _ui_c)


                if '_txt_c' not in locals() or '_ui_c' not in locals():
                    _base_c = locals().get('c', CFG.get('color', '\033[96m'))
                    _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(_base_c) if '_get_visual_colors' in globals() else (_base_c, _base_c, _base_c, 'auto')
                prompt_ln = f"{_txt_c}{style_txt(tr('ask'))}{RST}{_ui_c}{buf}{RST}   "


                top_lines = hdr_lines + body_lines + [pulse_ln]


                max_draw_rows = max(1, term_h - 1)


                avail_bg_rows = max(0, max_draw_rows - len(top_lines) - 1)


                bg_pad = []


                for k in range(avail_bg_rows):


                    if bg_on:


                        raw_bg = "".join(grid[(len(top_lines) + k) % len(grid)][: max(1, min(grid_w, term_w - 2))])


                        if '_bg_c' not in locals():
                            _base_c = locals().get('c', CFG.get('color', '\033[96m'))
                            _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(_base_c) if '_get_visual_colors' in globals() else (_base_c, _base_c, _base_c, 'auto')
                        bg_pad.append(f"{DIM}{_bg_c}{raw_bg}{RST}")


                    else:


                        bg_pad.append("")


                lines = (top_lines + bg_pad)[: max_draw_rows - 1] + [prompt_ln]


                out = list()


                tot_rows = max(len(lines), len(r_panel_cache))


                for idx in range(tot_rows):


                    ln = lines[idx] if idx < len(lines) else ""


                    rp_part = f"\033[{idx + 1};78H{r_panel_cache[idx]}" if idx < len(r_panel_cache) else ""


                    out.append(f"\033[{idx + 1};1H{ln}{rp_part}\033[K")


                sys.stdout.write("".join(out))


                sys.stdout.flush()


                tick += 1


            if msvcrt.kbhit():


                ch_in = msvcrt.getwch()
                if ch_in in ("\x00", "\xe0"):
                    if msvcrt.kbhit():
                        _ = msvcrt.getwch()
                    continue


                if ch_in in ("\r", "\n"):


                    force_draw = True


                    ch, buf = ru2en(buf.strip()).upper(), ""; sys.stdout.write("\033[?25h"); os.system("cls" if os.name == "nt" else "clear")


                    if ch == "0": return

                    if ch in ("[", "<"):
                        UI_CACHE["top_page"] = max(0, int(UI_CACHE.get("top_page", 0)) - 1)
                        os.system("cls" if os.name == "nt" else "clear"); sys.stdout.write("\033[?25l"); force_draw = True; continue

                    if ch in ("]", ">"):
                        UI_CACHE["top_page"] = int(UI_CACHE.get("top_page", 0)) + 1
                        os.system("cls" if os.name == "nt" else "clear"); sys.stdout.write("\033[?25l"); force_draw = True; continue


                    if ch in ("1", "2", "3", "4", "5"): folder_menu_router(ch); os.system("cls" if os.name == "nt" else "clear"); sys.stdout.write("\033[?25l"); force_draw = True; continue


                    elif ch == "W": minimize_to_tray()


                    elif ch in ("H", "?"): hotkeys_help_ui()
                    elif ch == "P":
                        buf = ""
                        try:
                            while msvcrt.kbhit():
                                msvcrt.getwch()
                        except Exception:
                            pass
                        sys.stdout.write("\033[?25h")
                        sys.stdout.flush()
                        try:
                            apply_preset_ui()
                        except Exception as _e:
                            add_log(f"Ошибка пресетов: {_e}")
                        os.system("cls" if os.name == "nt" else "clear")
                        sys.stdout.write("\033[?25l")
                        force_draw = True
                        continue


                    elif ch in ("42", "EASTER", "CAKE"): easter_egg_ui()


                    elif ch == "M": CFG["music"] = not CFG.get("music", False); save_cfg(); apply_music_state()


                    elif ch == "N": next_music_track()
                    elif ch == "A":
                        CFG["auto_admin"] = not bool(CFG.get("auto_admin", False))
                        save_cfg()
                        st_lbl = "ВКЛЮЧЁН" if CFG["auto_admin"] else "ВЫКЛЮЧЕН"
                        add_log(f"Автозапуск от администратора при каждом открытии: {st_lbl}")
                        if CFG["auto_admin"] and not is_admin() and os.name == "nt":
                            ans_adm = input("Перезапустить NETPULSE от имени администратора прямо сейчас? [y/N] > ").strip().lower()
                            if ans_adm in ("y", "yes", "д", "да"):
                                maybe_relaunch_admin(force_now=True)


                    if ch in ("1", "2", "3", "4", "5"): folder_menu_router(ch); continue


                    os.system("cls" if os.name == "nt" else "clear"); sys.stdout.write("\033[?25l")


                elif ch_in == "\b": buf = buf[:-1]; sys.stdout.write(f"\033[{len(lines)};1H{style_txt(tr('ask'))}{RST}{c}{buf}{RST}   "); sys.stdout.flush()


                elif ch_in.isprintable():
                    buf += ch_in
                    sys.stdout.write(f"\033[{len(lines)};1H{style_txt(tr('ask'))}{RST}{c}{ru2en(buf)}{RST}   ")
                    sys.stdout.flush()


                time.sleep(0.005)


    finally: CFG["music"] = False; apply_music_state(); time.sleep(0.15); winsound.PlaySound(None, 0); disconnect_vpn(); sys.stdout.write("\033[?25h")









LAST_MANUAL_DISCONNECT = 0.0
_orig_disconnect_vpn = disconnect_vpn

def disconnect_vpn():
    global LAST_MANUAL_DISCONNECT
    LAST_MANUAL_DISCONNECT = time.time()
    return _orig_disconnect_vpn()

# === NETPULSE MULTI-TOOL MODULES (V3.2 PATCH) ===


import socket as _np_sock


import threading as _np_th


import urllib.parse as _np_parse





CFG.setdefault("custom_server_query", "")


CFG.setdefault("custom_music_query", "synthwave lofi mp3")





def set_custom_queries_ui():


    c = CFG["color"]
    _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(CFG.get("color", "\033[96m")) if "_get_visual_colors" in globals() else (CFG["color"], CFG["color"], CFG["color"], "auto")



    os.system("cls" if os.name == "nt" else "clear")


    print(f"{c}{b_line('top', 72)}\n{box_row('СВОИ ЗАПРОСЫ ПОИСКА • СЕРВЕРЫ И МУЗЫКА', c)}\n{b_line('bot', 72)}{RST}")


    print(f"  Текущий запрос серверов : {c}{CFG.get('custom_server_query') or '(по умолчанию)'}{RST}")


    print(f"  Текущий запрос музыки   : {c}{CFG.get('custom_music_query') or 'synthwave lofi mp3'}{RST}")


    sq = input("\nНовый запрос для поиска серверов (Enter = оставить, '-' = сбросить) > ").strip()


    if sq == "-":


        CFG["custom_server_query"] = ""


    elif sq:


        CFG["custom_server_query"] = sq


    mq = input("Новый запрос для поиска музыки (Enter = оставить) > ").strip()


    if mq:


        CFG["custom_music_query"] = mq


    save_cfg()


    print(f"{c}[+] Запросы сохранены!{RST}")


    time.sleep(0.9)





def download_music_by_query(query="", max_tracks=5):


    c = CFG["color"]


    raw_q = (query or CFG.get("custom_music_query") or "lofi").strip()


    music_dir = os.path.abspath("music")


    os.makedirs(music_dir, exist_ok=True)


    tok = (CFG.get("gh_token") or CFG.get("github_token") or CFG.get("token") or os.environ.get("GITHUB_TOKEN") or "").strip()


    hdrs = dict(get_hdr())


    if tok and "Authorization" not in hdrs:


        hdrs["Authorization"] = f"Bearer {tok}"


    cleaned = re.sub(r"\b(mp3|wav|ogg|flac)\b", "", raw_q, flags=re.I).strip()


    base_q = cleaned or raw_q


    words = [w for w in re.split(r"\s+", base_q) if len(w) > 1]


    queries_to_try = [f"{base_q} extension:mp3 OR extension:wav", f"{words[0]} mp3" if words else f"{base_q} mp3", f"{words[0]} audio OR music" if words else "lofi music"]


    print(f"{c}[*] Поиск треков по запросу: {raw_q!r}...{RST}")


    found_urls = []


    for q_try in queries_to_try:


        if len(found_urls) >= max_tracks * 2: break


        try:


            r = requests.get("https://api.github.com/search/code", params={"q": q_try, "per_page": 20}, headers=hdrs, proxies=get_px(), timeout=7)


            if r.status_code == 200:


                for item in r.json().get("items", []):


                    html_url = item.get("html_url", "")


                    if "/blob/" in html_url:


                        raw_u = html_url.replace("https://github.com/", "https://raw.githubusercontent.com/").replace("/blob/", "/")


                        if raw_u.lower().endswith((".mp3", ".wav", ".ogg")) and raw_u not in found_urls: found_urls.append(raw_u)


        except Exception: pass


    if len(found_urls) < max_tracks:


        try:


            rr = requests.get("https://api.github.com/search/repositories", params={"q": f"{base_q} music OR audio OR mp3", "per_page": 5}, headers=hdrs, proxies=get_px(), timeout=6)


            if rr.status_code == 200:


                for repo in rr.json().get("items", []):


                    full_name = repo.get("full_name", "")


                    branch = repo.get("default_branch", "main")


                    if not full_name: continue


                    try:


                        tr_r = requests.get(f"https://api.github.com/repos/{full_name}/git/trees/{branch}?recursive=1", headers=hdrs, proxies=get_px(), timeout=6)


                        if tr_r.status_code == 200:


                            for node in tr_r.json().get("tree", []):


                                path_s = node.get("path", "")


                                if path_s.lower().endswith((".mp3", ".wav", ".ogg")):


                                    ru = f"https://raw.githubusercontent.com/{full_name}/{branch}/{path_s}"


                                    if ru not in found_urls:


                                        found_urls.append(ru)


                                        if len(found_urls) >= max_tracks * 2: break


                    except Exception: continue


        except Exception: pass


    if len(found_urls) < max_tracks:


        try:


            ia_r = requests.get("https://archive.org/advancedsearch.php", params={"q": f"({base_q}) AND mediatype:(audio)", "fl[]": "identifier", "rows": 5, "output": "json"}, headers={"User-Agent": "NetPulse/3.2"}, timeout=8)


            if ia_r.status_code == 200:


                for doc in ia_r.json().get("response", {}).get("docs", []):


                    ident = doc.get("identifier", "")


                    if not ident: continue


                    try:


                        md_r = requests.get(f"https://archive.org/metadata/{ident}/files", headers={"User-Agent": "NetPulse/3.2"}, timeout=8)


                        if md_r.status_code == 200:


                            for f_item in md_r.json().get("result", []):


                                fname_s = f_item.get("name", "")


                                if fname_s.lower().endswith((".mp3", ".ogg", ".wav")):


                                    au = f"https://archive.org/download/{ident}/{fname_s}"


                                    if au not in found_urls:


                                        found_urls.append(au)


                                        break


                    except Exception: continue


                    if len(found_urls) >= max_tracks * 2: break


        except Exception: pass


    if len(found_urls) < max_tracks:


        try:


            wc_r = requests.get("https://commons.wikimedia.org/w/api.php", params={"action": "query", "list": "search", "srsearch": f"{base_q} filetype:audio", "srnamespace": 6, "srlimit": 6, "format": "json"}, headers={"User-Agent": "NetPulse/3.2"}, timeout=8)


            if wc_r.status_code == 200:


                for hit in wc_r.json().get("query", {}).get("search", []):


                    title_s = hit.get("title", "")


                    if not title_s.lower().endswith((".mp3", ".ogg", ".wav")): continue


                    try:


                        ii_r = requests.get("https://commons.wikimedia.org/w/api.php", params={"action": "query", "titles": title_s, "prop": "imageinfo", "iiprop": "url", "format": "json"}, headers={"User-Agent": "NetPulse/3.2"}, timeout=8)


                        if ii_r.status_code == 200:


                            pages = ii_r.json().get("query", {}).get("pages", {})


                            for p_val in pages.values():


                                for info in p_val.get("imageinfo", []):


                                    wu = info.get("url", "")


                                    if wu.lower().endswith((".mp3", ".ogg", ".wav")) and wu not in found_urls:


                                        found_urls.append(wu)


                                        break


                    except Exception: continue


                    if len(found_urls) >= max_tracks * 2: break


        except Exception: pass


    import shutil as _np_shutil
    import subprocess as _np_sp

    default_dir = (CFG.get("music_download_dir") or music_dir).strip() or music_dir
    recent_dirs = list(CFG.get("music_recent_dirs") or [])
    if music_dir not in recent_dirs:
        recent_dirs.append(music_dir)
    if default_dir not in recent_dirs:
        recent_dirs.insert(0, default_dir)

    print(f"\n{c}Текущая папка скачивания:{RST} {default_dir}")
    if recent_dirs:
        print(f"{DIM}Недавние папки:{RST}")
        for idx_d, d_path in enumerate(recent_dirs[:5], 1):
            print(f"  D{idx_d}. {d_path}")
    dir_in = input("Новая папка (Enter = оставить текущую, D1..D5 = выбор) > ").strip().strip('"')
    if dir_in.upper().startswith("D") and dir_in[1:].isdigit():
        d_num = int(dir_in[1:]) - 1
        if 0 <= d_num < min(5, len(recent_dirs)):
            music_dir = os.path.abspath(recent_dirs[d_num])
        else:
            music_dir = os.path.abspath(default_dir)
    elif dir_in:
        music_dir = os.path.abspath(dir_in)
    else:
        music_dir = os.path.abspath(default_dir)

    os.makedirs(music_dir, exist_ok=True)
    CFG["music_download_dir"] = music_dir
    CFG["music_recent_dirs"] = ([music_dir] + [x for x in recent_dirs if os.path.abspath(x) != music_dir])[:8]
    try:
        save_cfg()
    except Exception:
        pass
    print(f"{c}[*] Папка назначения:{RST} {music_dir}")

    if not found_urls:
        print(f"  {DIM}[!] Прямые аудиофайлы по запросу не найдены.{RST}")

    candidates = []
    for idx_u, u in enumerate(found_urls, 1):
        enc_u = _np_parse.quote(u, safe=":/")
        fname = os.path.basename(_np_parse.urlparse(enc_u).path) or f"track_{idx_u}.mp3"
        fname = _np_parse.unquote(fname)
        fname = re.sub(r"[\\/:*?\"<>|]", "_", fname)
        src_lbl = "Archive.org" if "archive.org" in u.lower() else ("Wikimedia" if "wikimedia.org" in u.lower() else "GitHub")
        candidates.append((idx_u, fname, u, enc_u, src_lbl))

    def _get_preview_vol():
        if "preview_volume" in CFG:
            raw_v = CFG.get("preview_volume")
        else:
            try:
                base_v = int(float(CFG.get("music_vol", 60)))
            except Exception:
                base_v = 60
            raw_v = min(15, max(0, base_v))
        try:
            v_int = int(float(raw_v))
        except Exception:
            v_int = 15
        return max(0, min(100, v_int))

    def _preview_track(track_url):
        ff_bin = _np_shutil.which("ffplay")
        if not ff_bin:
            for cand_p in (os.path.abspath("ffplay.exe"), os.path.abspath(os.path.join("bin", "ffplay.exe"))):
                if os.path.exists(cand_p):
                    ff_bin = cand_p
                    break
        if not ff_bin:
            print(f"  {DIM}[!] ffplay не найден для предпрослушивания (можно скачать файл и открыть в плеере).{RST}")
            return
        vol_val = _get_preview_vol()
        print(f"  {c}[~] Предпрослушивание (громкость {vol_val}%)... нажмите Enter чтобы остановить{RST}")
        proc = None
        try:
            proc = _np_sp.Popen(
                [ff_bin, "-nodisp", "-autoexit", "-loglevel", "quiet", "-volume", str(vol_val), track_url],
                stdin=_np_sp.DEVNULL,
                stdout=_np_sp.DEVNULL,
                stderr=_np_sp.DEVNULL,
            )
            _ = input()
        except Exception:
            pass
        finally:
            if proc and proc.poll() is None:
                try:
                    proc.terminate()
                    proc.wait(timeout=1.5)
                except Exception:
                    try:
                        proc.kill()
                    except Exception:
                        pass

    selected_indices = []
    if candidates:
        while True:
            cur_vol = _get_preview_vol()
            print(f"\n{c}Найдено треков ({len(candidates)}):{RST}")
            for idx_u, fname, u, _, src_lbl in candidates:
                print(f"  {c}[{idx_u}]{RST} {fname[:46]:<46} {DIM}({src_lbl}){RST}")
            print(f"\n{c}Команды:{RST} [1,{len(candidates)}] Скачать | [ALL] Все | [L1] Превью #1 | [V15] Громкость (сейчас {cur_vol}%) | [Enter] Выход")
            sel_raw = input("\nВыбор > ").strip()
            if not sel_raw:
                break
            up_sel = sel_raw.upper()
            if up_sel.startswith("V") and up_sel[1:].isdigit():
                nv = max(0, min(100, int(up_sel[1:])))
                CFG["preview_volume"] = nv
                try:
                    save_cfg()
                except Exception:
                    pass
                print(f"  {c}[+] Громкость предпрослушки установлена на {nv}%{RST}")
                continue
            if up_sel.startswith("L") and up_sel[1:].isdigit():
                p_num = int(up_sel[1:])
                match = next((item for item in candidates if item[0] == p_num), None)
                if match:
                    _preview_track(match[2])
                else:
                    print(f"  {DIM}[!] Нет трека с номером {p_num}.{RST}")
                continue
            if up_sel == "ALL":
                selected_indices = [item[0] for item in candidates[:max_tracks]]
                break
            picked = []
            for tok in re.split(r"[,\s;]+", sel_raw):
                if tok.isdigit():
                    num_v = int(tok)
                    if any(item[0] == num_v for item in candidates) and num_v not in picked:
                        picked.append(num_v)
            if picked:
                selected_indices = picked
                break
            print(f"  {DIM}[!] Укажите номер трека, список через запятую, ALL или L<номер> для прослушки.{RST}")

    saved = 0
    px = get_px()
    to_download = [item for item in candidates if item[0] in selected_indices]

    for _, fname, u, enc_u, _ in to_download:
        try:
            out_p = os.path.join(music_dir, fname)
            resp = None
            if px:
                try:
                    resp = requests.get(enc_u, headers={"User-Agent": "NetPulse/3.2"}, proxies=px, timeout=10)
                except Exception:
                    resp = None
            if resp is None or resp.status_code != 200:
                resp = requests.get(enc_u, headers={"User-Agent": "NetPulse/3.2"}, timeout=12)
            if resp.status_code == 200 and len(resp.content) > 4096:
                with open(out_p, "wb") as f:
                    f.write(resp.content)
                saved += 1
                print(f"  {c}[+] Скачан:{RST} {fname} ({len(resp.content) // 1024} KB) -> {music_dir}")
        except Exception as e:
            print(f"  {DIM}[!] Пропуск ссылки: {e}{RST}")
            continue

    if saved == 0:


        wav_path = build_synth_wav()


        slug = re.sub(r"[^a-zA-Z0-9_-]+", "_", base_q)[:20] or "mix"


        target = os.path.join(music_dir, f"{slug}_{int(time.time())}.wav")


        shutil.copy2(wav_path, target)


        saved = 1


        print(f"{c}[+] Прямые треки не найдены — добавлен локальный трек: {os.path.basename(target)}{RST}")


    scan_playlist()


    print(f"{c}[+] Готово! Треков в плейлисте: {len(PLAYLIST_FILES)} (новых: {saved}){RST}")


    return saved





def vlc_cone_player_ui():


    c = CFG["color"]
    _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(CFG.get("color", "\033[96m")) if "_get_visual_colors" in globals() else (CFG["color"], CFG["color"], CFG["color"], "auto")



    cone = [


        "            /\\",


        "           /  \\",


        "          / /\\ \\",


        "         / /  \\ \\",


        "        / /____\\ \\",


        "       /  ______  \\",


        "      /  /      \\  \\",


        "     /  /________\\  \\",


        "    /________________\\",


        "   [==================]",


    ]


    while True:


        os.system("cls" if os.name == "nt" else "clear")


        print(f"{c}{b_line('top', 72)}\n{box_row('NETPULSE VLC-CONE PLAYER • КОНСОЛЬНЫЙ МЕДИАПЛЕЕР', c)}\n{b_line('bot', 72)}{RST}\n")


        for line in cone:


            print(f"    \033[38;5;208m{line}{RST}")


        print(f"\n  {render_pulse_bar(int(time.time() * 4), 64, c)}")


        cur = NOW_PLAYING or ("ВЫКЛ" if not CFG.get("music") else MUSIC_TRACKS.get(CFG.get("music_track", 1), "Synth"))


        print(f"\n  Трек: {c}{cur}{RST} | Громкость: {c}{CFG.get('music_vol', 60)}%{RST} | Запрос: {c}{CFG.get('custom_music_query') or 'synthwave lofi mp3'}{RST}")


        print(f"\n  {c}[P]{RST} Вкл/Выкл | {c}[N]{RST} След. трек | {c}[D]{RST} Скачать в music/ | {c}[Q]{RST} Свой запрос | {c}[Enter]{RST} Назад")


        cmd = ru2en(input("\n> ").strip()).upper()


        if not cmd:


            break


        elif cmd == "P":


            CFG["music"] = not CFG.get("music", False)


            save_cfg()


            apply_music_state()


        elif cmd == "N":


            next_music_track()


        elif cmd == "Q":


            nq = input("Запрос для поиска музыки > ").strip()


            if nq:


                CFG["custom_music_query"] = nq


                save_cfg()


        elif cmd == "D":


            download_music_by_query(CFG.get("custom_music_query", ""))


            time.sleep(1.3)





_NP_LAST_LINKS = []





import re as _re
from urllib.parse import parse_qs as _parse_qs, unquote as _unquote, urljoin as _urljoin, urlparse as _urlparse
import requests as _requests

_JUNK_DOMAINS = (
    "enable-javascript.com",
    "duckduckgo.com",
    "yandex.ru",
    "ya.ru",
    "captcha.yandex.ru",
    "search.brave.com",
    "cdn.search.brave.com",
    "imgs.search.brave.com",
    "tiles.search.brave.com",
    "mojeek.com",
    "w3.org",
    "schema.org",
    "mozilla.org",
)

def _unwrap_search_url(raw_url: str, base_url: str) -> str:
    full_url = _urljoin(base_url, (raw_url or "").strip())
    parsed = _urlparse(full_url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return ""
    qs = _parse_qs(parsed.query)
    for key in ("uddg", "url", "u", "q", "target"):
        if key in qs and qs[key]:
            candidate = _unquote(qs[key][0]).strip()
            if candidate.startswith(("http://", "https://")):
                full_url = candidate
                parsed = _urlparse(full_url)
                break
    host = parsed.netloc.lower().lstrip("www.")
    if any(host == d or host.endswith("." + d) for d in _JUNK_DOMAINS):
        return ""
    if host.startswith(("cdn.", "static.", "assets.", "imgs.", "tiles.")):
        return ""
    path_l = parsed.path.lower()
    if "opensearch" in path_l or "webmanifest" in path_l:
        return ""
    if _re.search(r"\.(png|jpg|jpeg|gif|webp|svg|ico|css|js|woff2?|ttf|map|xml|json|webmanifest)$", path_l):
        return ""
    return full_url
def _extract_links_from_html(html: str, base_url: str, limit: int = 12) -> list[str]:
    links: list[str] = []
    seen: set[str] = set()
    for match in _re.finditer(r"""href\s*=\s*["']([^"']+)["']""", html, flags=_re.IGNORECASE):
        clean_url = _unwrap_search_url(match.group(1), base_url)
        if clean_url and clean_url not in seen:
            seen.add(clean_url)
            links.append(clean_url)
            if len(links) >= limit:
                break
    return links

def _render_progress_bar(current, total, label: str = "", width: int = 28) -> None:
    import sys as _s
    try:
        cur = max(0, int(current or 0))
    except Exception:
        cur = 0
    try:
        tot = int(total or 0)
    except Exception:
        tot = 0
    if tot > 0:
        ratio = max(0.0, min(1.0, cur / tot))
        filled = int(round(ratio * width))
        bar = "#" * filled + "-" * max(0, width - filled)
        pct_s = f"{int(round(ratio * 100)):3d}%"
        sz_s = f"{cur}/{tot} B"
    else:
        spin_chars = "|/-\\"
        ch = spin_chars[(cur // 1024) % len(spin_chars)]
        bar = ("#" * min(width, max(1, (cur // 4096) % width + 1))).ljust(width, "-")
        pct_s = f" {ch} "
        sz_s = f"{cur} B"
    prefix = f"  {label}: " if label else "  "
    line = f"\r{prefix}[{bar}] {pct_s} ({sz_s})"
    _s.stdout.write(line.ljust(84))
    _s.stdout.flush()

def _render_google_style_results(query: str, urls: list[str], source_label: str = "") -> None:
    import re as _re
    import textwrap as _tw
    from urllib.parse import urlparse as _urlparse, unquote as _unquote
    import requests as _req

    print()
    bar = "=" * 78
    print(bar)
    head = f"  РЕЗУЛЬТАТЫ ПОИСКА: {query}"
    if source_label:
        head += f"  [{source_label}]"
    print(head)
    print(bar)

    panel_shown = False
    for lang in ("ru", "en"):
        try:
            slug = _re.sub(r"\s+", "_", query.strip())
            rs = _req.get(
                f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/{slug}",
                headers={"User-Agent": "NetPulseReader/3.2 (local-console)", "Accept": "application/json"},
                timeout=(1.5, 2.5),
            )
            if rs.status_code == 200:
                js = rs.json()
                raw_extract = (js.get("extract") or "").strip()
                desc = (js.get("description") or "").strip()
                w_title = (js.get("title") or query).strip()
                if raw_extract:
                    # Нормализуем пробелы и разбиваем по предложениям/точкам для читаемости
                    norm_text = _re.sub(r"\s+", " ", raw_extract)
                    sentences = [s.strip() for s in _re.split(r"(?<=[.!?])\s+", norm_text) if s.strip()]
                    wrapped_lines: list[str] = []
                    for sent in sentences[:4]:
                        wrapped_lines.extend(_tw.wrap(sent, width=68))
                        if len(wrapped_lines) >= 6:
                            break
                    print(f"  ┌─ СПРАВКА: {w_title}" + (f" ({desc})" if desc else ""))
                    for wl in wrapped_lines[:6]:
                        print(f"  │  {wl}")
                    print(f"  └─ Источник: Wikipedia ({lang})")
                    print("  " + "-" * 74)
                    panel_shown = True
                    break
        except Exception:
            continue

    if not urls:
        if not panel_shown:
            print("  Ничего не найдено.")
        print(bar)
        return

    for idx, raw_url in enumerate(urls[:15], start=1):
        parsed = _urlparse(raw_url)
        host = parsed.netloc or raw_url
        path_clean = _unquote((parsed.path or "").strip("/"))
        last_seg = path_clean.split("/")[-1] if path_clean else host
        pretty_title = _re.sub(r"[-_]+", " ", last_seg).strip()
        if not pretty_title or pretty_title.lower() in ("index.html", "index.php", "wiki"):
            pretty_title = host
        pretty_title = pretty_title[:68]
        print(f"  [{idx:02d}] {pretty_title}")
        print(f"       {host}  ›  {raw_url}")
        if path_clean and not raw_url.endswith(path_clean):
            print(f"       {path_clean[:70]}")
        print()

    print(bar)
def _netpulse_fetch_page(url: str, timeout: float = 12.0) -> str:
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/126.0.0.0 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
    }
    last_err = None
    for attempt in range(2):
        try:
            with _requests.get(url, headers=headers, timeout=timeout, stream=True) as resp:
                if resp.status_code == 429:
                    def _clear_progress_line(): _sys.stdout.write("\r" + (" " * 84) + "\r"); _sys.stdout.flush()
                    _clear_progress_line()
                    _time.sleep(1.2)
                    continue
                resp.raise_for_status()
                total_raw = resp.headers.get("Content-Length")
                total_bytes = int(total_raw) if (total_raw and total_raw.isdigit()) else None
                chunks: list[bytes] = []
                downloaded = 0
                last_draw = 0.0
                for chunk in resp.iter_content(chunk_size=16384):
                    if not chunk:
                        continue
                    chunks.append(chunk)
                    downloaded += len(chunk)
                    now = _time.monotonic()
                    if now - last_draw >= 0.06:
                        _render_progress_bar(downloaded, total_bytes, "Открытие страницы")
                        last_draw = now
                _render_progress_bar(downloaded, total_bytes or downloaded, "Готово")
                _time.sleep(0.08)
                _clear_progress_line()
                raw_bytes = b"".join(chunks)
                enc = resp.encoding or resp.apparent_encoding or "utf-8"
                try:
                    return raw_bytes.decode(enc, errors="replace")
                except Exception:
                    return raw_bytes.decode("utf-8", errors="replace")
        except Exception as exc:
            def _clear_progress_line(): _sys.stdout.write("\r" + (" " * 84) + "\r"); _sys.stdout.flush()
            _clear_progress_line()
            last_err = exc
            _time.sleep(0.5)
    raise RuntimeError(str(last_err) if last_err else "Не удалось загрузить страницу")

def fetch_search_results(query: str, engine: str = "duckduckgo", timeout: tuple[float, float] = (2.0, 4.0)) -> tuple[list[str], str]:
    import random as _rnd
    import time as _tm
    import requests as _req
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
    }
    notes: list[str] = []

    # 1) DuckDuckGo Instant Answer API
    try:
        rj = _req.get("https://api.duckduckgo.com/", params={"q": query, "format": "json", "no_html": "1"}, headers=headers, timeout=timeout)
        if rj.status_code == 200:
            data = rj.json()
            links: list[str] = []
            seen: set[str] = set()
            stack = []
            if isinstance(data.get("AbstractURL"), str):
                stack.append(data["AbstractURL"])
            for k in ("Results", "RelatedTopics"):
                arr = data.get(k) or []
                while arr:
                    cur = arr.pop(0)
                    if isinstance(cur, dict):
                        if isinstance(cur.get("FirstURL"), str):
                            stack.append(cur["FirstURL"])
                        if isinstance(cur.get("Topics"), list):
                            arr.extend(cur["Topics"])
            for raw_u in stack:
                u = raw_u.strip() if isinstance(raw_u, str) else ""
                if "_unwrap_search_url" in globals():
                    u = _unwrap_search_url(u, "https://duckduckgo.com/")
                if u and u.startswith("http") and u not in seen:
                    seen.add(u)
                    links.append(u)
                    if len(links) >= 12:
                        break
            if links:
                return links, "ddg-api"
    except Exception as exc:
        notes.append(f"ddg-api: {type(exc).__name__}")

    # 2) Wikipedia OpenSearch API (ru -> en)
    for lang in ("ru", "en"):
        try:
            rw = _req.get(
                f"https://{lang}.wikipedia.org/w/api.php",
                params={"action": "opensearch", "search": query, "limit": "6", "namespace": "0", "format": "json"},
                headers={"User-Agent": "NetPulseReader/3.2 (local-console)", "Accept": "application/json"},
                timeout=timeout,
            )
            if rw.status_code == 200:
                arr = rw.json()
                if isinstance(arr, list) and len(arr) >= 4 and isinstance(arr[3], list):
                    w_links = [u for u in arr[3] if isinstance(u, str) and u.startswith("http")]
                    if w_links:
                        return w_links[:10], f"wiki-{lang}"
        except Exception as exc:
            notes.append(f"wiki-{lang}: {type(exc).__name__}")

    # 3) HTML-выдача (короткая пауза и быстрый выход при блоке/ConnectionError)
    if engine == "yandex":
        html_targets = [("yandex", "https://yandex.ru/search/", {"text": query})]
    else:
        html_targets = [
            ("ddg-html", "https://html.duckduckgo.com/html/", {"q": query}),
            ("ddg-lite", "https://lite.duckduckgo.com/lite/", {"q": query}),
        ]

    for label, url, params in html_targets:
        try:
            _tm.sleep(_rnd.uniform(0.2, 0.45))
            resp = _req.get(url, params=params, headers=headers, timeout=timeout)
            body = resp.text or ""
            blocked = (
                resp.status_code in (202, 403, 429)
                or "enable-javascript" in body.lower()
                or "showcaptcha" in body.lower()
                or ("робот" in body.lower() and len(body) < 25000)
            )
            found = [] if blocked else (_extract_links_from_html(body, str(resp.url)) if "_extract_links_from_html" in globals() else [])
            if found:
                return found, f"{label} (HTTP {resp.status_code})"
            notes.append(f"{label}: HTTP {resp.status_code}, {'блок/капча' if blocked else '0 ссылок'}")
            if blocked:
                break
        except _req.exceptions.ConnectionError:
            notes.append(f"{label}: ConnectionError")
            break
        except Exception as exc:
            notes.append(f"{label}: {type(exc).__name__}")

    return [], " | ".join(notes)

def text_search_browser_ui():
    import html as _np_html
    import re as _np_re
    import textwrap as _np_wrap
    import webbrowser as _np_wb

    c = CFG["color"]
    engine = "yandex"
    global _NP_LAST_LINKS
    last_links = list(_NP_LAST_LINKS) if isinstance(_NP_LAST_LINKS, list) else []
    import json as _json
    _hist_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'search_history.json')
    try:
        with open(_hist_file, 'r', encoding='utf-8') as _hf:
            search_history = _json.load(_hf)
            if not isinstance(search_history, list):
                search_history = []
    except Exception:
        search_history = []
    dl_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads")
    os.makedirs(dl_dir, exist_ok=True)

    bad_hosts = (
        "google.com/search",
        "google.com/url",
        "gstatic.com",
        "yandex.ru/search",
        "yandex.ru/support",
        "yastatic.net",
        "ya.ru/search",
        "w3.org",
        "duckduckgo.com/y.js",
    )
    bad_exts = (
        ".png", ".jpg", ".jpeg", ".gif", ".webp",
        ".svg", ".ico", ".css", ".js", ".woff", ".woff2",
    )
    risky_exts = (
        ".exe", ".msi", ".bat", ".cmd", ".ps1", ".vbs", ".scr", ".com", ".pif", ".jar", ".apk",
    )
    hdrs = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
    }

    def _is_good_url(u):
        if not u or not u.startswith(("http://", "https://")):
            return False
        low = u.lower()
        parsed = _np_parse.urlparse(low)
        full_chk = f"{parsed.netloc}{parsed.path}"
        if any(b in full_chk for b in bad_hosts):
            return False
        return not parsed.path.endswith(bad_exts)

    def _decode_resp(resp):
        try:
            enc = resp.apparent_encoding or "utf-8"
        except Exception:
            enc = "utf-8"
        resp.encoding = enc if enc.lower() not in ("ascii", "iso-8859-1") else "utf-8"
        try:
            return _np_html.unescape(resp.text)
        except Exception:
            return _np_html.unescape(resp.content.decode("utf-8", errors="replace"))

    def _extract_links(raw_html, base_url=""):
        found = []
        seen = set()
        for m in _np_re.finditer(r'href=(?:["\x27])([^"\x27#]+)(?:["\x27])', raw_html, flags=_np_re.I):
            href = _np_html.unescape(m.group(1).strip())
            if not href or href.startswith(("javascript:", "mailto:", "tel:", "#")):
                continue
            full_u = _np_parse.urljoin(base_url, href) if base_url else href
            if "/l/?uddg=" in full_u:
                q_part = full_u.split("uddg=", 1)[1].split("&", 1)[0]
                full_u = _np_parse.unquote(q_part)
            if _is_good_url(full_u) and full_u not in seen:
                seen.add(full_u)
                found.append(full_u)
        return found

    def _render_readable_page(raw_html, page_url):
        title_m = _np_re.search(r"<title[^>]*>(.*?)</title>", raw_html, flags=_np_re.S | _np_re.I)
        page_title = _np_html.unescape(_np_re.sub(r"<[^>]+>", "", title_m.group(1))).strip() if title_m else page_url
        clean = _np_re.sub(r"<(script|style|noscript|svg|header|footer|nav)[^>]*>.*?</\1>", " ", raw_html, flags=_np_re.S | _np_re.I)
        clean = _np_re.sub(r"<h([1-3])[^>]*>(.*?)</h\1>", lambda mm: f"\n\n=== {_np_re.sub(r'<[^>]+>', '', mm.group(2)).strip()} ===\n", clean, flags=_np_re.S | _np_re.I)
        clean = _np_re.sub(r"<li[^>]*>", "\n  • ", clean, flags=_np_re.I)
        clean = _np_re.sub(r"</?(p|div|section|article|br|tr|h[1-6])[^>]*>", "\n", clean, flags=_np_re.I)
        clean = _np_re.sub(r"<[^>]+>", " ", clean)
        clean = _np_html.unescape(clean)
        lines_out = []
        for raw_ln in clean.splitlines():
            norm = _np_re.sub(r"[ \t]+", " ", raw_ln).strip()
            if not norm or norm in ("•", "-", "*", "."):
                if lines_out and lines_out[-1] != "":
                    lines_out.append("")
                continue
            if norm.startswith("•") and len(norm.lstrip("•").strip()) == 0:
                continue
            wrapped = _np_wrap.wrap(norm, width=88)
            lines_out.extend(wrapped if wrapped else [norm])
        while lines_out and lines_out[0] == "":
            lines_out.pop(0)
        while lines_out and lines_out[-1] == "":
            lines_out.pop()
        raw_links = _extract_links(raw_html, page_url)
        noise_tokens = (
            "ytmainappweb",
            "generate_204",
            "opensearch",
            "fonts.googleapis.com",
            "fonts.gstatic.com",
            "/s/_/",
            ".js",
            ".css",
        )
        filtered_links = [
            u for u in raw_links
            if not any(tok in u.lower() for tok in noise_tokens)
        ]
        if "youtube.com" in page_url.lower() or "youtu.be" in page_url.lower():
            _yt_extra = []
            for _m in _np_re.findall(r"(?:/watch\?v=|/shorts/|\"videoId\"\s*:\s*\")([A-Za-z0-9_-]{11})", raw_html):
                _is_short = "/shorts/" in raw_html and f"/shorts/{_m}" in raw_html
                _vu = f"https://www.youtube.com/shorts/{_m}" if _is_short else f"https://www.youtube.com/watch?v={_m}"
                if _vu not in _yt_extra:
                    _yt_extra.append(_vu)
            if _yt_extra:
                for _vu in reversed(_yt_extra):
                    if _vu not in filtered_links:
                        filtered_links.insert(0, _vu)
        page_links = filtered_links if filtered_links else raw_links
        _html_link_titles = {}
        try:
            import json as _np_json
            _vid_ids_seen = []
            for _u_item in page_links:
                _s_u = str(_u_item)
                for _pat_k in ("watch?v=", "/shorts/", "/live/"):
                    if _pat_k in _s_u:
                        _cand_id = _s_u.split(_pat_k, 1)[1][:11]
                        if len(_cand_id) == 11 and _cand_id not in _vid_ids_seen:
                            _vid_ids_seen.append(_cand_id)
                        break
            _title_rxs = (
                r'"title"\s*:\s*\{\s*"runs"\s*:\s*\[\s*\{\s*"text"\s*:\s*"((?:\\.|[^"\\]){2,140})"',
                r'"title"\s*:\s*\{\s*"simpleText"\s*:\s*"((?:\\.|[^"\\]){2,140})"',
                r'"headline"\s*:\s*\{\s*"simpleText"\s*:\s*"((?:\\.|[^"\\]){2,140})"',
                r'"headline"\s*:\s*\{\s*"runs"\s*:\s*\[\s*\{\s*"text"\s*:\s*"((?:\\.|[^"\\]){2,140})"',
                r'"accessibilityData"\s*:\s*\{\s*"label"\s*:\s*"((?:\\.|[^"\\]){2,160})"',
            )
            for _vid in _vid_ids_seen:
                _found_t = ""
                for _win_rad in (3500, 8000):
                    if _found_t:
                        break
                    _search_from = 0
                    while not _found_t:
                        _m_pos = raw_html.find(f'"videoId":"{_vid}"', _search_from)
                        if _m_pos == -1:
                            _m_pos = raw_html.find(f'"videoId": "{_vid}"', _search_from)
                        if _m_pos == -1:
                            break
                        _search_from = _m_pos + len(_vid) + 10
                        _win = raw_html[max(0, _m_pos - _win_rad):min(len(raw_html), _m_pos + _win_rad)]
                        for _rx in _title_rxs:
                            _rm = _np_re.search(_rx, _win)
                            if _rm:
                                _cand_t = _rm.group(1)
                                # Отсекаем служебные подписи с длительностью/просмотрами в label, если есть чистый title
                                if _cand_t and not _cand_t.lower().startswith("http"):
                                    _found_t = _cand_t
                                    break
                if _found_t:
                    try:
                        _found_t = _np_json.loads(f'"{_found_t}"')
                    except Exception:
                        pass
                    _found_t = " ".join(str(_found_t).split()).strip(" -|•·")
                    if _found_t and not _found_t.lower().startswith("http"):
                        _html_link_titles[_vid] = _found_t[:68]
        except Exception:
            pass
        pos = 0
        step = 26
        link_pos = 0
        link_step = 8
        while True:
            os.system("cls" if os.name == "nt" else "clear")
            print(f"{c}{b_line('top', 92)}\n{box_row(f'ЧИТАЛКА: {page_title[:76]}', c, 92)}\n{box_row(f'URL: {page_url[:80]}', c, 92)}\n{b_line('bot', 92)}{RST}")
            chunk = lines_out[pos:pos + step]
            for ln in chunk:
                if ln.startswith("=== ") and ln.endswith(" ==="):
                    print(f"  {c}{ln}{RST}")
                else:
                    print(f"  {ln}")
            if page_links:
                max_link_pos = max(0, ((len(page_links) - 1) // link_step) * link_step)
                if link_pos > max_link_pos:
                    link_pos = max_link_pos
                cur_l_pg = (link_pos // link_step) + 1
                tot_l_pg = max(1, (len(page_links) + link_step - 1) // link_step)
                print(f"\n  {c}Ссылки на странице ({len(page_links)}) — блок {cur_l_pg}/{tot_l_pg}:{RST}")
                for offset_l, lk_u in enumerate(page_links[link_pos:link_pos + link_step]):
                    idx_l = link_pos + offset_l + 1
                    _u_low = lk_u.lower()
                    _u_path = _u_low.split("?", 1)[0].split("#", 1)[0]
                    if any(k in _u_low for k in ("watch?v=", "youtu.be/", "/shorts/", "/live/")) or _u_path.endswith((".mp4", ".webm", ".mkv", ".mov", ".avi", ".m3u8")):
                        _tag_kind = "[ВИДЕО]   "
                    elif any(k in _u_low for k in ("manifest", "ytimg.com", "gstatic.com", "googleusercontent.com")) or _u_path.endswith((".json", ".xml", ".png", ".jpg", ".jpeg", ".webp", ".ico")):
                        _tag_kind = "[РЕСУРС]  "
                    else:
                        _tag_kind = "[СТРАНИЦА]"
                    _lk_title = ""
                    if "_link_title_map" not in locals():
                        _link_title_map = {}
                        for _raw_ln in lines_out:
                            _clean_ln = " ".join(str(_raw_ln).split())
                            for _cand_u in page_links:
                                if _cand_u and _cand_u not in _link_title_map and _cand_u in _clean_ln:
                                    _before_u = _clean_ln.split(_cand_u, 1)[0].strip(" -|•·:[]()")
                                    if _before_u and len(_before_u) >= 3:
                                        _link_title_map[_cand_u] = _before_u[:65]
                    if lk_u in _link_title_map:
                        _lk_title = _link_title_map[lk_u]
                    elif "watch?v=" in _u_low:
                        _vid_id = lk_u.split("watch?v=", 1)[1].split("&", 1)[0].split("#", 1)[0]
                        for _raw_ln in lines_out:
                            _clean_ln = " ".join(str(_raw_ln).split())
                            if _vid_id and _vid_id in _clean_ln and "watch?v=" not in _clean_ln:
                                _cand_t = _clean_ln.replace(_vid_id, "").strip(" -|•·:[]()")
                                if len(_cand_t) >= 3:
                                    _lk_title = _cand_t[:65]
                                    break
                    if not _lk_title:
                        for _pat_k in ("watch?v=", "/shorts/", "/live/"):
                            if _pat_k in lk_u:
                                _cid = lk_u.split(_pat_k, 1)[1][:11]
                                if _cid in _html_link_titles:
                                    _lk_title = _html_link_titles[_cid]
                                break
                    _title_sfx = f"  — {_lk_title}" if _lk_title else ""
                    print(f"    [{idx_l}] {_tag_kind} {lk_u[:62]}{_title_sfx}")
            total_pg = max(1, (len(lines_out) + step - 1) // step)
            cur_pg = (pos // step) + 1
            print(f"\n  {DIM}Стр. {cur_pg}/{total_pg} | [Enter] Дальше | [P] Назад | [LN/LP] Ссылки | [/текст] Найти | [yt запрос] Поиск YT | [1..N] Перейти | [p1..pN] Плеер | [W] Браузер | [B] Назад{RST}")
            def _np_fetch_yt_playlist_items(pl_url: str, limit: int = 60, start: int = 1):
                import json as _j_pl
                import shutil as _sh_pl
                import subprocess as _sp_pl
                _bin = _sh_pl.which("yt-dlp")
                u_in = (pl_url or "").strip()
                if not _bin or "playlist?list=" not in u_in.lower():
                    return []
                st_n = max(1, int(start))
                end_n = max(st_n, st_n + max(1, int(limit)) - 1)
                cmd = [
                    _bin, "--no-warnings", "--flat-playlist", "--dump-single-json",
                    "--playlist-start", str(st_n),
                    "--playlist-end", str(end_n),
                    *_np_yt_cookie_args(),
                    u_in
                ]
                res = _sp_pl.run(
                    cmd, capture_output=True, text=True,
                    encoding="utf-8", errors="replace", timeout=45
                )
                raw_out = (res.stdout or "").strip()
                if not raw_out:
                    return []
                data = _j_pl.loads(raw_out)
                items = []
                seen_u = set()
                for ent in (data.get("entries") or []):
                    if not isinstance(ent, dict):
                        continue
                    vid_id = str(ent.get("id") or "").strip()
                    u = str(ent.get("url") or ent.get("webpage_url") or "").strip()
                    if not u and vid_id:
                        u = f"https://www.youtube.com/watch?v={vid_id}"
                    elif u and not u.startswith(("http://", "https://")) and vid_id:
                        u = f"https://www.youtube.com/watch?v={vid_id}"
                    if not u or u in seen_u:
                        continue
                    seen_u.add(u)
                    title = " ".join(str(ent.get("title") or vid_id or u).split()).strip()
                    items.append((title, u))
                return items

            def _np_open_in_reader(target_url: str):
                try:
                    import webbrowser as _wb_rd
                    _wb_rd.open(target_url)
                except Exception:
                    pass
                text_search_browser_ui()

            def _np_yt_cookie_args():
                import os as _os_ck
                import shutil as _sh_ck
                _c_cfg = ""
                try:
                    _c_cfg = str(CFG.get("yt_cookie") or "").strip()
                except Exception:
                    _c_cfg = ""
                if _c_cfg:
                    if _c_cfg.lower().startswith("browser:"):
                        _br = _c_cfg.split(":", 1)[1].strip()
                        if _br:
                            return ["--cookies-from-browser", _br]
                    elif _os_ck.path.isfile(_c_cfg):
                        return ["--cookies", _c_cfg]
                _local_ck = Path("cookies.txt")
                if _local_ck.is_file() and _local_ck.stat().st_size > 0:
                    return ["--cookies", str(_local_ck.resolve())]
                return []

            def _np_fetch_yt_sub_channels(limit: int = 120):
                import json as _j_scb
                import shutil as _sh_scb
                import subprocess as _sp_scb
                _bin = _sh_scb.which("yt-dlp")
                if not _bin:
                    return []
                cmd = [
                    _bin, "--no-warnings", "--flat-playlist", "--dump-single-json",
                    "--playlist-end", str(max(20, min(200, int(limit)))),
                    *_np_yt_cookie_args(),
                    "https://www.youtube.com/feed/subscriptions",
                ]
                res = _sp_scb.run(
                    cmd, capture_output=True, text=True,
                    encoding="utf-8", errors="replace", timeout=45
                )
                raw_out = (res.stdout or "").strip()
                if not raw_out:
                    return []
                data = _j_scb.loads(raw_out)
                found = []
                seen = set()
                for ent in (data.get("entries") or []):
                    if not isinstance(ent, dict):
                        continue
                    ch_url = str(ent.get("channel_url") or ent.get("uploader_url") or "").strip()
                    ch_id = str(ent.get("channel_id") or "").strip()
                    ch_name = " ".join(str(ent.get("channel") or ent.get("uploader") or "").split()).strip()
                    if not ch_url and ch_id:
                        ch_url = f"https://www.youtube.com/channel/{ch_id}"
                    norm_u = _np_norm_yt_channel(ch_url, tab="videos") if ch_url else ""
                    if not norm_u:
                        continue
                    key_u = norm_u.lower()
                    if key_u in seen:
                        continue
                    seen.add(key_u)
                    label = ch_name or ch_id or norm_u.split("youtube.com/", 1)[-1]
                    found.append((label, norm_u))
                return found

            def _np_fetch_yt_feed_items(feed_url: str, limit: int = 60):
                import json as _j_fd
                import shutil as _sh_fd
                import subprocess as _sp_fd
                _bin = _sh_fd.which("yt-dlp")
                if not _bin:
                    return []
                cmd = [
                    _bin, "--no-warnings", "--flat-playlist", "--dump-single-json",
                    "--playlist-end", str(max(10, min(120, int(limit)))),
                    *_np_yt_cookie_args(),
                    feed_url,
                ]
                res = _sp_fd.run(
                    cmd, capture_output=True, text=True,
                    encoding="utf-8", errors="replace", timeout=45
                )
                raw_out = (res.stdout or "").strip()
                if not raw_out:
                    return []
                data = _j_fd.loads(raw_out)
                out = []
                seen = set()
                for ent in (data.get("entries") or []):
                    if not isinstance(ent, dict):
                        continue
                    vid_id = str(ent.get("id") or "").strip()
                    u = str(ent.get("url") or ent.get("webpage_url") or "").strip()
                    if not u and vid_id:
                        u = f"https://www.youtube.com/watch?v={vid_id}"
                    elif u and not u.startswith(("http://", "https://")) and vid_id:
                        u = f"https://www.youtube.com/watch?v={vid_id}"
                    if not u or u in seen:
                        continue
                    seen.add(u)
                    title = " ".join(str(ent.get("title") or vid_id or u).split()).strip()
                    out.append((title, u))
                return out

            def _np_search_yt_channels(query_str: str, limit: int = 20):
                import json as _j_sc
                import shutil as _sh_sc
                import subprocess as _sp_sc
                _bin = _sh_sc.which("yt-dlp")
                q = (query_str or "").strip()
                if not _bin or not q:
                    return []
                cmd = [
                    _bin, "--no-warnings", "--flat-playlist", "--dump-single-json",
                    f"ytsearch{max(5, min(40, int(limit)))}:{q}",
                    *_np_yt_cookie_args()
                ]
                res = _sp_sc.run(
                    cmd, capture_output=True, text=True,
                    encoding="utf-8", errors="replace", timeout=35
                )
                raw_out = (res.stdout or "").strip()
                if not raw_out:
                    return []
                data = _j_sc.loads(raw_out)
                found = []
                seen_ch = set()
                for ent in (data.get("entries") or []):
                    if not isinstance(ent, dict):
                        continue
                    ch_name = " ".join(str(ent.get("channel") or ent.get("uploader") or "").split()).strip()
                    ch_u = str(ent.get("channel_url") or ent.get("uploader_url") or "").strip()
                    ch_id = str(ent.get("channel_id") or "").strip()
                    ch_handle = str(ent.get("uploader_id") or "").strip()
                    if not ch_u and ch_id:
                        ch_u = f"https://www.youtube.com/channel/{ch_id}"
                    elif not ch_u and ch_handle.startswith("@"):
                        ch_u = f"https://www.youtube.com/{ch_handle}"
                    if not ch_u:
                        continue
                    norm_u = _np_norm_yt_channel(ch_u, tab="videos") or ch_u.rstrip("/")
                    key_u = norm_u.lower()
                    if key_u in seen_ch:
                        continue
                    seen_ch.add(key_u)
                    label = ch_name or ch_handle or ch_id or norm_u.split("youtube.com/", 1)[-1]
                    found.append((label, norm_u))
                return found

            def _np_fetch_yt_channel_videos(ch_url: str, limit: int = 60, start: int = 1):
                import json as _j_ch
                import shutil as _sh_ch
                import subprocess as _sp_ch
                _bin = _sh_ch.which("yt-dlp")
                if not _bin or not ch_url:
                    return []
                st_n = max(1, int(start))
                end_n = max(st_n, st_n + max(1, int(limit)) - 1)
                cmd = [
                    _bin, "--no-warnings", "--flat-playlist", "--dump-single-json",
                    "--playlist-start", str(st_n),
                    "--playlist-end", str(end_n),
                    ch_url
                ]
                res = _sp_ch.run(
                    cmd, capture_output=True, text=True,
                    encoding="utf-8", errors="replace", timeout=45
                )
                raw_out = (res.stdout or "").strip()
                if not raw_out:
                    return []
                data = _j_ch.loads(raw_out)
                items = []
                seen_u = set()
                for ent in (data.get("entries") or []):
                    if not isinstance(ent, dict):
                        continue
                    vid_id = str(ent.get("id") or "").strip()
                    u = str(ent.get("url") or ent.get("webpage_url") or "").strip()
                    if not u and vid_id:
                        if "/playlists" in ch_url.lower() and vid_id.startswith("PL"):
                            u = f"https://www.youtube.com/playlist?list={vid_id}"
                        elif "/shorts" in ch_url.lower():
                            u = f"https://www.youtube.com/shorts/{vid_id}"
                        else:
                            u = f"https://www.youtube.com/watch?v={vid_id}"
                    elif u and not u.startswith(("http://", "https://")) and vid_id:
                        u = f"https://www.youtube.com/watch?v={vid_id}"
                    if not u or u in seen_u:
                        continue
                    seen_u.add(u)
                    title = " ".join(str(ent.get("title") or vid_id or u).split()).strip()
                    items.append((title, u))
                return items

            def _np_search_yt_channels(query_str: str, limit: int = 20):
                import json as _j_sc
                import shutil as _sh_sc
                import subprocess as _sp_sc
                _bin = _sh_sc.which("yt-dlp")
                q = (query_str or "").strip()
                if not _bin or not q:
                    return []
                cmd = [
                    _bin, "--no-warnings", "--flat-playlist", "--dump-single-json",
                    f"ytsearch{max(5, min(40, int(limit)))}:{q}",
                    *_np_yt_cookie_args()
                ]
                res = _sp_sc.run(
                    cmd, capture_output=True, text=True,
                    encoding="utf-8", errors="replace", timeout=35
                )
                raw_out = (res.stdout or "").strip()
                if not raw_out:
                    return []
                data = _j_sc.loads(raw_out)
                found = []
                seen_ch = set()
                for ent in (data.get("entries") or []):
                    if not isinstance(ent, dict):
                        continue
                    ch_name = " ".join(str(ent.get("channel") or ent.get("uploader") or "").split()).strip()
                    ch_u = str(ent.get("channel_url") or ent.get("uploader_url") or "").strip()
                    ch_id = str(ent.get("channel_id") or "").strip()
                    ch_handle = str(ent.get("uploader_id") or "").strip()
                    if not ch_u and ch_id:
                        ch_u = f"https://www.youtube.com/channel/{ch_id}"
                    elif not ch_u and ch_handle.startswith("@"):
                        ch_u = f"https://www.youtube.com/{ch_handle}"
                    if not ch_u:
                        continue
                    norm_u = _np_norm_yt_channel(ch_u, tab="videos") or ch_u.rstrip("/")
                    key_u = norm_u.lower()
                    if key_u in seen_ch:
                        continue
                    seen_ch.add(key_u)
                    label = ch_name or ch_handle or ch_id or norm_u.split("youtube.com/", 1)[-1]
                    found.append((label, norm_u))
                return found

            def _np_fetch_yt_channel_videos(ch_url: str, limit: int = 60, start: int = 1):
                import json as _j_ch
                import shutil as _sh_ch
                import subprocess as _sp_ch
                _bin = _sh_ch.which("yt-dlp")
                if not _bin or not ch_url:
                    return []
                st_n = max(1, int(start))
                end_n = max(st_n, st_n + max(1, int(limit)) - 1)
                cmd = [
                    _bin, "--no-warnings", "--flat-playlist", "--dump-single-json",
                    "--playlist-start", str(st_n),
                    "--playlist-end", str(end_n),
                    ch_url
                ]
                res = _sp_ch.run(
                    cmd, capture_output=True, text=True,
                    encoding="utf-8", errors="replace", timeout=45
                )
                raw_out = (res.stdout or "").strip()
                if not raw_out:
                    return []
                data = _j_ch.loads(raw_out)
                items = []
                seen_u = set()
                for ent in (data.get("entries") or []):
                    if not isinstance(ent, dict):
                        continue
                    vid_id = str(ent.get("id") or "").strip()
                    u = str(ent.get("url") or ent.get("webpage_url") or "").strip()
                    if not u and vid_id:
                        if "/playlists" in ch_url.lower() and vid_id.startswith("PL"):
                            u = f"https://www.youtube.com/playlist?list={vid_id}"
                        elif "/shorts" in ch_url.lower():
                            u = f"https://www.youtube.com/shorts/{vid_id}"
                        else:
                            u = f"https://www.youtube.com/watch?v={vid_id}"
                    elif u and not u.startswith(("http://", "https://")) and vid_id:
                        u = f"https://www.youtube.com/watch?v={vid_id}"
                    if not u or u in seen_u:
                        continue
                    seen_u.add(u)
                    title = " ".join(str(ent.get("title") or vid_id or u).split()).strip()
                    items.append((title, u))
                return items

            act = input("  > ").strip()
            low_a = act.lower()
            if low_a == "bm+":
                _bm_list = load_bookmarks()
                _bm_u = (page_url or "").strip()
                if _bm_u:
                    _bm_t = _bm_u
                    for _k in ("page_title", "title", "doc_title"):
                        if _k in locals() and isinstance(locals()[_k], str) and locals()[_k].strip():
                            _bm_t = locals()[_k].strip()
                            break
                    _bm_list.append({"title": _bm_t, "url": _bm_u})
                    save_bookmarks(_bm_list)
                    print(f"  [+] Добавлено в закладки [{len(_bm_list)}]: {_bm_t} -> {_bm_u}")
                else:
                    print("  [!] Нет активного URL для сохранения.")
                input("  Enter для продолжения...")
                continue
            elif low_a.startswith("bm-") or low_a.startswith("bm del"):
                _bm_list = load_bookmarks()
                _bm_parts = act.strip().split(maxsplit=1)
                if len(_bm_parts) == 2 and _bm_parts[1].strip().isdigit():
                    _bm_idx = int(_bm_parts[1].strip()) - 1
                    if 0 <= _bm_idx < len(_bm_list):
                        _bm_rem = _bm_list.pop(_bm_idx)
                        save_bookmarks(_bm_list)
                        print(f"  [-] Удалена закладка: {_bm_rem.get('title')}")
                    else:
                        print("  [!] Неверный номер закладки.")
                else:
                    print("  [!] Укажите номер: bm- 1")
                input("  Enter для продолжения...")
                continue
            elif low_a == "bm" or (low_a.startswith("bm") and low_a[2:].strip().isdigit()):
                _bm_list = load_bookmarks()
                if not _bm_list:
                    print("  [!] Закладок пока нет. Используйте bm+ для добавления текущей страницы.")
                    input("  Enter для продолжения...")
                    continue
                _bm_pick_idx = None
                if len(low_a) > 2 and low_a[2:].strip().isdigit():
                    _bm_pick_idx = int(low_a[2:].strip()) - 1
                else:
                    print("\n  === ЗАКЛАДКИ ===")
                    for _bi, _bb in enumerate(_bm_list, 1):
                        print(f"  [{_bi}] {_bb['title']} -> {_bb['url']}")
                    _bm_ans = input("  Номер закладки (Enter — отмена): ").strip()
                    if _bm_ans.isdigit():
                        _bm_pick_idx = int(_bm_ans) - 1
                if _bm_pick_idx is not None:
                    if 0 <= _bm_pick_idx < len(_bm_list):
                        return _bm_list[_bm_pick_idx]["url"]
                    else:
                        print("  [!] Нет закладки с таким номером.")
                        input("  Enter для продолжения...")
                continue
            _tab_req = None
            _tab_target_src = ""
            if low_a in ("ytv", "/videos"):
                _tab_req, _tab_target_src = "videos", (page_url or "")
            elif low_a in ("yts", "/shorts"):
                _tab_req, _tab_target_src = "shorts", (page_url or "")
            elif low_a in ("ytp", "/playlists"):
                _tab_req, _tab_target_src = "playlists", (page_url or "")
            elif low_a.startswith(("ytv ", "yts ", "ytp ")):
                _p_t = act.split(None, 1)
                _tab_req = {"ytv": "videos", "yts": "shorts", "ytp": "playlists"}[low_a.split()[0]]
                _tab_target_src = _p_t[1].strip() if len(_p_t) > 1 else (page_url or "")

            if _tab_req:
                _tab_url = _np_norm_yt_channel(_tab_target_src, tab=_tab_req)
                if _tab_url:
                    print(f"  [*] Загружаю вкладку [{_tab_req}] канала: {_tab_url} ...")
                    try:
                        _ch_vids = _np_fetch_yt_channel_videos(_tab_url, limit=60)
                    except Exception as _ch_err:
                        _ch_vids = []
                        print(f"  [!] Ошибка чтения вкладки канала: {_ch_err}")
                    if _ch_vids:
                        page_title = f"YT Канал ({_tab_req}): {_tab_url.split('youtube.com/', 1)[-1]}"
                        page_url = _tab_url
                        page_links = [u for _, u in _ch_vids]
                        lines_out = [f"=== КАНАЛ / {_tab_req.upper()} ({len(_ch_vids)}) ==="] + [
                            f"[{idx_v}] {t_v} — {u_v}" for idx_v, (t_v, u_v) in enumerate(_ch_vids, 1)
                        ]
                        _link_title_map = {u_v: t_v[:65] for t_v, u_v in _ch_vids}
                        pos = 0
                        link_pos = 0
                        print(f"  [+] Загружено элементов: {len(_ch_vids)}. Команды: ytv / yts / ytp, [1..{len(_ch_vids)}] или [p1..p{len(_ch_vids)}].")
                    else:
                        print("  [!] Вкладка пуста или недоступна для этого канала.")
                        input("  Enter для продолжения...")
                else:
                    print("  [!] Сначала откройте канал или укажите @handle/URL после ytv/yts/ytp.")
                    input("  Enter для продолжения...")
                continue

            if low_a == "ytcookie" or low_a.startswith("ytcookie "):
                _ck_arg = act.split(None, 1)[1].strip().strip('"').strip("'") if len(act.split(None, 1)) > 1 else ""
                if not _ck_arg:
                    _cur_ck = str(CFG.get("yt_cookie") or "")
                    _has_loc = Path("cookies.txt").is_file()
                    print(f"  Текущий источник cookies: {_cur_ck or ('авто: ./cookies.txt' if _has_loc else 'не задан')}")
                    print(r"  Пример: ytcookie C:\vpns\netpulse\cookies.txt  или  ytcookie browser:chrome")
                else:
                    if _ck_arg.lower() in ("clear", "off", "none", "-"):
                        CFG["yt_cookie"] = ""
                        print("  [+] Настройка cookies сброшена.")
                    else:
                        CFG["yt_cookie"] = _ck_arg
                        print(f"  [+] Сохранён источник cookies: {_ck_arg}")
                input("  Enter для продолжения...")
                continue

            if low_a in ("ytsubc", "ytsubch", "ytsub channels", "ytsub chan"):
                print("  [*] Загружаю список каналов из подписок через yt-dlp...")
                try:
                    _sub_chs = _np_fetch_yt_sub_channels(limit=150)
                except Exception as _scb_err:
                    _sub_chs = []
                    print(f"  [!] Ошибка загрузки каналов подписок: {_scb_err}")
                if _sub_chs:
                    page_title = f"YT Подписки — Каналы ({len(_sub_chs)})"
                    page_url = "https://www.youtube.com/feed/subscriptions"
                    page_links = [u for _, u in _sub_chs]
                    lines_out = [f"=== КАНАЛЫ ИЗ ПОДПИСОК ({len(_sub_chs)}) ==="] + [
                        f"[{iv}] {tv} — {uv}" for iv, (tv, uv) in enumerate(_sub_chs, 1)
                    ]
                    _link_title_map = {uv: tv[:65] for tv, uv in _sub_chs}
                    pos = 0
                    link_pos = 0
                    print(f"  [+] Найдено каналов: {len(_sub_chs)}. Введи номер [1..{len(_sub_chs)}] чтобы открыть видео канала.")
                else:
                    print("  [!] Не удалось получить каналы подписок (проверь ytcookie / cookies.txt).")
                    input("  Enter для продолжения...")
                continue

            if low_a in ("ytsub", "ytsubs", "ytrec", "ytrecs", "ythome"):
                _is_sub = low_a in ("ytsub", "ytsubs")
                _f_url = "https://www.youtube.com/feed/subscriptions" if _is_sub else "https://www.youtube.com/"
                _f_lbl = "YT Подписки" if _is_sub else "YT Рекомендации"
                print(f"  [*] Загружаю {_f_lbl} через yt-dlp...")
                try:
                    _f_items = _np_fetch_yt_feed_items(_f_url, limit=60)
                except Exception as _f_err:
                    _f_items = []
                    print(f"  [!] Ошибка загрузки {_f_lbl}: {_f_err}")
                if _f_items:
                    page_title = f"{_f_lbl} ({len(_f_items)})"
                    page_url = _f_url
                    page_links = [u for _, u in _f_items]
                    lines_out = [f"=== {_f_lbl.upper()} ({len(_f_items)}) ==="] + [
                        f"[{iv}] {tv} — {uv}" for iv, (tv, uv) in enumerate(_f_items, 1)
                    ]
                    _link_title_map = {uv: tv[:65] for tv, uv in _f_items}
                    pos = 0
                    link_pos = 0
                    print(f"  [+] Загружено элементов: {len(_f_items)}. Используй [1..{len(_f_items)}] или [p1..p{len(_f_items)}].")
                else:
                    print("  [!] Лента пуста или YouTube потребовал авторизацию (проверь ytcookie / cookies.txt).")
                    input("  Enter для продолжения...")
                continue

            if low_a.startswith(("ytc ", "ytchan ")):
                _sc_q = act.split(None, 1)[1].strip() if len(act.split(None, 1)) > 1 else ""
                if _sc_q:
                    print(f"  [*] Ищу каналы YouTube по запросу: '{_sc_q}'...")
                    try:
                        _sc_res = _np_search_yt_channels(_sc_q, limit=20)
                    except Exception as _sc_err:
                        _sc_res = []
                        print(f"  [!] Ошибка поиска каналов: {_sc_err}")
                    if _sc_res:
                        page_title = f"YT Каналы: {_sc_q[:60]}"
                        page_url = "https://www.youtube.com/results?search_query=" + _np_parse.quote(_sc_q)
                        page_links = [u for _, u in _sc_res]
                        lines_out = [f"=== НАЙДЕННЫЕ КАНАЛЫ ({len(_sc_res)}) ==="] + [
                            f"[{idx_c}] {t_c} — {u_c}" for idx_c, (t_c, u_c) in enumerate(_sc_res, 1)
                        ]
                        _link_title_map = {u_c: t_c[:65] for t_c, u_c in _sc_res}
                        pos = 0
                        link_pos = 0
                        print(f"  [+] Найдено каналов: {len(_sc_res)}. Введи номер [1..{len(_sc_res)}], чтобы открыть список видео канала.")
                    else:
                        print("  [!] Каналы не найдены или yt-dlp вернул пустой ответ.")
                        input("  Enter для продолжения...")
                continue

            _ch_cand = _np_norm_yt_channel(act)
            if _ch_cand:
                print(f"  [*] Загружаю список видео канала через yt-dlp: {_ch_cand} ...")
                try:
                    _ch_vids = _np_fetch_yt_channel_videos(_ch_cand, limit=60)
                except Exception as _ch_err:
                    _ch_vids = []
                    print(f"  [!] Ошибка чтения канала: {_ch_err}")
                if _ch_vids:
                    page_title = f"YT Канал: {_ch_cand.split('youtube.com/', 1)[-1]}"
                    page_url = _ch_cand
                    page_links = [u for _, u in _ch_vids]
                    lines_out = [f"=== ВИДЕО КАНАЛА ({len(_ch_vids)}) ==="] + [
                        f"[{idx_v}] {t_v} — {u_v}" for idx_v, (t_v, u_v) in enumerate(_ch_vids, 1)
                    ]
                    _link_title_map = {u_v: t_v[:65] for t_v, u_v in _ch_vids}
                    pos = 0
                    link_pos = 0
                    print(f"  [+] Загружено видео: {len(_ch_vids)}. Используй [1..{len(_ch_vids)}] или [p1..p{len(_ch_vids)}].")
                else:
                    print("  [!] Не удалось получить видео канала (проверь @handle/URL или yt-dlp).")
                    input("  Enter для продолжения...")
                continue

            if low_a in ("m", "more", "/more") and ("playlist?list=" in (page_url or "").lower() or "youtube.com/@" in (page_url or "").lower() or "youtube.com/channel/" in (page_url or "").lower() or "youtube.com/c/" in (page_url or "").lower() or "youtube.com/user/" in (page_url or "").lower()) and ("youtube.com/@" in (page_url or "").lower() or "youtube.com/channel/" in (page_url or "").lower() or "youtube.com/c/" in (page_url or "").lower() or "youtube.com/user/" in (page_url or "").lower()):
                _cur_cnt = len(page_links or [])
                _next_st = _cur_cnt + 1
                print(f"  [*] Догружаю элементы канала [{_next_st}..{_next_st + 59}] ...")
                try:
                    _more_items = _np_fetch_yt_channel_videos(page_url, limit=60, start=_next_st)
                except Exception as _m_err:
                    _more_items = []
                    print(f"  [!] Ошибка догрузки: {_m_err}")
                _existing_set = set(page_links or [])
                _added_n = 0
                if "_link_title_map" not in locals() or not isinstance(_link_title_map, dict):
                    _link_title_map = {}
                for _mt, _mu in _more_items:
                    if _mu and _mu not in _existing_set:
                        _existing_set.add(_mu)
                        page_links.append(_mu)
                        _added_n += 1
                        _new_idx = len(page_links)
                        lines_out.append(f"[{_new_idx}] {_mt} — {_mu}")
                        _link_title_map[_mu] = _mt[:65]
                if _added_n > 0:
                    if lines_out and lines_out[0].startswith("=== ") and lines_out[0].endswith(" ==="):
                        _hdr_base = lines_out[0].split(" (", 1)[0]
                        lines_out[0] = f"{_hdr_base} ({len(page_links)}) ==="
                    print(f"  [+] Добавлено элементов: {_added_n} (всего: {len(page_links)}). Листай через LN/LP или Enter.")
                else:
                    print("  [!] Новых элементов больше нет.")
                    input("  Enter для продолжения...")
                continue

            if low_a == "b":
                return None
            if low_a == "w":
                _np_wb.open(page_url)
            elif low_a in ("ln", "l+", "links+"):
                if page_links:
                    if link_pos + link_step < len(page_links):
                        link_pos += link_step
                    else:
                        link_pos = 0
            elif low_a in ("lp", "l-", "links-"):
                if page_links:
                    if link_pos - link_step >= 0:
                        link_pos -= link_step
                    else:
                        link_pos = max(0, ((len(page_links) - 1) // link_step) * link_step)
            elif low_a.startswith("l") and len(low_a) > 1 and low_a[1:].strip().isdigit() and page_links:
                _l_pg_target = int(low_a[1:].strip()) - 1
                _tot_l_pg_c = max(1, (len(page_links) + link_step - 1) // link_step)
                if 0 <= _l_pg_target < _tot_l_pg_c:
                    link_pos = _l_pg_target * link_step
            elif low_a == "p":
                pos = max(0, pos - step)
            elif (
                (low_a.startswith("play") and low_a[4:].strip().isdigit())
                or (low_a.startswith("p") and len(low_a) > 1 and low_a[1:].strip().isdigit())
                or (low_a.startswith("v") and len(low_a) > 1 and low_a[1:].strip().isdigit())
            ):
                _num_s = low_a[4:].strip() if low_a.startswith("play") else low_a[1:].strip()
                _n_pl = int(_num_s) - 1
                if 0 <= _n_pl < len(page_links):
                    _target_pl = page_links[_n_pl]
                    _yt_tmp_file = ""
                    if any(_d in _target_pl.lower() for _d in ("youtube.com", "youtu.be")):
                        import subprocess as _sp
                        import tempfile as _tmp
                        _yt_bin = shutil.which("yt-dlp")
                        _yt_got = ""
                        _yt_tail_lines = []
                        _tmp_dir = Path(_tmp.gettempdir()) / "netpulse_yt"
                        _tmp_dir.mkdir(parents=True, exist_ok=True)
                        _out_tpl = str(_tmp_dir / f"yt_{_n_pl + 1}_%(id)s.%(ext)s")
                        _vid_exts = {".mp4", ".mkv", ".webm", ".mov", ".avi", ".flv", ".m4v"}
                        for _old_f in _tmp_dir.glob(f"yt_{_n_pl + 1}_*"):
                            try:
                                if _old_f.is_file():
                                    _old_f.unlink()
                            except Exception:
                                pass
                        def _np_draw_vid_prog(pct_val: float, stage_lbl: str):
                            import sys as _s_vp
                            _clamped = max(0.0, min(100.0, float(pct_val)))
                            _fill = int(round((_clamped / 100.0) * 28))
                            _bar = "#" * _fill + "-" * max(0, 28 - _fill)
                            _s_vp.stdout.write(f"\r  Прогресс: [{_bar}] {_clamped:5.1f}% | {stage_lbl:<36}")
                            _s_vp.stdout.flush()

                        if _yt_bin:
                            import re as _re_vp, sys as _s_vp, time as _t_vp
                            _np_draw_vid_prog(1.0, "1/3 Скачивание yt-dlp...")
                            _fmts_list = (
                                "b[height<=360][ext=mp4]/b[height<=360]/18/bv*[height<=360][ext=mp4]/bv*[height<=360]/worst[ext=mp4]/worst",
                                "b[height<=480][ext=mp4]/b[height<=480]/bv*[height<=480][ext=mp4]/bv*[height<=480]",
                            )
                            for _f_idx, _fmt_dl in enumerate(_fmts_list):
                                _base_p = _f_idx * 12.0
                                try:
                                    _dl_cmd = [
                                        _yt_bin, "--no-warnings", "--newline", "--no-playlist", "--no-cache-dir",
                                        "--no-part", "--concurrent-fragments", "8",
                                        "-f", _fmt_dl,
                                        "-o", _out_tpl,
                                        *_np_yt_cookie_args(),
                                        _target_pl,
                                    ]
                                    _proc_dl = _sp.Popen(
                                        _dl_cmd,
                                        stdout=_sp.PIPE,
                                        stderr=_sp.STDOUT,
                                        text=True,
                                        encoding="utf-8",
                                        errors="replace",
                                    )
                                    _t_start_dl = _t_vp.monotonic()
                                    _last_draw = 0.0
                                    _cur_p = max(2.0, _base_p + 2.0)
                                    _np_draw_vid_prog(_cur_p, f"1/3 Загрузка (попытка {_f_idx + 1}/{len(_fmts_list)})")
                                    if _proc_dl.stdout is not None:
                                        _yt_tail_lines = []
                                        for _raw_line in _proc_dl.stdout:
                                            _cln = _raw_line.strip()
                                            if _cln:
                                                _yt_tail_lines.append(_cln)
                                                if len(_yt_tail_lines) > 25:
                                                    _yt_tail_lines.pop(0)
                                            _m_pct = _re_vp.search(r"\[download\]\s+(\d+(?:\.\d+)?)%", _raw_line)
                                            if _m_pct:
                                                _dl_frac = max(0.0, min(1.0, float(_m_pct.group(1)) / 100.0))
                                                _cur_p = min(45.0, _base_p + 2.0 + _dl_frac * (43.0 - _base_p))
                                            else:
                                                _el = _t_vp.monotonic() - _t_start_dl
                                                _cur_p = min(44.0, max(_cur_p, _base_p + 2.0 + min(12.0, _el * 1.5)))
                                            _now_d = _t_vp.monotonic()
                                            if _now_d - _last_draw >= 0.12:
                                                _last_draw = _now_d
                                                _np_draw_vid_prog(_cur_p, f"1/3 Загрузка видео ({_f_idx + 1}/{len(_fmts_list)})")
                                    _proc_dl.wait()
                                    _matches = sorted(
                                        [
                                            _f for _f in _tmp_dir.glob(f"yt_{_n_pl + 1}_*")
                                            if _f.is_file()
                                            and "_aud." not in _f.name
                                            and _f.suffix.lower() in _vid_exts
                                            and not _f.name.endswith(".part")
                                            and not _f.name.endswith(".ytdl")
                                            and _f.stat().st_size > 0
                                        ],
                                        key=lambda _x: _x.stat().st_mtime,
                                        reverse=True,
                                    )
                                    if _matches:
                                        _yt_got = str(_matches[0])
                                        _np_draw_vid_prog(45.0, "1/3 Видео загружено")
                                        break
                                except Exception:
                                    try:
                                        if "_proc_dl" in locals() and _proc_dl.poll() is None:
                                            _proc_dl.kill()
                                    except Exception:
                                        pass
                            _s_vp.stdout.write("\n")
                            _s_vp.stdout.flush()
                        if _yt_got:
                            _target_pl = _yt_got
                            _yt_tmp_file = _yt_got
                            print(f"  [+] Готов локальный файл: {_yt_got}")
                        else:
                            print("  [!] Не удалось загрузить видеопоток через yt-dlp (таймаут или антибот YouTube).")
                            _errs = [_x for _x in locals().get("_yt_tail_lines", []) if "ERROR:" in _x or "WARNING:" in _x or "bot" in _x.lower() or "format" in _x.lower()]
                            _show = _errs[-5:] if _errs else locals().get("_yt_tail_lines", [])[-5:]
                            _ex_s = locals().get("_last_dl_err", "")
                            if _ex_s:
                                print(f"      [exc] {_ex_s[:180]}")
                            for _s in _show:
                                print(f"      {_s[:180]}")
                            input("  Нажмите Enter для возврата в читалку...")
                            continue
                    if not CFG.get("dev_mode", False):
                        print("  \033[91m[!] Сначала активируй Dev Mode кодом 7937!\033[0m")
                        input("  Нажмите Enter...")
                    else:
                        _ff = shutil.which("ffmpeg")
                        _ffp = shutil.which("ffplay")
                        if not _ffp and _ff:
                            _cand_ffp = Path(_ff).with_name("ffplay.exe")
                            if _cand_ffp.exists():
                                _ffp = str(_cand_ffp)
                        _vol_def = max(0, min(100, int(CFG.get("music_vol", 60))))
                        print(f"  [*] Запуск ссылки [{_n_pl + 1}]: {_target_pl}")
                        try:
                            if _ff:
                                _fps_raw = input("  FPS [1=12, 2=18, 3=24, 4=30 или число, Enter=30]: ").strip()
                                _fps_map = {"1": 12, "2": 18, "3": 24, "4": 30}
                                _fps_n = _fps_map.get(_fps_raw, int(_fps_raw) if _fps_raw.isdigit() and 1 <= int(_fps_raw) <= 120 else 30)
                                _min_raw = input("  Длительность в мин [0/all=весь ролик, Enter=0/all]: ").strip().lower().replace(",", ".")
                                _full_vid = _min_raw in ("", "0", "all", "full", "max", "всё", "все")
                                if _full_vid:
                                    _max_f = None
                                else:
                                    try:
                                        _mins_v = float(_min_raw)
                                        _max_f = max(1, int(round(_mins_v * 60.0 * _fps_n))) if _mins_v > 0 else None
                                    except Exception:
                                        _max_f = None
                                _w_cur, _h_cur = shutil.get_terminal_size((180, 48))
                                if os.name == "nt":
                                    try:
                                        import ctypes
                                        _h_out = ctypes.windll.kernel32.GetStdHandle(-11)
                                        class _COORD(ctypes.Structure):
                                            _fields_ = [("X", ctypes.c_short), ("Y", ctypes.c_short)]
                                        class _SMALL_RECT(ctypes.Structure):
                                            _fields_ = [("Left", ctypes.c_short), ("Top", ctypes.c_short), ("Right", ctypes.c_short), ("Bottom", ctypes.c_short)]
                                        class _CSBI(ctypes.Structure):
                                            _fields_ = [
                                                ("dwSize", _COORD),
                                                ("dwCursorPosition", _COORD),
                                                ("wAttributes", ctypes.c_ushort),
                                                ("srWindow", _SMALL_RECT),
                                                ("dwMaximumWindowSize", _COORD),
                                            ]
                                        _csbi = _CSBI()
                                        if ctypes.windll.kernel32.GetConsoleScreenBufferInfo(_h_out, ctypes.byref(_csbi)):
                                            _win_w = int(_csbi.srWindow.Right - _csbi.srWindow.Left + 1)
                                            _win_h = int(_csbi.srWindow.Bottom - _csbi.srWindow.Top + 1)
                                            _buf_w = int(_csbi.dwSize.X)
                                            _buf_h = int(_csbi.dwSize.Y)
                                            _w_cur = max(_w_cur, _win_w, min(_buf_w, 240))
                                            _h_cur = max(_h_cur, _win_h, _buf_h if _buf_h > 0 else _win_h)
                                    except Exception:
                                        pass
                                _max_cols = max(60, min(240, _w_cur - 2))
                                _max_rows = max(16, min(75, _h_cur - 5))
                                _vis_w = _win_w if "_win_w" in locals() and _win_w > 0 else _w_cur
                                _vis_h = _win_h if "_win_h" in locals() and _win_h > 0 else _h_cur
                                try:
                                    _ts_full = shutil.get_terminal_size(fallback=(_vis_w, _vis_h))
                                    _ts_w = int(_ts_full.columns)
                                    _ts_h = int(_ts_full.lines)
                                    _full_w = min(_vis_w, _ts_w) if _ts_w > 0 else _vis_w
                                    _full_h = min(_vis_h, _ts_h) if _ts_h > 0 else _vis_h
                                except Exception:
                                    _full_w, _full_h = _vis_w, _vis_h
                                _win_w_eff = _win_w if "_win_w" in locals() and _win_w > 0 else _full_w
                                _win_h_eff = _win_h if "_win_h" in locals() and _win_h > 0 else _full_h
                                _fs_cols = max(60, _win_w_eff - 1)
                                _fs_rows = max(24, _win_h_eff - 3)
                                _sz_raw = input(f"  Размер [1=88x24, 2=124x34, 3=156x42, 4=MAX({_max_cols}x{_max_rows}), 5=FULL({_fs_cols}x{_fs_rows}), Enter=4]: ").strip() or "4"
                                _sz_map = {
                                    "1": (88, 24),
                                    "2": (124, 34),
                                    "3": (156, 42),
                                    "4": (_max_cols, _max_rows),
                                    "5": (_fs_cols, _fs_rows),
                                }
                                _cols, _rows = _sz_map.get(_sz_raw, (_max_cols, _max_rows))
                                _vol_raw = input(f"  Громкость 0-100 [0=без звука, Enter={_vol_def}]: ").strip()
                                try:
                                    _vol = max(0, min(100, int(_vol_raw) if _vol_raw else _vol_def))
                                except Exception:
                                    _vol = _vol_def
                                _q_raw = input("  Качество [1=нормальное, 2=хорошее/блоки, 3=ультра, 4=ультра-ультра, Enter=1]: ").strip() or "1"
                                _ultra2_q = (_q_raw == "4")
                                _ultra_q = (_q_raw in ("3", "4"))
                                _high_q = (_q_raw in ("2", "3", "4"))
                                _ramp = " .'`^\",:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$" if _high_q else " .:-=+*#%@"
                                _aud_proc = None
                                _aud_wav = None
                                _aud_src = _target_pl
                                _has_audio = False
                                if "_np_draw_vid_prog" in locals():
                                    _np_draw_vid_prog(48.0, "2/3 Проверка аудиодорожки...")
                                if _vol > 0:
                                    try:
                                        _probe = subprocess.run(
                                            [_ff, "-i", _target_pl, "-hide_banner"],
                                            capture_output=True, text=True, timeout=15
                                        )
                                        _has_audio = "Audio:" in (_probe.stderr or "")
                                    except Exception:
                                        _has_audio = False
                                    if not _has_audio and str(_target_pl).lower().endswith(".mp4"):
                                        try:
                                            _yt_bin = shutil.which("yt-dlp")
                                            _base_stem = Path(_target_pl).stem
                                            _aud_cand_dir = Path(_target_pl).parent
                                            _orig_url = page_links[_n_pl] if 0 <= _n_pl < len(page_links) else ""
                                            if _yt_bin and _orig_url:
                                                _aud_out = str(_aud_cand_dir / f"{_base_stem}_aud.%(ext)s")
                                                subprocess.run(
                                                    [_yt_bin, "--no-warnings", "-f", "ba[ext=m4a]/ba/bestaudio", "-o", _aud_out, _orig_url],
                                                    capture_output=True, text=True, timeout=45
                                                )
                                                _a_files = sorted(
                                                    [f for f in _aud_cand_dir.glob(f"{_base_stem}_aud.*") if f.is_file() and f.stat().st_size > 0],
                                                    key=lambda x: x.stat().st_mtime, reverse=True
                                                )
                                                if _a_files:
                                                    _aud_src = str(_a_files[0])
                                                    _has_audio = True
                                        except Exception:
                                            pass
                                try:
                                    import threading as _th
                                    _is_http = str(_target_pl).lower().startswith(("http://", "https://"))
                                    _w_even = max(2, int(_cols) - (int(_cols) % 2))
                                    _h_even = max(2, int(_rows) - (int(_rows) % 2))
                                    _cols = _w_even
                                    _rows = _h_even
                                    _scale_mult = 3 if ("_ultra2_q" in locals() and _ultra2_q) else (2 if ("_ultra_q" in locals() and _ultra_q) else 1)
                                    _v_sub = 2 if _high_q else 1
                                    _dec_w = _w_even * _scale_mult
                                    _dec_h = _h_even * _scale_mult * _v_sub
                                    _cmd = [
                                        _ff, "-loglevel", "error", "-nostats",
                                        *(["-user_agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"] if _is_http else []),
                                        *(["-headers", "Referer: https://www.youtube.com/\r\n"] if _is_http else []),
                                        "-i", _target_pl,
                                        "-map", "0:v:0?",
                                        "-vf", (
                                            f"fps={max(1, int(_fps_n))},scale={_dec_w}:{_dec_h}:flags=lanczos"
                                            if (_sz_raw == "5" or _scale_mult > 1)
                                            else f"fps={max(1, int(_fps_n))},scale={_w_even}:{_h_even}:force_original_aspect_ratio=decrease:flags={'lanczos' if _high_q else 'fast_bilinear'},pad={_w_even}:{_h_even}:(ow-iw)/2:(oh-ih)/2:black"
                                        ),
                                        *(["-frames:v", str(int(_max_f))] if _max_f else []),
                                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"
                                    ]
                                    _px_step = max(1, _dec_w * _dec_h * 3)
                                    _raw_buf = bytearray()
                                    _err_lines = []
                                    _proc = subprocess.Popen(
                                        _cmd,
                                        stdout=subprocess.PIPE,
                                        stderr=subprocess.PIPE,
                                    )
                                    def _drain_stdout():
                                        try:
                                            while True:
                                                _chunk = _proc.stdout.read(262144)
                                                if not _chunk:
                                                    break
                                                _raw_buf.extend(_chunk)
                                        except Exception:
                                            pass
                                    _t_out = _th.Thread(target=_drain_stdout, daemon=True)
                                    _t_out.start()
                                    _prog_frames = 0
                                    _last_draw = 0.0
                                    try:
                                        while True:
                                            _line = _proc.stderr.readline()
                                            if not _line:
                                                if _proc.poll() is not None:
                                                    break
                                                time.sleep(0.05)
                                                continue
                                            _s = _line.decode("utf-8", errors="ignore").strip()
                                            if _s.startswith("frame="):
                                                try:
                                                    _prog_frames = int(_s.split("=", 1)[1].strip())
                                                except Exception:
                                                    pass
                                            elif _s and not _s.startswith(("fps=", "bitrate=", "total_size=", "out_time_us=", "out_time_ms=", "out_time=", "dup_frames=", "drop_frames=", "speed=", "progress=")):
                                                _err_lines.append(_s)
                                            _now = time.perf_counter()
                                            if _now - _last_draw >= 0.12:
                                                _last_draw = _now
                                                _cur_f = max(_prog_frames, len(_raw_buf) // _px_step)
                                                _mb = len(_raw_buf) / (1024 * 1024)
                                                if _max_f and _max_f > 0:
                                                    _pct = min(100, int((_cur_f * 100) / _max_f))
                                                    _filled = min(24, (_pct * 24) // 100)
                                                    _bar = "#" * _filled + "-" * (24 - _filled)
                                                    sys.stdout.write(f"\r  Декодирование: [{_bar}] {_pct:3d}% | {_cur_f}/{_max_f} кадров ({_mb:.1f} МБ)   ")
                                                else:
                                                    _spin = "|/-\\"[int(_now * 8) % 4]
                                                    sys.stdout.write(f"\r  Декодирование {_spin}: {_cur_f} кадров ({_mb:.1f} МБ)   ")
                                                sys.stdout.flush()
                                    finally:
                                        _proc.wait()
                                        _t_out.join(timeout=2)
                                        _cur_f = max(_prog_frames, len(_raw_buf) // _px_step)
                                        _mb = len(_raw_buf) / (1024 * 1024)
                                        if _max_f and _max_f > 0:
                                            sys.stdout.write(f"\r  Декодирование: [{'#' * 24}] 100% | {_cur_f}/{_max_f} кадров ({_mb:.1f} МБ)\n")
                                        else:
                                            sys.stdout.write(f"\r  Декодирование готово: {_cur_f} кадров ({_mb:.1f} МБ)\n")
                                        sys.stdout.flush()
                                    class _ProcRes:
                                        def __init__(self, out_b, err_s, rc):
                                            self.stdout = out_b
                                            self.stderr = err_s.encode("utf-8")
                                            self.returncode = rc
                                    _pr = _ProcRes(bytes(_raw_buf), "\n".join(_err_lines), _proc.returncode)
                                    _raw = _pr.stdout or b""
                                    _px = _dec_w * _dec_h * 3
                                    _frames = []
                                    _tot_raw_f = max(1, (len(_raw) - _px + 1 + _px - 1) // _px) if len(_raw) >= _px else 0
                                    _b_last = 0.0
                                    _px_cache = {}
                                    _row_cache = {}
                                    _prev_ch = None
                                    _ramp_len = len(_ramp)
                                    _row_bytes = _dec_w * 3
                                    _half_h = (_rows // 2) if _high_q else 0
                                    _f_stride = 1
                                    if _tot_raw_f > 3600:
                                        _f_stride = 3
                                    elif _tot_raw_f > 1800:
                                        _f_stride = 2
                                    _lum_sym = [
                                        _ramp[min(_ramp_len - 1, ((_l * 77) >> 8) * _ramp_len // 256)]
                                        if False else _ramp[min(_ramp_len - 1, (_l * _ramp_len) // 256)]
                                        for _l in range(256)
                                    ]
                                    _step_bytes = _px * _f_stride
                                    _eff_tot_f = max(1, (len(_raw) - _px + _step_bytes) // _step_bytes) if len(_raw) >= _px else 0
                                    if _eff_tot_f > 0:
                                        _tot_raw_f = _eff_tot_f
                                    for _idx_f, _off in enumerate(range(0, len(_raw) - _px + 1, _step_bytes), 1):
                                        _ch = _raw[_off:_off + _px]
                                        if _prev_ch is not None and _ch == _prev_ch and _frames:
                                            _frames.append(_frames[-1])
                                        else:
                                            _rlines = []
                                            if _high_q and _half_h > 0:
                                                for _hr in range(_half_h):
                                                    _top_off = (_hr * 2 * _scale_mult) * _row_bytes
                                                    _bot_off = (_hr * 2 * _scale_mult + _scale_mult) * _row_bytes
                                                    _pair_raw = bytes(_ch[_top_off:_top_off + _row_bytes] + _ch[_bot_off:_bot_off + _row_bytes])
                                                    _cached_row = _row_cache.get(_pair_raw)
                                                    if _cached_row is not None:
                                                        _rlines.append(_cached_row)
                                                        continue
                                                    _row_s = []
                                                    for _c in range(_cols):
                                                        if _scale_mult == 3:
                                                            _i9 = _c * 9
                                                            _tr = (_pair_raw[_i9] + _pair_raw[_i9 + 3] + _pair_raw[_i9 + 6]) // 3
                                                            _tg = (_pair_raw[_i9 + 1] + _pair_raw[_i9 + 4] + _pair_raw[_i9 + 7]) // 3
                                                            _tb = (_pair_raw[_i9 + 2] + _pair_raw[_i9 + 5] + _pair_raw[_i9 + 8]) // 3
                                                            _bi9 = _row_bytes + _i9
                                                            _br = (_pair_raw[_bi9] + _pair_raw[_bi9 + 3] + _pair_raw[_bi9 + 6]) // 3
                                                            _bg = (_pair_raw[_bi9 + 1] + _pair_raw[_bi9 + 4] + _pair_raw[_bi9 + 7]) // 3
                                                            _bb = (_pair_raw[_bi9 + 2] + _pair_raw[_bi9 + 5] + _pair_raw[_bi9 + 8]) // 3
                                                        elif _scale_mult == 2:
                                                            _i6 = _c * 6
                                                            _tr = (_pair_raw[_i6] + _pair_raw[_i6 + 3]) >> 1
                                                            _tg = (_pair_raw[_i6 + 1] + _pair_raw[_i6 + 4]) >> 1
                                                            _tb = (_pair_raw[_i6 + 2] + _pair_raw[_i6 + 5]) >> 1
                                                            _bi6 = _row_bytes + _i6
                                                            _br = (_pair_raw[_bi6] + _pair_raw[_bi6 + 3]) >> 1
                                                            _bg = (_pair_raw[_bi6 + 1] + _pair_raw[_bi6 + 4]) >> 1
                                                            _bb = (_pair_raw[_bi6 + 2] + _pair_raw[_bi6 + 5]) >> 1
                                                        else:
                                                            _i3 = _c * 3
                                                            _tr, _tg, _tb = _pair_raw[_i3], _pair_raw[_i3 + 1], _pair_raw[_i3 + 2]
                                                            _bi3 = _row_bytes + _i3
                                                            _br, _bg, _bb = _pair_raw[_bi3], _pair_raw[_bi3 + 1], _pair_raw[_bi3 + 2]
                                                        _key = (1 << 24) | (((_tr >> 2) << 12) | ((_tg >> 2) << 6) | (_tb >> 2))
                                                        _bkey = (((_br >> 2) << 12) | ((_bg >> 2) << 6) | (_bb >> 2))
                                                        _tok = _px_cache.get((_key << 18) | _bkey)
                                                        if _tok is None:
                                                            _tok = f"\033[38;2;{_tr};{_tg};{_tb};48;2;{_br};{_bg};{_bb}m▀"
                                                            if len(_px_cache) < 65536:
                                                                _px_cache[(_key << 18) | _bkey] = _tok
                                                        _row_s.append(_tok)
                                                    _built_row = "".join(_row_s) + "\033[0m"
                                                    if len(_row_cache) < 32768:
                                                        _row_cache[_pair_raw] = _built_row
                                                    _rlines.append(_built_row)
                                            else:
                                                for _r in range(_rows):
                                                    _base = _r * _row_bytes
                                                    _r_raw = bytes(_ch[_base:_base + _row_bytes])
                                                    _cached_row = _row_cache.get(_r_raw)
                                                    if _cached_row is not None:
                                                        _rlines.append(_cached_row)
                                                        continue
                                                    _row_s = []
                                                    for _c in range(_cols):
                                                        _i3 = _c * 3
                                                        _cr, _cg, _cb = _r_raw[_i3], _r_raw[_i3 + 1], _r_raw[_i3 + 2]
                                                        _key = ((_cr >> 2) << 12) | ((_cg >> 2) << 6) | (_cb >> 2)
                                                        _tok = _px_cache.get(_key)
                                                        if _tok is None:
                                                            _lum = (_cr * 77 + _cg * 150 + _cb * 29) >> 8
                                                            _sym = _lum_sym[_lum]
                                                            _tok = f"\033[38;2;{_cr};{_cg};{_cb}m{_sym}"
                                                            if len(_px_cache) < 65536:
                                                                _px_cache[_key] = _tok
                                                        _row_s.append(_tok)
                                                    _built_row = "".join(_row_s) + "\033[0m"
                                                    if len(_row_cache) < 32768:
                                                        _row_cache[_r_raw] = _built_row
                                                    _rlines.append(_built_row)
                                            _frames.append(_rlines)
                                            _prev_ch = _ch
                                        _b_now = time.perf_counter()
                                        if _b_now - _b_last >= 0.12 or _idx_f == _tot_raw_f:
                                            _b_last = _b_now
                                            _bpct = min(100, int((_idx_f * 100) / max(1, _tot_raw_f)))
                                            _bbar = "#" * min(24, (_bpct * 24) // 100) + "-" * (24 - min(24, (_bpct * 24) // 100))
                                            _tot_pct = 60.0 + (_bpct / 100.0) * 40.0
                                            _tot_bar = "#" * int(round((_tot_pct / 100.0) * 28)) + "-" * max(0, 28 - int(round((_tot_pct / 100.0) * 28)))
                                            sys.stdout.write(f"\r  Общий прогресс: [{_tot_bar}] {_tot_pct:5.1f}% | Кадры [{_bbar}] {_bpct:3d}% ({_idx_f}/{_tot_raw_f})   ")
                                            sys.stdout.flush()
                                    if _tot_raw_f > 0:
                                        sys.stdout.write("\n")
                                        sys.stdout.flush()
                                    if _frames:
                                        _prev_skip = False
                                        try:
                                            _p_dur = len(_frames) / max(1, _fps_n)
                                            _p_aud = f"AUDIO ON ({_vol}%)" if (_vol > 0 and _has_audio) else "AUDIO OFF"
                                            sys.stdout.write("\033[2J\033[H")
                                            sys.stdout.write(
                                                f"=== ПРЕВЬЮ РОЛИКА [ЧИТАЛКА #{_n_pl + 1}] ===\n"
                                                f"Источник: {_target_pl[:64]}\n"
                                                f"Кадров: {len(_frames)} (~{_p_dur:.1f}s @ {_fps_n}fps) | Сетка: {_cols}x{_rows} | {_p_aud}\n"
                                                f"[Enter] — смотреть  |  [S/Q] — отмена: "
                                            )
                                            sys.stdout.write("\n".join(_frames[0]) + "\n\033[J")
                                            sys.stdout.flush()
                                            _p_ans = input().strip().lower()
                                            if _p_ans in ("s", "q", "x", "esc", "cancel", "skip"):
                                                _prev_skip = True
                                        except Exception:
                                            _prev_skip = False
                                    if _frames and not _prev_skip:
                                        if _vol > 0 and _has_audio:
                                            if _ffp:
                                                try:
                                                    _aud_proc = subprocess.Popen(
                                                        [_ffp, "-nodisp", "-autoexit", "-loglevel", "quiet", "-volume", str(_vol), _aud_src],
                                                        stdout=subprocess.DEVNULL,
                                                        stderr=subprocess.DEVNULL,
                                                    )
                                                except Exception:
                                                    _aud_proc = None
                                            elif os.name == "nt":
                                                try:
                                                    import winsound, tempfile
                                                    _fd, _wav_p = tempfile.mkstemp(prefix="np_aud_", suffix=".wav")
                                                    os.close(_fd)
                                                    _gain = max(0.0, min(2.0, _vol / 50.0))
                                                    _conv = subprocess.run(
                                                        [_ff, "-y", "-loglevel", "quiet", "-i", _aud_src, "-af", f"volume={_gain:.2f}", "-ac", "1", "-ar", "22050", _wav_p],
                                                        capture_output=True, timeout=30
                                                    )
                                                    if _conv.returncode == 0 and Path(_wav_p).exists() and Path(_wav_p).stat().st_size > 44:
                                                        _aud_wav = _wav_p
                                                        winsound.PlaySound(_aud_wav, winsound.SND_ASYNC | winsound.SND_FILENAME)
                                                except Exception:
                                                    _aud_wav = None
                                        _frame_dt = 1.0 / max(1, _fps_n)
                                        _tot_f = len(_frames)
                                        _cur_idx = 0
                                        _paused = False
                                        _quit_pl = False
                                        _seek_step_s = max(1, int(round(5 * _fps_n)))
                                        _seek_big_s = max(1, int(round(15 * _fps_n)))
                                        _sub_wavs = []
                                        def _stop_audio_now():
                                            nonlocal _aud_proc
                                            if _aud_proc is not None and _aud_proc.poll() is None:
                                                try:
                                                    _aud_proc.terminate()
                                                    _aud_proc.wait(timeout=0.5)
                                                except Exception:
                                                    pass
                                            _aud_proc = None
                                            if os.name == "nt":
                                                try:
                                                    import winsound
                                                    winsound.PlaySound(None, winsound.SND_PURGE)
                                                except Exception:
                                                    pass
                                        def _start_audio_at(_f_idx):
                                            nonlocal _aud_proc, _aud_wav
                                            if _vol <= 0 or not _has_audio:
                                                return
                                            _stop_audio_now()
                                            _pos_sec = max(0.0, _f_idx / max(1, _fps_n))
                                            if _ffp:
                                                try:
                                                    _cmd_a = [_ffp, "-nodisp", "-autoexit", "-loglevel", "quiet"]
                                                    if _pos_sec > 0.05:
                                                        _cmd_a += ["-ss", f"{_pos_sec:.2f}"]
                                                    _cmd_a += ["-volume", str(_vol), _aud_src]
                                                    _aud_proc = subprocess.Popen(
                                                        _cmd_a,
                                                        stdout=subprocess.DEVNULL,
                                                        stderr=subprocess.DEVNULL,
                                                    )
                                                except Exception:
                                                    _aud_proc = None
                                            elif os.name == "nt":
                                                try:
                                                    import winsound, tempfile
                                                    _fd, _wp = tempfile.mkstemp(prefix="np_seek_", suffix=".wav")
                                                    os.close(_fd)
                                                    _sub_wavs.append(_wp)
                                                    _gain = max(0.0, min(2.0, _vol / 50.0))
                                                    _cmd_w = [_ff, "-y", "-loglevel", "quiet"]
                                                    if _pos_sec > 0.05:
                                                        _cmd_w += ["-ss", f"{_pos_sec:.2f}"]
                                                    _cmd_w += ["-i", _aud_src, "-af", f"volume={_gain:.2f}", "-ac", "1", "-ar", "22050", _wp]
                                                    _cv = subprocess.run(_cmd_w, capture_output=True, timeout=20)
                                                    if _cv.returncode == 0 and Path(_wp).exists() and Path(_wp).stat().st_size > 44:
                                                        _aud_wav = _wp
                                                        winsound.PlaySound(_wp, winsound.SND_ASYNC | winsound.SND_FILENAME)
                                                except Exception:
                                                    pass
                                        _kb = None
                                        if os.name == "nt":
                                            try:
                                                import msvcrt as _kb
                                            except Exception:
                                                _kb = None
                                        sys.stdout.write("\033[2J\033[H")
                                        sys.stdout.flush()
                                        try:
                                            while 0 <= _cur_idx < _tot_f and not _quit_pl:
                                                _t0 = time.perf_counter()
                                                _blk = _frames[_cur_idx]
                                                _sec_cur = _cur_idx / max(1, _fps_n)
                                                _sec_tot = _tot_f / max(1, _fps_n)
                                                _st_txt = "ПАУЗА" if _paused else "ИГРАЕТ"
                                                _hdr = (
                                                    f"\033[H=== ВСТРОЕННЫЙ ПЛЕЕР NETPULSE [ЧИТАЛКА #{_n_pl + 1}] | {_st_txt} ===\n"
                                                    f"Источник: {_target_pl[:52]} | {_cur_idx + 1}/{_tot_f} ({_sec_cur:.1f}s/{_sec_tot:.1f}s) | {_cols}x{_rows}@{_fps_n}fps\n"
                                                    f"[Space/P]=Пауза  [<-/-> или [/]]= +-5s  [,/.]= +-15s  [0]=Начало  [Q/Esc]=Выход\n\n"
                                                )
                                                sys.stdout.write(_hdr + "\n".join(_blk) + "\n\033[J")
                                                sys.stdout.flush()
                                                _moved = False
                                                _wait_until = _t0 + _frame_dt
                                                while True:
                                                    if _kb is not None and _kb.kbhit():
                                                        _ch_k = _kb.getch()
                                                        if _ch_k in (b"\x00", b"\xe0"):
                                                            _ch_ext = _kb.getch()
                                                            if _ch_ext == b"K":  # Left arrow
                                                                _cur_idx = max(0, _cur_idx - _seek_step_s)
                                                                _moved = True
                                                                if not _paused:
                                                                    _start_audio_at(_cur_idx)
                                                                break
                                                            elif _ch_ext == b"M":  # Right arrow
                                                                _cur_idx = min(_tot_f - 1, _cur_idx + _seek_step_s)
                                                                _moved = True
                                                                if not _paused:
                                                                    _start_audio_at(_cur_idx)
                                                                break
                                                            elif _ch_ext == b"G":  # Home
                                                                _cur_idx = 0
                                                                _moved = True
                                                                if not _paused:
                                                                    _start_audio_at(_cur_idx)
                                                                break
                                                        elif _ch_k in (b"q", b"Q", b"\x1b"):
                                                            _quit_pl = True
                                                            break
                                                        elif _ch_k in (b" ", b"p", b"P"):
                                                            _paused = not _paused
                                                            if _paused:
                                                                _stop_audio_now()
                                                            else:
                                                                _start_audio_at(_cur_idx)
                                                            _moved = True
                                                            break
                                                        elif _ch_k == b"[":
                                                            _cur_idx = max(0, _cur_idx - _seek_step_s)
                                                            _moved = True
                                                            if not _paused:
                                                                _start_audio_at(_cur_idx)
                                                            break
                                                        elif _ch_k == b"]":
                                                            _cur_idx = min(_tot_f - 1, _cur_idx + _seek_step_s)
                                                            _moved = True
                                                            if not _paused:
                                                                _start_audio_at(_cur_idx)
                                                            break
                                                        elif _ch_k == b",":
                                                            _cur_idx = max(0, _cur_idx - _seek_big_s)
                                                            _moved = True
                                                            if not _paused:
                                                                _start_audio_at(_cur_idx)
                                                            break
                                                        elif _ch_k == b".":
                                                            _cur_idx = min(_tot_f - 1, _cur_idx + _seek_big_s)
                                                            _moved = True
                                                            if not _paused:
                                                                _start_audio_at(_cur_idx)
                                                            break
                                                        elif _ch_k == b"0":
                                                            _cur_idx = 0
                                                            _moved = True
                                                            if not _paused:
                                                                _start_audio_at(_cur_idx)
                                                            break
                                                    if _paused:
                                                        time.sleep(0.05)
                                                        continue
                                                    _now_w = time.perf_counter()
                                                    if _now_w >= _wait_until:
                                                        break
                                                    time.sleep(min(0.02, _wait_until - _now_w))
                                                if _quit_pl:
                                                    break
                                                if not _moved and not _paused:
                                                    _cur_idx += 1
                                        finally:
                                            _stop_audio_now()
                                            for _sw in _sub_wavs:
                                                try:
                                                    Path(_sw).unlink(missing_ok=True)
                                                except Exception:
                                                    pass
                                    else:
                                        _ff_err = (_pr.stderr or b"").decode("utf-8", errors="ignore").strip()
                                        print("  [!] Не удалось декодировать кадры по этой ссылке.")
                                        if _ff_err:
                                            print(f"  [ffmpeg]: {_ff_err.splitlines()[-1][:110]}")
                                finally:
                                    if _aud_proc is not None and _aud_proc.poll() is None:
                                        try:
                                            _aud_proc.terminate()
                                        except Exception:
                                            pass
                                    if "_aud_wav" in locals() and _aud_wav:
                                        try:
                                            import winsound
                                            winsound.PlaySound(None, winsound.SND_PURGE)
                                        except Exception:
                                            pass
                                        try:
                                            Path(_aud_wav).unlink(missing_ok=True)
                                        except Exception:
                                            pass
                                    if _yt_tmp_file:
                                        try:
                                            Path(_yt_tmp_file).unlink(missing_ok=True)
                                        except Exception:
                                            pass
                                    if _yt_tmp_file:
                                        try:
                                            Path(_yt_tmp_file).unlink(missing_ok=True)
                                        except Exception:
                                            pass
                            else:
                                print("  [!] ffmpeg не найден в PATH.")
                        except Exception as _pe:
                            print(f"  [!] Ошибка плеера: {_pe}")
                        try:
                            if _tot_f > 0 and not _quit_pl:
                                while True:
                                    _has_next = (_n_pl + 1) < len(page_links)
                                    _menu_txt = "\n  [R] Повтор" + ("  |  [N] Следующее видео" if _has_next else "") + "  |  [p1..pN] Другое видео  |  [Q / Enter] В читалку: "
                                    _post_cmd = input(_menu_txt).strip().lower()
                                    if _post_cmd in ("", "q", "exit", "b"):
                                        break
                                    if _post_cmd in ("r", "replay"):
                                        _cur_idx = 0
                                        _paused = False
                                        _quit_pl = False
                                        _start_audio_at(0)
                                        sys.stdout.write("\033[2J\033[H")
                                        sys.stdout.flush()
                                        while 0 <= _cur_idx < _tot_f and not _quit_pl:
                                            _t0 = time.perf_counter()
                                            _blk = _frames[_cur_idx]
                                            _sec_cur = _cur_idx / max(1, _fps_n)
                                            _sec_tot = _tot_f / max(1, _fps_n)
                                            _st_txt = "ПАУЗА" if _paused else "ИГРАЕТ"
                                            _hdr = (
                                                f"\033[H=== ВСТРОЕННЫЙ ПЛЕЕР NETPULSE [ЧИТАЛКА #{_n_pl + 1}] | {_st_txt} ===\n"
                                                f"Источник: {_target_pl[:52]} | {_cur_idx + 1}/{_tot_f} ({_sec_cur:.1f}s/{_sec_tot:.1f}s) | {_cols}x{_rows}@{_fps_n}fps\n"
                                                f"[Space/P]=Пауза  [<-/-> или [/]]= +-5s  [,/.]= +-15s  [0]=Начало  [Q/Esc]=Выход\n\n"
                                            )
                                            sys.stdout.write(_hdr + "\n".join(_blk) + "\n\033[J")
                                            sys.stdout.flush()
                                            _moved = False
                                            _wait_until = _t0 + _frame_dt
                                            while True:
                                                if _kb is not None and _kb.kbhit():
                                                    _ch_k = _kb.getch()
                                                    if _ch_k in (b"\x00", b"\xe0"):
                                                        _ch_ext = _kb.getch()
                                                        if _ch_ext == b"K":
                                                            _cur_idx = max(0, _cur_idx - _seek_step_s)
                                                            _moved = True
                                                            if not _paused:
                                                                _start_audio_at(_cur_idx)
                                                            break
                                                        elif _ch_ext == b"M":
                                                            _cur_idx = min(_tot_f - 1, _cur_idx + _seek_step_s)
                                                            _moved = True
                                                            if not _paused:
                                                                _start_audio_at(_cur_idx)
                                                            break
                                                        elif _ch_ext == b"G":
                                                            _cur_idx = 0
                                                            _moved = True
                                                            if not _paused:
                                                                _start_audio_at(_cur_idx)
                                                            break
                                                    elif _ch_k in (b"q", b"Q", b"\x1b"):
                                                        _quit_pl = True
                                                        break
                                                    elif _ch_k in (b" ", b"p", b"P"):
                                                        _paused = not _paused
                                                        if _paused:
                                                            _stop_audio_now()
                                                        else:
                                                            _start_audio_at(_cur_idx)
                                                        _moved = True
                                                        break
                                                    elif _ch_k == b"[":
                                                        _cur_idx = max(0, _cur_idx - _seek_step_s)
                                                        _moved = True
                                                        if not _paused:
                                                            _start_audio_at(_cur_idx)
                                                        break
                                                    elif _ch_k == b"]":
                                                        _cur_idx = min(_tot_f - 1, _cur_idx + _seek_step_s)
                                                        _moved = True
                                                        if not _paused:
                                                            _start_audio_at(_cur_idx)
                                                        break
                                                    elif _ch_k == b",":
                                                        _cur_idx = max(0, _cur_idx - _seek_big_s)
                                                        _moved = True
                                                        if not _paused:
                                                            _start_audio_at(_cur_idx)
                                                        break
                                                    elif _ch_k == b".":
                                                        _cur_idx = min(_tot_f - 1, _cur_idx + _seek_big_s)
                                                        _moved = True
                                                        if not _paused:
                                                            _start_audio_at(_cur_idx)
                                                        break
                                                    elif _ch_k == b"0":
                                                        _cur_idx = 0
                                                        _moved = True
                                                        if not _paused:
                                                            _start_audio_at(_cur_idx)
                                                        break
                                                if _paused:
                                                    time.sleep(0.05)
                                                    continue
                                                _now_w = time.perf_counter()
                                                if _now_w >= _wait_until:
                                                    break
                                                time.sleep(min(0.02, _wait_until - _now_w))
                                            if _quit_pl:
                                                break
                                            if not _moved and not _paused:
                                                _cur_idx += 1
                                        _stop_audio_now()
                                        continue
                                    if _post_cmd in ("n", "next") and _has_next:
                                        return page_links[_n_pl + 1]
                                    if _post_cmd.startswith("p") and _post_cmd[1:].isdigit():
                                        _idx_jump = int(_post_cmd[1:]) - 1
                                        if 0 <= _idx_jump < len(page_links):
                                            return page_links[_idx_jump]
                                    if _post_cmd.isdigit():
                                        _idx_jump = int(_post_cmd) - 1
                                        if 0 <= _idx_jump < len(page_links):
                                            return page_links[_idx_jump]
                            else:
                                input("\n  Нажмите Enter для возврата в читалку...")
                        except Exception:
                            pass
                else:
                    print("  Неверный номер ссылки для плеера.")
                    input("  Нажмите Enter...")
            elif low_a.startswith("dl") and low_a[2:].isdigit():
                n_dl = int(low_a[2:]) - 1
                if 0 <= n_dl < len(page_links):
                    _download_with_check(page_links[n_dl])
                    input("  Нажмите Enter...")
            elif low_a.isdigit():
                n_go = int(low_a) - 1
                if 0 <= n_go < len(page_links):
                    _picked_u = page_links[n_go]
                    if "playlist?list=" in (_picked_u or "").lower():
                        _pl_title_lbl = (_link_title_map.get(_picked_u) if "_link_title_map" in locals() and isinstance(_link_title_map, dict) else "") or _picked_u
                        print(f"  [*] Загружаю видео плейлиста: {_pl_title_lbl} ...")
                        try:
                            _pl_vids = _np_fetch_yt_playlist_items(_picked_u, limit=60, start=1)
                        except Exception as _pl_err:
                            _pl_vids = []
                            print(f"  [!] Ошибка чтения плейлиста: {_pl_err}")
                        if _pl_vids:
                            page_title = f"YT Плейлист: {(_pl_title_lbl or 'Playlist')[:68]}"
                            page_url = _picked_u
                            page_links = [u for _, u in _pl_vids]
                            lines_out = [f"=== ПЛЕЙЛИСТ ({len(_pl_vids)}) ==="] + [
                                f"[{iv}] {tv} — {uv}" for iv, (tv, uv) in enumerate(_pl_vids, 1)
                            ]
                            _link_title_map = {uv: tv[:65] for tv, uv in _pl_vids}
                            pos = 0
                            link_pos = 0
                            print(f"  [+] Загружено видео из плейлиста: {len(_pl_vids)}. Используй [1..{len(_pl_vids)}] или [p1..p{len(_pl_vids)}].")
                        else:
                            print("  [!] Не удалось получить видео плейлиста.")
                            input("  Enter для продолжения...")
                        continue
                    return _picked_u
            elif act.startswith("/") or low_a.startswith("f "):
                _needle = (act[1:] if act.startswith("/") else act[2:]).strip().lower()
                if _needle:
                    _hit_idx = next((i for i, _ln in enumerate(lines_out) if _needle in _ln.lower()), None)
                    if _hit_idx is not None:
                        pos = (_hit_idx // step) * step
                    else:
                        _link_hit = next((i for i, _lk in enumerate(page_links) if _needle in _lk.lower()), None)
                        if _link_hit is not None:
                            return page_links[_link_hit]
                        print(f"  [!] Совпадений для '{_needle}' не найдено.")
                        input("  Нажмите Enter...")
            elif low_a.startswith("yt "):
                _yt_q = act[3:].strip()
                if _yt_q:
                    return "https://www.youtube.com/results?search_query=" + _np_parse.quote(_yt_q)
            else:
                if pos + step < len(lines_out):
                    pos += step
                else:
                    return None

    def _security_check_url(target_url):
        parsed = _np_parse.urlparse(target_url)
        host = (parsed.hostname or "").lower()
        path = (parsed.path or "").lower()
        notes = []
        risk_level = "OK"
        if parsed.scheme != "https":
            notes.append("нет HTTPS")
            risk_level = "WARN"
        if any(path.endswith(ext) for ext in risky_exts):
            notes.append("исполняемый/установочный файл")
            risk_level = "HIGH"
        quar = CFG.get("quarantine", []) if isinstance(CFG.get("quarantine"), list) else []
        if any(q and str(q).lower() in host for q in quar):
            notes.append("домен в карантине")
            risk_level = "HIGH"
        vt_key = (CFG.get("virustotal_api_key") or os.environ.get("VT_API_KEY") or "").strip()
        vt_note = "AV-API не задан (локальная проверка)"
        if vt_key:
            try:
                import base64
                url_id = base64.urlsafe_b64encode(target_url.encode("utf-8")).decode("ascii").rstrip("=")
                (_netpulse_fetch_page(f"https://www.virustotal.com/api/v3/urls/{url_id}"))
                if r_vt.status_code == 200:
                    stats = r_vt.json().get("data", {}).get("attributes", {}).get("last_analysis_stats", {})
                    mal = int(stats.get("malicious", 0))
                    susp = int(stats.get("suspicious", 0))
                    vt_note = f"VT: malicious={mal}, suspicious={susp}"
                    if mal > 0:
                        risk_level = "HIGH"
                    elif susp > 0 and risk_level == "OK":
                        risk_level = "WARN"
                else:
                    vt_note = f"VT статус {r_vt.status_code} (локальная проверка)"
            except Exception as ex:
                vt_note = f"VT недоступен: {ex} (локальная проверка)"
        if not notes:
            notes.append("базовые признаки в норме")
        return risk_level, f"{", ".join(notes)} | {vt_note}"

    def _download_with_check(target_url):
        lvl, info = _security_check_url(target_url)
        print(f"  Проверка [{lvl}]: {info}")
        if lvl == "HIGH":
            conf = input("  [91mПовышенный риск! Всё равно скачать файл? [y/N] > [0m").strip().lower()
            if conf not in ("y", "yes", "д", "да"):
                print("  Скачивание отменено.")
                return
        parsed = _np_parse.urlparse(target_url)
        fname = os.path.basename(parsed.path) or "downloaded_file.bin"
        fname = _np_re.sub(r"[<>:\"/\\|?*]+", "_", fname)[:120]
        if "." not in fname:
            fname += ".html"
        out_path = os.path.join(dl_dir, fname)
        try:
            with (_netpulse_fetch_page(target_url)) as r:
                r.raise_for_status()
                total_b = 0
                with open(out_path, "wb") as f_out:
                    for chunk in r.iter_content(chunk_size=65536):
                        if chunk:
                            f_out.write(chunk)
                            total_b += len(chunk)
            print(f"  [92m[OK] Сохранено в: {out_path} ({total_b // 1024} KB)[0m")
        except Exception as ex:
            print(f"  [91m[!] Ошибка скачивания: {ex}[0m")

    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print(f"{c}{b_line('top', 78)}\n{box_row('КОНСОЛЬНЫЙ БРАУЗЕР И ПОИСК • NETPULSE', c, 78)}\n{b_line('bot', 78)}{RST}")
        print(f"  Движок: {c}{engine}{RST} | Загрузок: {dl_dir}")
        print("  Введите запрос, номер ссылки [01..N], [DL01..DLN] скачать, [L] список ссылок, [H] история, [E] движок или [0] выход.")
        q = input("  > ").strip()
        if q in ("0", "exit", "q", "выход"):
            break
        if q.lower() == "e":
            engine = "duckduckgo" if engine == "yandex" else "yandex"
            continue
        low_q = q.lower()
        if low_q == "bm+":
            _bm_list = load_bookmarks()
            _bm_u = last_links[0] if last_links else ""
            if not _bm_u:
                _bm_u = input("  URL для сохранения в закладки: ").strip()
            if _bm_u:
                _bm_list.append({"title": _bm_u, "url": _bm_u})
                save_bookmarks(_bm_list)
                print(f"  [+] Добавлено в закладки [{len(_bm_list)}]: {_bm_u}")
            else:
                print("  [!] URL не задан.")
            input("  Нажмите Enter...")
            continue
        if low_q.startswith("bm-") or low_q.startswith("bm del"):
            _bm_list = load_bookmarks()
            _bm_parts = q.strip().split(maxsplit=1)
            if len(_bm_parts) == 2 and _bm_parts[1].strip().isdigit():
                _bm_idx = int(_bm_parts[1].strip()) - 1
                if 0 <= _bm_idx < len(_bm_list):
                    _bm_rem = _bm_list.pop(_bm_idx)
                    save_bookmarks(_bm_list)
                    print(f"  [-] Удалена закладка: {_bm_rem.get('title')}")
                else:
                    print("  [!] Неверный номер закладки.")
            else:
                print("  [!] Укажите номер: bm- 1")
            input("  Нажмите Enter...")
            continue
        if low_q == "bm" or (low_q.startswith("bm") and low_q[2:].strip().isdigit()):
            _bm_list = load_bookmarks()
            if not _bm_list:
                print("  [!] Закладок пока нет. Введите bm+ для добавления.")
                input("  Нажмите Enter...")
                continue
            _bm_pick_idx = None
            if len(low_q) > 2 and low_q[2:].strip().isdigit():
                _bm_pick_idx = int(low_q[2:].strip()) - 1
            else:
                print("\n  === ЗАКЛАДКИ ===")
                for _bi, _bb in enumerate(_bm_list, 1):
                    print(f"  [{_bi}] {_bb['title']} -> {_bb['url']}")
                _bm_ans = input("  Номер закладки (Enter — отмена): ").strip()
                if _bm_ans.isdigit():
                    _bm_pick_idx = int(_bm_ans) - 1
            if _bm_pick_idx is not None and 0 <= _bm_pick_idx < len(_bm_list):
                cur_u = _bm_list[_bm_pick_idx]["url"]
                print(f"  Выбрана закладка: {cur_u}")
                _bm_open_ans = input("  Открыть в читалке [Enter = да, n = только показать URL]? ").strip().lower()
                if _bm_open_ans not in ("n", "no", "н", "нет"):
                    if not last_links:
                        last_links.append(cur_u)
                    else:
                        last_links[0] = cur_u
                    q = "1"
                else:
                    input("  Нажмите Enter...")
                    continue
            elif _bm_pick_idx is not None:
                print("  [!] Нет закладки с таким номером.")
                input("  Нажмите Enter...")
                continue
        if low_q == "l":
            if last_links:
                print(f"\n  {c}Доступные для открытия ссылки ({len(last_links)}):{RST}")
                for i_l, lk_item in enumerate(last_links, 1):
                    print(f"    {i_l:02d}. {lk_item}")
            else:
                print("  Список ссылок пока пуст. Сначала выполните поисковый запрос.")
            input("\n  Нажмите Enter...")
            continue
        if low_q == "h":
            if search_history:
                print(f"\n  {c}История поиска (последние {min(len(search_history), 15)}):{RST}")
                for idx_h, item_h in enumerate(search_history[-15:], 1):
                    print(f"    {idx_h:02d}. [{item_h['engine']}] {item_h['query']} -> {item_h['count']} ссылок ({item_h['status']})")
            else:
                print("  История поиска пока пуста.")
            input("\n  Нажмите Enter...")
            continue
        if low_q.startswith("dl") and low_q[2:].isdigit():
            idx_dl = int(low_q[2:]) - 1
            if 0 <= idx_dl < len(last_links):
                _download_with_check(last_links[idx_dl])
            else:
                print("  Неверный номер ссылки для скачивания.")
            input("  Нажмите Enter...")
            continue
        if q.isdigit():
            idx_go = int(q) - 1
            if 0 <= idx_go < len(last_links):
                cur_u = last_links[idx_go]
                while cur_u:
                    try:
                        try:
                            _js_html = _np_render_js_html(cur_u)
                        except NameError:
                            _js_html = None
                        if _js_html and len(_js_html.strip()) > 200:
                            html_p = _js_html
                            class _JsResp:
                                def __init__(self, u):
                                    self.url = u
                                def raise_for_status(self):
                                    return None
                            html_page = _JsResp(cur_u)
                        else:
                            _fetched = _netpulse_fetch_page(cur_u)
                            if isinstance(_fetched, str):
                                html_p = _fetched
                                class _StrResp:
                                    def __init__(self, u):
                                        self.url = u
                                    def raise_for_status(self):
                                        return None
                                html_page = _StrResp(cur_u)
                            else:
                                html_page = _fetched
                                html_page.raise_for_status()
                                if "_decode_resp" in globals():
                                    html_p = _decode_resp(html_page)
                                elif hasattr(html_page, "text"):
                                    html_p = html_page.text
                                else:
                                    html_p = bytes(html_page.content()).decode("utf-8", errors="replace")
                        cur_u = _render_readable_page(html_p, html_page.url or cur_u)
                    except Exception as ex:
                        print(f"  [91m[!] Не удалось открыть страницу: {ex}[0m")
                        input("  Нажмите Enter...")
                        break
            else:
                print("  Неверный номер ссылки.")
                input("  Нажмите Enter...")
            continue

        try:
            global _sys, _threading, _time
            _stop_spin = _threading.Event()
            _spin_holder: dict = {}
            def _clear_progress_line(): _sys.stdout.write("\r" + (" " * 84) + "\r"); _sys.stdout.flush()
            def _spin_worker(eng_name: str) -> None:
                step = 0
                while not _stop_spin.is_set():
                    width = 24
                    pos = step % width
                    bar = "".join("█" if i == pos or i == (pos + 1) % width else "░" for i in range(width))
                    _sys.stdout.write(f"\r[{bar}] Поиск ({eng_name})...")
                    _sys.stdout.flush()
                    step += 1
                    _stop_spin.wait(0.09)
                _clear_progress_line()
            def _run_search_bg(q_val: str, eng_val: str) -> None:
                try:
                    _spin_holder["res"] = fetch_search_results(q_val, engine=eng_val)
                except Exception as e_bg:
                    _spin_holder["err"] = e_bg
                finally:
                    _stop_spin.set()
            _t_spin = _threading.Thread(target=_spin_worker, args=(engine,), daemon=True)
            _t_srch = _threading.Thread(target=_run_search_bg, args=(q, engine), daemon=True)
            _t_spin.start()
            _t_srch.start()
            while _t_srch.is_alive():
                _t_srch.join(timeout=0.1)
            _stop_spin.set()
            _t_spin.join(timeout=0.5)
            def _clear_progress_line(): _sys.stdout.write("\r" + (" " * 84) + "\r"); _sys.stdout.flush()
            _clear_progress_line()
            if "err" in _spin_holder:
                raise _spin_holder["err"]
            collected, status_info = _spin_holder.get("res", ([], ""))
            seen_u = set()
            last_links = []
            for lk in collected:
                if lk not in seen_u:
                    seen_u.add(lk)
                    last_links.append(lk)
            _NP_LAST_LINKS = list(last_links)
            search_history.append({
                "query": q,
                "engine": engine,
                "count": len(last_links),
                "status": status_info,
            })
            if last_links:
                try:
                    CFG["last_search_urls"] = list(last_links)
                except Exception:
                    pass
                _render_google_style_results(q, last_links, status_info)
                while True:
                    _q_cmd = input("\n  Enter — далее  |  p1..p10 (или v1 / play1) — открыть ссылку в плеере: ").strip().lower()
                    if not _q_cmd:
                        break
                    _num_str = ""
                    for _pref in ("play", "p", "v"):
                        if _q_cmd.startswith(_pref) and _q_cmd[len(_pref):].strip().isdigit():
                            _num_str = _q_cmd[len(_pref):].strip()
                            break
                    if not _num_str:
                        print("  [!] Укажи номер вида p1, p01, v1 или play1 (либо Enter для выхода).")
                        continue
                    _idx0 = int(_num_str) - 1
                    if not (0 <= _idx0 < len(last_links)):
                        print(f"  [!] Ссылки с номером {int(_num_str)} нет в выдаче (доступно 1..{len(last_links)}).")
                        continue
                    _picked_url = last_links[_idx0]
                    if any(_d in _picked_url.lower() for _d in ("youtube.com", "youtu.be")):
                        _yt_bin = shutil.which("yt-dlp")
                        if _yt_bin:
                            try:
                                import subprocess as _sp
                                _yt_pr = _sp.run(
                                    [_yt_bin, "--no-warnings", "-f", "best[ext=mp4]/best", "-g", _picked_url],
                                    capture_output=True,
                                    text=True,
                                    timeout=12,
                                )
                                _yt_lines = [_ln.strip() for _ln in (_yt_pr.stdout or "").splitlines() if _ln.strip()]
                                if _yt_lines:
                                    _picked_url = _yt_lines[0]
                                    print("  [+] Прямой поток YouTube получен через yt-dlp.")
                            except Exception as _yte:
                                print(f"  [!] Не удалось получить поток через yt-dlp: {_yte}")
                        else:
                            print("  [!] yt-dlp не найден в PATH — пробую открыть ссылку напрямую.")
                    if not CFG.get("dev_mode", False):
                        print("  \033[91m[!] Сначала активируй Dev Mode кодом 7937!\033[0m")
                        continue
                    _fps_in = input("  FPS [1=12, 2=18, 3=24, 4=30 или своё число, Enter=18]: ").strip()
                    _fps_map = {"1": 12, "2": 18, "3": 24, "4": 30}
                    _fps_n = _fps_map.get(_fps_in, int(_fps_in) if _fps_in.isdigit() and 1 <= int(_fps_in) <= 60 else 18)

                    _min_in = input("  Длительность в минутах (например 0.5, 1; Enter=0.5): ").strip().replace(",", ".")
                    try:
                        _mins_v = float(_min_in) if _min_in else 0.5
                        if _mins_v <= 0:
                            _mins_v = 0.5
                    except Exception:
                        _mins_v = 0.5
                    _max_f = max(1, int(round(_mins_v * 60.0 * _fps_n)))

                    _vol_in = input(f"  Громкость 0-100 (0=без звука, Enter={CFG.get('music_vol', 60)}): ").strip()
                    try:
                        _vol = int(_vol_in) if _vol_in else int(CFG.get("music_vol", 60))
                        _vol = max(0, min(100, _vol))
                    except Exception:
                        _vol = max(0, min(100, int(CFG.get("music_vol", 60))))

                    _sz_sel = input("  Размер окна [1=маленькое, 2=среднее, 3=полный экран, Enter=2]: ").strip() or "2"
                    _sz_map = {
                        "1": (88, 24, "МАЛЕНЬКОЕ"),
                        "2": (124, 34, "СРЕДНЕЕ"),
                        "3": (156, 42, "ПОЛНЫЙ ЭКРАН"),
                    }
                    _cols, _rows, _sz_lbl = _sz_map.get(_sz_sel, _sz_map["2"])

                    _ff = shutil.which("ffmpeg")
                    _ffp = shutil.which("ffplay")
                    _win_hwnd = None
                    _user32 = None
                    if os.name == "nt" and _sz_sel == "3":
                        try:
                            import ctypes as _ct
                            _user32 = _ct.windll.user32
                            _win_hwnd = _ct.windll.kernel32.GetConsoleWindow()
                            if _win_hwnd and _user32:
                                _user32.ShowWindow(_win_hwnd, 3)
                                time.sleep(0.15)
                        except Exception:
                            _win_hwnd = None
                            _user32 = None

                    print(f"  [*] Запуск [{_sz_lbl} {_cols}x{_rows}, {_fps_n} FPS, {_max_f} кадров] -> {_picked_url}")
                    try:
                        if _ff:
                            _ramp = " .:-=+*#%@"
                            _aud_proc = None
                            if _ffp and _vol > 0:
                                try:
                                    _aud_proc = subprocess.Popen(
                                        [_ffp, "-nodisp", "-autoexit", "-loglevel", "quiet", "-volume", str(_vol), _picked_url],
                                        stdout=subprocess.DEVNULL,
                                        stderr=subprocess.DEVNULL,
                                    )
                                except Exception:
                                    _aud_proc = None
                            try:
                                _cmd = [
                                    _ff, "-loglevel", "error", "-i", _picked_url,
                                    "-vf", f"fps={_fps_n},scale={_cols}:{_rows}",
                                    "-frames:v", str(_max_f),
                                    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"
                                ]
                                _pr = subprocess.run(_cmd, capture_output=True, timeout=40)
                                _raw = _pr.stdout or b""
                                _px = _cols * _rows * 3
                                _frames = []
                                for _off in range(0, len(_raw) - _px + 1, _px):
                                    _ch = _raw[_off:_off + _px]
                                    _rlines = []
                                    for _r in range(_rows):
                                        _row_s = []
                                        _base = _r * _cols * 3
                                        for _c in range(_cols):
                                            _i3 = _base + _c * 3
                                            _cr, _cg, _cb = _ch[_i3], _ch[_i3 + 1], _ch[_i3 + 2]
                                            _lum = (_cr * 77 + _cg * 150 + _cb * 29) >> 8
                                            _sym = _ramp[min(len(_ramp) - 1, (_lum * len(_ramp)) // 256)]
                                            _row_s.append(f"\033[38;2;{_cr};{_cg};{_cb}m{_sym}")
                                        _rlines.append("".join(_row_s) + "\033[0m")
                                    _frames.append(_rlines)
                                if _frames:
                                    for _fi, _blk in enumerate(_frames, 1):
                                        os.system("cls" if os.name == "nt" else "clear")
                                        print(f"=== ВСТРОЕННЫЙ ПЛЕЕР NETPULSE [ПОИСК #{_idx0 + 1}] ===")
                                        print(f"Источник: {_picked_url[:68]} | Кадр {_fi}/{len(_frames)}\n")
                                        for _ln in _blk:
                                            print(_ln)
                                        time.sleep(1.0 / _fps_n)
                                else:
                                    print("  [!] Не удалось декодировать кадры по этой ссылке.")
                            finally:
                                if _aud_proc is not None and _aud_proc.poll() is None:
                                    try:
                                        _aud_proc.terminate()
                                    except Exception:
                                        pass
                                if _win_hwnd and _user32:
                                    try:
                                        _user32.ShowWindow(_win_hwnd, 9)
                                    except Exception:
                                        pass
                        else:
                            print("  [!] ffmpeg не найден в PATH.")
                    except Exception as _pe:
                        print(f"  [!] Ошибка плеера: {_pe}")
                    input("\n  Нажмите Enter для возврата к выдаче поиска...")
                    _render_google_style_results(q, last_links, status_info)
            else:
                print(f"  Ссылки не найдены ({status_info}). Попробуйте переключить движок [E] или другой запрос.")
        except Exception as e:
            print(f"  [!] Ошибка поиска: {e}")
        input("\n  Нажмите Enter...")

def p2p_hub_ui():


    c = CFG["color"]


    print(f"\n{c}=== P2P ДРУЗЬЯ И МЕССЕНДЖЕР (ЭКСПЕРИМЕНТ) ==={RST}")


    print("  Работает в LAN, по прямому IP:PORT (с открытым портом) или поверх туннеля/VPN.")


    mode = input("  1. Ждать друга на порту  2. Подключиться к другу (IP:PORT) > ").strip()


    conn = None


    srv = None


    try:


        if mode == "1":


            p_in = input("Порт (по умолчанию 19090) > ").strip()


            port = int(p_in) if p_in.isdigit() and 1024 <= int(p_in) <= 65535 else 19090


            srv = _np_sock.socket(_np_sock.AF_INET, _np_sock.SOCK_STREAM)


            srv.setsockopt(_np_sock.SOL_SOCKET, _np_sock.SO_REUSEADDR, 1)


            srv.bind(("0.0.0.0", port))


            srv.listen(1)


            print(f"{c}[*] Ожидание друга на :{port}... (Ctrl+C для отмены){RST}")


            conn, addr = srv.accept()


            print(f"{c}[+] Подключился друг: {addr}{RST}")


        elif mode == "2":


            target = input("Введите IP:PORT друга (напр. 127.0.0.1:19090) > ").strip()


            host, port_s = target.rsplit(":", 1)


            conn = _np_sock.socket(_np_sock.AF_INET, _np_sock.SOCK_STREAM)


            conn.settimeout(8)


            conn.connect((host.strip(), int(port_s.strip())))


            conn.settimeout(None)


            print(f"{c}[+] Подключено к {target}!{RST}")


        else:


            return





        stop_ev = _np_th.Event()


        def _reader():


            while not stop_ev.is_set():


                try:


                    data = conn.recv(4096)


                    if not data:


                        break


                    print(f"\n\033[96m[Друг]:\033[0m {data.decode('utf-8', errors='replace')}")


                except Exception:


                    break


            stop_ev.set()





        _np_th.Thread(target=_reader, daemon=True).start()


        print("  Пишите сообщения. Команда /exit — выход.")


        while not stop_ev.is_set():


            msg = input("> ")


            if msg.strip() == "/exit":


                break


            conn.sendall(msg.encode("utf-8"))


    except KeyboardInterrupt:


        print(f"\n{c}[!] Отменено.{RST}")


    except Exception as e:


        print(f"\033[91m[!] Ошибка P2P: {e}\033[0m")


    finally:


        for obj in (conn, srv):


            if obj is not None:


                try:


                    obj.close()


                except Exception:


                    pass





def sni_port_checker_ui():


    import socket


    import time





    c = CFG["color"]
    _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(CFG.get("color", "\033[96m")) if "_get_visual_colors" in globals() else (CFG["color"], CFG["color"], CFG["color"], "auto")



    while True:


        os.system("cls" if os.name == "nt" else "clear")


        print(f"{c}{b_line('top', 72)}\n{box_row('SNI & PORT CHECKER • NETPULSE', c)}\n{b_line('bot', 72)}{RST}")


        host = input("\nДомен / SNI / IP (или Enter для выхода) > ").strip()


        if not host:


            break


        ports_raw = input("Порты через запятую [443,8443,80] > ").strip()


        ports = []


        for token in (ports_raw or "443,8443,80").split(","):


            token = token.strip()


            if token.isdigit():


                pr = int(token)


                if 1 <= pr <= 65535:


                    ports.append(pr)


        if not ports:


            ports = [443, 8443, 80]





        print(f"\n  {c}Проверка {host}:{RST}")


        for pr in ports:


            t0 = time.perf_counter()


            try:


                with socket.create_connection((host, pr), timeout=4):


                    ms = (time.perf_counter() - t0) * 1000


                    print(f"    Порт {pr:<5} -> \033[92mOPEN\033[0m ({ms:.1f} ms)")


            except Exception as ex:


                ms = (time.perf_counter() - t0) * 1000


                print(f"    Порт {pr:<5} -> \033[91mCLOSED/TIMEOUT\033[0m ({ms:.1f} ms) [{ex}]")





        px = get_px()


        if px:


            try:


                t0 = time.perf_counter()


                r = requests.head(f"https://{host}", proxies=px, timeout=6, allow_redirects=True)


                ms = (time.perf_counter() - t0) * 1000


                print(f"    Через прокси (HTTPS HEAD) -> HTTP {r.status_code} ({ms:.1f} ms)")


            except Exception as ex:


                print(f"    Через прокси (HTTPS HEAD) -> ошибка: {ex}")


        input("\nНажмите Enter...")








def bookmarks_notes_ui():


    from pathlib import Path


    import json as _np_json


    import webbrowser as _np_wb





    c = CFG["color"]


    bm_path = Path("bookmarks.json")


    nt_path = Path("notes.txt")





    def _load_bm():


        if not bm_path.exists():


            return []


        try:


            data = _np_json.loads(bm_path.read_text(encoding="utf-8"))


            return data if isinstance(data, list) else []


        except Exception:


            return []





    def _save_bm(items):


        bm_path.write_text(_np_json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")





    while True:


        os.system("cls" if os.name == "nt" else "clear")


        bms = _load_bm()


        print(f"{c}{b_line('top', 72)}\n{box_row('BOOKMARKS & NOTES • NETPULSE', c)}\n{b_line('bot', 72)}{RST}")


        print(f"  {c}[A]{RST} добавить закладку | {c}[1-{len(bms)}]{RST} открыть URL | {c}[N]{RST} добавить заметку | {c}[V]{RST} прочитать notes.txt | {c}[Enter]{RST} выход\n")


        if bms:


            for i, item in enumerate(bms[:15], 1):


                print(f"    {i:02d}. {item.get('title', 'Без названия')[:35]} -> {item.get('url', '')[:55]}")


        else:


            print(f"  {DIM}Закладок пока нет.{RST}")





        act = input("\nВыбор > ").strip()


        if not act:


            break


        up = act.upper()


        if up == "A":


            url = input("URL > ").strip()


            title = input("Подпись > ").strip() or url


            if url:


                bms.append({"title": title, "url": url})


                _save_bm(bms)


        elif up == "N":


            note = input("Текст заметки/команды > ").strip()


            if note:


                with nt_path.open("a", encoding="utf-8") as f:


                    f.write(note + "\n")


                print("  Сохранено в notes.txt.")


                input("Нажмите Enter...")


        elif up == "V":


            print("\n--- notes.txt ---")


            if nt_path.exists():


                print(nt_path.read_text(encoding="utf-8")[-1500:] or "(пусто)")


            else:


                print("(файл ещё не создан)")


            input("\nНажмите Enter...")


        elif act.isdigit():


            idx = int(act) - 1


            if 0 <= idx < len(bms):


                _np_wb.open(bms[idx].get("url", ""))








def p2p_messenger_ui():


    from pathlib import Path


    import json as _np_json


    import socket


    import subprocess


    import threading





    try:


        import winsound as _np_ws


    except Exception:


        _np_ws = None





    c = CFG["color"]


    stop_ev = threading.Event()


    friends_path = Path("p2p_friends.json")


    active_target = None





    def _load_friends():


        if not friends_path.exists():


            return []


        try:


            data = _np_json.loads(friends_path.read_text(encoding="utf-8"))


            return data if isinstance(data, list) else []


        except Exception:


            return []





    def _save_friends(items):


        friends_path.write_text(_np_json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")





    def _play_notify():


        try:


            if _np_ws is not None:


                None


                return


        except Exception:


            pass


        try:


            None


            sys.stdout.flush()


        except Exception:


            pass





    def _local_ips():


        ips = ["127.0.0.1"]


        try:


            host_name = socket.gethostname()


            for info in socket.getaddrinfo(host_name, None, socket.AF_INET):


                ip_val = info[4][0]


                if ip_val not in ips:


                    ips.append(ip_val)


        except Exception:


            pass


        return ips





    def _show_ports():


        print(f"\n  {c}Локальные IPv4:{RST} {', '.join(_local_ips())}")


        print(f"  {c}Слушающие TCP-порты:{RST}")


        if os.name == "nt":


            try:


                out = subprocess.check_output(


                    ["netstat", "-ano", "-p", "TCP"],


                    text=True,


                    encoding="oem",


                    errors="replace",


                )


                listening = [ln.strip() for ln in out.splitlines() if "LISTENING" in ln]


                if listening:


                    for ln in listening[:25]:


                        print(f"    {ln}")


                else:


                    print("    Активных LISTENING TCP-портов не найдено.")


            except Exception as ex:


                print(f"    Не удалось получить список портов: {ex}")


        else:


            print("    Используйте `ss -tulpn` или `lsof -iTCP -sTCP:LISTEN` в терминале.")





    def _resolve_friend(token):


        fr_list = _load_friends()


        if token.isdigit():


            idx = int(token) - 1


            if 0 <= idx < len(fr_list):


                return fr_list[idx]


        low = token.lower()


        for fr in fr_list:


            if str(fr.get("name", "")).lower() == low:


                return fr


        return None





    def _send_tcp(addr_str, msg_txt):


        if ":" not in addr_str:


            print("  Укажите адрес в формате <IP>:<PORT>.")


            return


        ip_str, pr_str = addr_str.rsplit(":", 1)


        if not pr_str.isdigit():


            print("  Порт должен быть числом.")


            return


        try:


            with socket.create_connection((ip_str.strip(), int(pr_str)), timeout=4) as cs:


                cs.sendall(msg_txt.encode("utf-8"))


            print("  Отправлено.")


        except Exception as ex:


            print(f"  \033[91m[!] Ошибка отправки: {ex}\033[0m")





    def _listen_loop(sock):


        sock.settimeout(0.5)


        while not stop_ev.is_set():


            try:


                conn, addr = sock.accept()


                with conn:


                    data = conn.recv(4096)


                    if data:


                        msg = data.decode("utf-8", errors="replace")


                        fr_list = _load_friends()


                        sender_label = f"{addr[0]}:{addr[1]}"


                        for fr in fr_list:


                            f_addr = str(fr.get("addr", ""))


                            if f_addr.startswith(addr[0] + ":"):


                                sender_label = f"{fr.get('name')} ({addr[0]}:{addr[1]})"


                                break


                        print(f"\n  {c}[P2P от {sender_label}]{RST} {msg}")


                        _play_notify()


            except TimeoutError:


                continue


            except Exception:


                break





    os.system("cls" if os.name == "nt" else "clear")


    print(f"{c}{b_line('top', 72)}\n{box_row('P2P MESSENGER (TCP EXPERIMENT) • NETPULSE', c)}\n{b_line('bot', 72)}{RST}")


    print(f"  {DIM}Работает в LAN, по прямому IP/порту или через активный туннель (без NAT-обхода).{RST}")


    print(f"  {c}Локальные IP:{RST} {', '.join(_local_ips())}")


    port_raw = input("Локальный порт для приёма [9009] > ").strip()


    listen_port = int(port_raw) if port_raw.isdigit() else 9009





    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)


    try:


        srv.bind(("0.0.0.0", listen_port))


        srv.listen(5)


    except Exception as ex:


        print(f"  \033[91m[!] Не удалось открыть порт {listen_port}: {ex}\033[0m")


        input("Нажмите Enter...")


        return





    t = threading.Thread(target=_listen_loop, args=(srv,), daemon=True)


    t.start()


    print(f"  Слушаем 0.0.0.0:{listen_port}.")


    print("  Команды: /add <имя> <IP>:<PORT> | /friends | /to <имя/№> | @<имя/№> <текст> | /ports | /quit")


    print("  Обычная отправка: <IP>:<PORT> <сообщение> (или просто <сообщение>, если выбран друг через /to)")





    try:


        while True:


            prompt_lbl = f"P2P [{active_target['name']}] > " if active_target else "P2P > "


            line = input(f"\n{prompt_lbl}").strip()


            if not line:


                continue


            low = line.lower()


            if low == "/quit":


                break


            if low == "/ports":


                _show_ports()


                continue


            if low == "/friends":


                fr_list = _load_friends()


                if not fr_list:


                    print("  Список друзей пуст. Добавьте: /add Вася 26.139.139.176:9009")


                else:


                    for idx_f, fr in enumerate(fr_list, 1):


                        mark = " *" if active_target and active_target.get("name") == fr.get("name") else ""


                        print(f"    {idx_f:02d}. {fr.get('name')} -> {fr.get('addr')}{mark}")


                continue


            if low.startswith("/add "):


                parts = line.split(" ", 2)


                if len(parts) < 3 or ":" not in parts[2]:


                    print("  Формат: /add <имя> <IP>:<PORT>")


                    continue


                fname = parts[1].strip()


                faddr = parts[2].strip()


                fr_list = _load_friends()


                fr_list = [x for x in fr_list if str(x.get("name", "")).lower() != fname.lower()]


                fr_list.append({"name": fname, "addr": faddr})


                _save_friends(fr_list)


                print(f"  Друг '{fname}' сохранён ({faddr}).")


                continue


            if low.startswith("/to "):


                arg = line[4:].strip()


                if arg.lower() in ("off", "none", "clear"):


                    active_target = None


                    print("  Активный друг сброшен.")


                    continue


                found_fr = _resolve_friend(arg)


                if found_fr:


                    active_target = found_fr


                    print(f"  Теперь пишем {found_fr['name']} ({found_fr['addr']}).")


                else:


                    print("  Друг не найден. Проверьте список через /friends.")


                continue


            if line.startswith("@"):


                rest = line[1:].strip()


                sp = rest.split(" ", 1)


                if len(sp) < 2:


                    print("  Формат: @<имя_или_номер> <сообщение>")


                    continue


                found_fr = _resolve_friend(sp[0].strip())


                if not found_fr:


                    print("  Друг не найден.")


                    continue


                _send_tcp(found_fr["addr"], sp[1])


                continue





            first_tok = line.split(" ", 1)[0]


            if ":" in first_tok and ("." in first_tok or first_tok.startswith("[")):


                parts = line.split(" ", 1)


                if len(parts) < 2:


                    print("  Пример: 26.139.139.176:9009 Привет!")


                    continue


                _send_tcp(parts[0], parts[1])


            elif active_target:


                _send_tcp(active_target["addr"], line)


            else:


                print("  Укажите <IP>:<PORT> <текст>, выберите друга через /to <имя/№> или используйте @<имя/№> <текст>.")


    finally:


        stop_ev.set()


        try:


            srv.close()


        except Exception:


            pass


# === NETPULSE V3.2 INSPECTOR & CODEC ===


def net_inspector_ui():


    import datetime


    import socket


    import ssl


    import time





    c = CFG["color"]


    while True:


        os.system("cls" if os.name == "nt" else "clear")


        print(f"{c}{b_line('top', 72)}\n{box_row('DNS / TLS / IP INSPECTOR • NETPULSE', c)}\n{b_line('bot', 72)}{RST}")


        target_host = input("\nДомен / SNI для проверки (или Enter для выхода) > ").strip()


        if not target_host:


            break





        print(f"\n  {c}[1] DNS (A / AAAA):{RST}")


        try:


            infos = socket.getaddrinfo(target_host, 443, type=socket.SOCK_STREAM)


            seen_ips = []


            for it in infos:


                ip_v = it[4][0]


                if ip_v not in seen_ips:


                    seen_ips.append(ip_v)


            if seen_ips:


                for ip_v in seen_ips:


                    print(f"    -> {ip_v}")


            else:


                print("    Записей не найдено.")


        except Exception as ex:


            print(f"    \033[91m[!] Ошибка DNS: {ex}\033[0m")





        print(f"\n  {c}[2] TLS-сертификат (SNI = {target_host}:443):{RST}")


        t0 = time.perf_counter()


        try:


            ctx = ssl.create_default_context()


            with socket.create_connection((target_host, 443), timeout=5) as raw_sock:


                with ctx.wrap_socket(raw_sock, server_hostname=target_host) as tls_sock:


                    ms = (time.perf_counter() - t0) * 1000


                    cert = tls_sock.getpeercert() or {}


                    subj = dict(x[0] for x in cert.get("subject", ()))


                    iss = dict(x[0] for x in cert.get("issuer", ()))


                    exp_raw = cert.get("notAfter", "")


                    exp_info = exp_raw


                    if exp_raw:


                        try:


                            dt_exp = datetime.datetime.strptime(exp_raw, "%b %d %H:%M:%S %Y %Z").replace(tzinfo=datetime.timezone.utc)


                            days_left = (dt_exp - datetime.datetime.now(datetime.timezone.utc)).days


                            exp_info = f"{exp_raw} (осталось {days_left} дн.)"


                        except Exception:


                            pass


                    print(f"    TLS: {tls_sock.version()} ({ms:.1f} ms)")


                    print(f"    CN: {subj.get('commonName', '-')} | Издатель: {iss.get('organizationName', iss.get('commonName', '-'))}")


                    print(f"    Истекает: {exp_info}")


        except Exception as ex:


            print(f"    \033[91m[!] Ошибка TLS: {ex}\033[0m")





        print(f"\n  {c}[3] Текущий внешний IP:{RST}")


        try:


            px = get_px()


            r = requests.get("https://api.ipify.org?format=json", proxies=px, timeout=6)


            if r.status_code == 200:


                ip_ext = r.json().get("ip", "")


                print(f"    Внешний IPv4: {ip_ext} (прокси: {'ДА' if px else 'НЕТ'})")


            else:


                print(f"    HTTP {r.status_code}")


        except Exception as ex:


            print(f"    Не удалось определить внешний IP: {ex}")





        input("\nНажмите Enter...")








def codec_gen_ui():


    import secrets


    import string


    import urllib.parse


    import uuid





    MORSE = {


        "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",


        "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",


        "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",


        "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",


        "Y": "-.--", "Z": "--..",


        "А": ".-", "Б": "-...", "В": ".--", "Г": "--.", "Д": "-..", "Е": ".",


        "Ё": ".", "Ж": "...-", "З": "--..", "И": "..", "Й": ".---", "К": "-.-",


        "Л": ".-..", "М": "--", "Н": "-.", "О": "---", "П": ".--.", "Р": ".-.",


        "С": "...", "Т": "-", "У": "..-", "Ф": "..-.", "Х": "....", "Ц": "-.-.",


        "Ч": "---.", "Ш": "----", "Щ": "--.-", "Ъ": ".--.-.", "Ы": "-.--",


        "Ь": "-..-", "Э": "..-..", "Ю": "..--", "Я": ".-.-",


        "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",


        "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",


        ".": ".-.-.-", ",": "--..--", "?": "..--..", "!": "-.-.--", "-": "-....-",


        "/": "-..-.", "@": ".--.-.", "(": "-.--.", ")": "-.--.-"


    }


    MORSE_REV = {v: k for k, v in MORSE.items()}





    def _b64_decode_smart(s: str) -> str:


        cleaned = "".join(s.split())


        if not cleaned:


            return ""


        # Поддержка URL-safe алфавита (- и _)


        std = cleaned.replace("-", "+").replace("_", "/")


        pad = (-len(std)) % 4


        if pad:


            std += "=" * pad


        raw = base64.b64decode(std, validate=False)


        txt_out = raw.decode("utf-8", errors="replace")


        bad_repl = txt_out.count("\ufffd")


        if raw and bad_repl > max(2, len(raw) // 4):


            return f"[HEX]: {raw.hex(' ')}"


        return txt_out





    def _caesar(s: str, shift: int) -> str:


        ru_l = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"


        ru_u = ru_l.upper()


        out_chars = []


        for ch in s:


            if "a" <= ch <= "z":


                out_chars.append(chr((ord(ch) - 97 + shift) % 26 + 97))


            elif "A" <= ch <= "Z":


                out_chars.append(chr((ord(ch) - 65 + shift) % 26 + 65))


            elif ch in ru_l:


                out_chars.append(ru_l[(ru_l.index(ch) + shift) % len(ru_l)])


            elif ch in ru_u:


                out_chars.append(ru_u[(ru_u.index(ch) + shift) % len(ru_u)])


            else:


                out_chars.append(ch)


        return "".join(out_chars)





    def _morse_enc(s: str) -> str:


        words = s.upper().split()


        enc_words = []


        for w in words:


            codes = [MORSE[ch] for ch in w if ch in MORSE]


            if codes:


                enc_words.append(" ".join(codes))


        return " / ".join(enc_words)





    def _morse_dec(s: str) -> str:


        parts = [p.strip() for p in s.strip().split("/")]


        words = []


        for p_w in parts:


            if not p_w:


                continue


            letters = [MORSE_REV.get(tok, "?") for tok in p_w.split()]


            words.append("".join(letters))


        return " ".join(words)





    c = CFG["color"]


    while True:


        os.system("cls" if os.name == "nt" else "clear")


        print(f"{c}{b_line('top', 72)}\n{box_row('CODEC, CIPHERS & GENERATOR • NETPULSE', c)}\n{b_line('bot', 72)}{RST}")


        print(f"  {c}1.{RST} Base64 encode / decode (вкл. URL-safe)")


        print(f"  {c}2.{RST} URL encode / decode")


        print(f"  {c}3.{RST} HEX encode / decode")


        print(f"  {c}4.{RST} Base32 encode / decode")


        print(f"  {c}5.{RST} ROT13")


        print(f"  {c}6.{RST} Шифр Цезаря (encode / decode)")


        print(f"  {c}7.{RST} Азбука Морзе (encode / decode)")


        print(f"  {c}8.{RST} Генератор пароля / токена")


        print(f"  {c}9.{RST} Генератор UUIDv4")


        print(f"  {c}0.{RST} Назад")


        ch = input("\n> ").strip()


        if not ch or ch == "0":


            break


        try:


            if ch == "1":


                mode = (input("Режим [e = encode, d = decode] > ").strip().lower() or "e")


                txt = input("Строка > ")


                if mode.startswith("d"):


                    res = _b64_decode_smart(txt)


                else:


                    res = base64.b64encode(txt.encode("utf-8")).decode("ascii")


                print(f"\n  Результат: {res}")


            elif ch == "2":


                mode = (input("Режим [e = encode, d = decode] > ").strip().lower() or "e")


                txt = input("Строка > ")


                res = urllib.parse.unquote(txt) if mode.startswith("d") else urllib.parse.quote(txt, safe="")


                print(f"\n  Результат: {res}")


            elif ch == "3":


                mode = (input("Режим [e = encode, d = decode] > ").strip().lower() or "e")


                txt = input("Строка > ")


                if mode.startswith("d"):


                    hx = "".join(txt.split())


                    if hx.lower().startswith("0x"):


                        hx = hx[2:]


                    res = bytes.fromhex(hx).decode("utf-8", errors="replace")


                else:


                    res = txt.encode("utf-8").hex(" ")


                print(f"\n  Результат: {res}")


            elif ch == "4":


                mode = (input("Режим [e = encode, d = decode] > ").strip().lower() or "e")


                txt = input("Строка > ")


                if mode.startswith("d"):


                    cl = "".join(txt.split()).upper()


                    cl += "=" * ((-len(cl)) % 8)


                    res = base64.b32decode(cl, casefold=True).decode("utf-8", errors="replace")


                else:


                    res = base64.b32encode(txt.encode("utf-8")).decode("ascii")


                print(f"\n  Результат: {res}")


            elif ch == "5":


                txt = input("Строка > ")


                res = _caesar(txt, 13)


                print(f"\n  Результат: {res}")


            elif ch == "6":


                mode = (input("Режим [e = encode, d = decode] > ").strip().lower() or "e")


                sh_raw = input("Сдвиг [3] > ").strip()


                shift = int(sh_raw) if sh_raw.lstrip("-").isdigit() else 3


                if mode.startswith("d"):


                    shift = -shift


                txt = input("Строка > ")


                print(f"\n  Результат: {_caesar(txt, shift)}")


            elif ch == "7":


                mode = (input("Режим [e = encode, d = decode] > ").strip().lower() or "e")


                txt = input("Строка > ")


                res = _morse_dec(txt) if mode.startswith("d") else _morse_enc(txt)


                print(f"\n  Результат: {res}")


            elif ch == "8":


                ln_raw = input("Длина [20] > ").strip()


                ln = int(ln_raw) if ln_raw.isdigit() and 4 <= int(ln_raw) <= 128 else 20


                alphabet = string.ascii_letters + string.digits + "!@#$%^&*-_"


                pw = "".join(secrets.choice(alphabet) for _ in range(ln))


                tok = secrets.token_urlsafe(18)


                print(f"\n  Пароль: {pw}")


                print(f"  Токен:  {tok}")


            elif ch == "9":


                print(f"\n  UUIDv4: {uuid.uuid4()}")


        except Exception as ex:


            print(f"  \033[91m[!] Ошибка: {ex}\033[0m")


        input("\nНажмите Enter...")








def _np_mod_yt_cookie_args():
    import os as _os_ck
    _c_cfg = ""
    try:
        _c_cfg = str(CFG.get("yt_cookie") or "").strip()
    except Exception:
        _c_cfg = ""
    if _c_cfg:
        if _c_cfg.lower().startswith("browser:"):
            _br = _c_cfg.split(":", 1)[1].strip()
            if _br:
                return ["--cookies-from-browser", _br]
        elif _os_ck.path.isfile(_c_cfg):
            return ["--cookies", _c_cfg]
    _candidates = [
        Path("cookies.txt"),
        Path("iwantacookie/cookies.txt"),
        Path("iwantacookie/www.youtube.com_cookies.txt"),
    ]
    _iw_dir = Path("iwantacookie")
    if _iw_dir.is_dir():
        _candidates.extend(sorted(_iw_dir.glob("*.txt")))
    for _cand in _candidates:
        try:
            if _cand.is_file() and _cand.stat().st_size > 0:
                return ["--cookies", str(_cand.resolve())]
        except Exception:
            pass
    return []


def _np_mod_fetch_yt_feed_items(feed_url: str, limit: int = 60):
    import json as _j_fd
    import shutil as _sh_fd
    import subprocess as _sp_fd
    _bin = _sh_fd.which("yt-dlp")
    if not _bin:
        return []
    cmd = [
        _bin, "--no-warnings", "--flat-playlist", "--dump-single-json",
        "--playlist-end", str(max(10, min(120, int(limit)))),
        *_np_mod_yt_cookie_args(),
        feed_url,
    ]
    res = _sp_fd.run(
        cmd, capture_output=True, text=True,
        encoding="utf-8", errors="replace", timeout=45
    )
    raw_out = (res.stdout or "").strip()
    if not raw_out:
        return []
    data = _j_fd.loads(raw_out)
    out = []
    seen = set()
    for ent in (data.get("entries") or []):
        if not isinstance(ent, dict):
            continue
        vid_id = str(ent.get("id") or "").strip()
        u = str(ent.get("url") or ent.get("webpage_url") or "").strip()
        if not u and vid_id:
            u = f"https://www.youtube.com/watch?v={vid_id}"
        elif u and not u.startswith(("http://", "https://")) and vid_id:
            u = f"https://www.youtube.com/watch?v={vid_id}"
        if not u or u in seen:
            continue
        seen.add(u)
        title = " ".join(str(ent.get("title") or vid_id or u).split()).strip()
        out.append((title, u))
    return out


def _np_mod_fetch_yt_sub_channels(limit: int = 120):
    import json as _j_scb
    import shutil as _sh_scb
    import subprocess as _sp_scb
    _bin = _sh_scb.which("yt-dlp")
    if not _bin:
        return []
    cmd = [
        _bin, "--no-warnings", "--flat-playlist", "--dump-single-json",
        "--playlist-end", str(max(20, min(200, int(limit)))),
        *_np_mod_yt_cookie_args(),
        "https://www.youtube.com/feed/subscriptions",
    ]
    res = _sp_scb.run(
        cmd, capture_output=True, text=True,
        encoding="utf-8", errors="replace", timeout=45
    )
    raw_out = (res.stdout or "").strip()
    if not raw_out:
        return []
    data = _j_scb.loads(raw_out)
    found = []
    seen = set()
    for ent in (data.get("entries") or []):
        if not isinstance(ent, dict):
            continue
        ch_url = str(ent.get("channel_url") or ent.get("uploader_url") or "").strip()
        ch_id = str(ent.get("channel_id") or "").strip()
        ch_name = " ".join(str(ent.get("channel") or ent.get("uploader") or "").split()).strip()
        if not ch_url and ch_id:
            ch_url = f"https://www.youtube.com/channel/{ch_id}"
        if not ch_url:
            continue
        norm_u = ch_url if ch_url.startswith(("http://", "https://")) else f"https://www.youtube.com/{ch_url.lstrip('/')}"
        norm_u = norm_u.rstrip("/")
        key_u = norm_u.lower()
        if key_u in seen:
            continue
        seen.add(key_u)
        label = ch_name or ch_id or norm_u.split("youtube.com/", 1)[-1]
        found.append((label, norm_u))
    return found


def _np_search_yt_channels(query: str, limit: int = 20):
    import json as _j_ych, shutil as _sh_ych, subprocess as _sp_ych
    _bin = _sh_ych.which("yt-dlp")
    if not _bin or not (query or "").strip():
        return []
    _c_fn = globals().get("_np_yt_cookie_args") or globals().get("_np_mod_yt_cookie_args")
    _c_a = _c_fn() if callable(_c_fn) else []
    _n = max(5, min(50, int(limit)))
    _cmd = [
        _bin, "--no-warnings", "--flat-playlist", "--dump-single-json",
        "--playlist-end", str(_n), *_c_a, f"ytsearch{_n}:{query.strip()} channel"
    ]
    try:
        _res = _sp_ych.run(_cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=45)
        if not (_res.stdout or "").strip():
            return []
        _data = _j_ych.loads(_res.stdout)
    except Exception:
        return []
    _out, _seen = [], set()
    for _ent in (_data.get("entries") or []):
        if not isinstance(_ent, dict):
            continue
        _url = str(_ent.get("channel_url") or _ent.get("uploader_url") or _ent.get("url") or "").strip()
        _cid = str(_ent.get("channel_id") or "").strip()
        _name = " ".join(str(_ent.get("channel") or _ent.get("uploader") or _ent.get("title") or "").split()).strip()
        if not _url and _cid:
            _url = f"https://www.youtube.com/channel/{_cid}"
        if not _url.startswith(("http://", "https://")):
            continue
        _norm = _url.rstrip("/")
        if _norm.lower() in _seen:
            continue
        _seen.add(_norm.lower())
        _out.append((_name or _cid or _norm, _norm))
    return _out

def _np_open_in_reader(target_url: str):
    import json as _j_op
    import shutil as _sh_op
    import subprocess as _sp_op
    _u = (target_url or "").strip()
    if not _u:
        return
    if "/watch" in _u or "youtu.be/" in _u:
        _play_u = f"{_u}/videos" if False else _u
        _fn_pl = globals().get("play_terminal_video")
        if callable(_fn_pl):
            try:
                _fn_pl(_play_u)
                return
            except Exception:
                pass
    _ch_u = _u if "/videos" in _u.lower() or "/shorts" in _u.lower() or "/streams" in _u.lower() else f"{_u.rstrip('/')}/videos"
    _bin = _sh_op.which("yt-dlp")
    if not _bin:
        print("  [!] yt-dlp не найден в PATH.")
        input("  Enter...")
        return
    print(f"  [*] Загружаю видео канала: {_ch_u} ...")
    try:
        _cmd = [
            _bin, "--no-warnings", "--flat-playlist", "--dump-single-json",
            "--playlist-end", "40",
            *_np_mod_yt_cookie_args(),
            _ch_u,
        ]
        _res = _sp_op.run(
            _cmd, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=45
        )
        _data = _j_op.loads((_res.stdout or "").strip() or "{}")
        if not isinstance(_data, dict):
            _data = {}
    except Exception as _e:
        print(f"  [!] Ошибка загрузки видео канала: {_e}")
        input("  Enter...")
        return
    _vids = []
    _seen = set()
    for _ent in (_data.get("entries") or []):
        if not isinstance(_ent, dict):
            continue
        _vid = str(_ent.get("id") or "").strip()
        _vu = str(_ent.get("url") or _ent.get("webpage_url") or "").strip()
        if not _vu and _vid:
            _vu = f"https://www.youtube.com/watch?v={_vid}"
        elif _vu and not _vu.startswith(("http://", "https://")) and _vid:
            _vu = f"https://www.youtube.com/watch?v={_vid}"
        if not _vu or _vu in _seen:
            continue
        _seen.add(_vu)
        _vt = " ".join(str(_ent.get("title") or _vid or _vu).split()).strip()
        _vids.append((_vt, _vu))
    if not _vids:
        print("  [!] Видео канала не найдены.")
        input("  Enter...")
        return
    while True:
        print(f"\n--- ВИДЕО КАНАЛА ({len(_vids)}) ---")
        for _idx, (_vt, _vu) in enumerate(_vids, 1):
            print(f"  [{_idx}] {_vt} — {_vu}")
        _ans = input("\nНомер видео для запуска или 0 назад: ").strip()
        if _ans == "0" or not _ans:
            break
        if _ans.isdigit() and 1 <= int(_ans) <= len(_vids):
            _idx_sel = int(_ans) - 1
            _chosen_t, _chosen_u = _vids[_idx_sel]
            _fn_pl = globals().get("play_terminal_video") or _np_mod_play_terminal_video
            if callable(_fn_pl):
                _fn_pl(_chosen_u, _chosen_t, _idx_sel + 1)
            else:
                print(f"  Выбрано: {_chosen_u}")
                input("  Enter...")


_np_yt_cookie_args = _np_mod_yt_cookie_args
_np_fetch_yt_feed_items = _np_mod_fetch_yt_feed_items
_np_fetch_yt_sub_channels = _np_mod_fetch_yt_sub_channels


def _np_mod_play_terminal_video(video_url: str, title: str = "", slot_idx: int = 1):
    import os as _os_v
    import re as _re_v
    import shutil as _sh_v
    import subprocess as _sp_v
    import sys as _sys_v
    import tempfile as _tmp_v
    import threading as _th_v
    import time as _t_v

    u = (video_url or "").strip()
    if not u:
        print("  [!] Пустая ссылка на видео.")
        input("  Enter...")
        return
    if not CFG.get("dev_mode", False):
        print("  \033[91m[!] Сначала активируй Dev Mode кодом 7937!\033[0m")
        input("  Enter...")
        return

    _ff = _sh_v.which("ffmpeg")
    _ffp = _sh_v.which("ffplay")
    if not _ffp and _ff:
        _cand_ffp = Path(_ff).with_name("ffplay.exe")
        if _cand_ffp.exists():
            _ffp = str(_cand_ffp)

    _target_pl = u
    _yt_tmp_file = ""
    _n_pl = max(0, int(slot_idx) - 1)

    def _np_draw_vid_prog(pct_val: float, stage_lbl: str):
        _clamped = max(0.0, min(100.0, float(pct_val)))
        _fill = int(round((_clamped / 100.0) * 28))
        _bar = "#" * _fill + "-" * max(0, 28 - _fill)
        _sys_v.stdout.write(f"\r  Прогресс: [{_bar}] {_clamped:5.1f}% | {stage_lbl:<36}")
        _sys_v.stdout.flush()

    if any(_d in u.lower() for _d in ("youtube.com", "youtu.be")):
        _yt_bin = _sh_v.which("yt-dlp")
        _yt_got = ""
        _tmp_dir = Path(_tmp_v.gettempdir()) / "netpulse_yt"
        _tmp_dir.mkdir(parents=True, exist_ok=True)
        _out_tpl = str(_tmp_dir / f"yt_ch_{_n_pl + 1}_%(id)s.%(ext)s")
        _vid_exts = {".mp4", ".mkv", ".webm", ".mov", ".avi", ".flv", ".m4v"}
        for _old_f in _tmp_dir.glob(f"yt_ch_{_n_pl + 1}_*"):
            try:
                if _old_f.is_file():
                    _old_f.unlink()
            except Exception:
                pass
        if _yt_bin:
            _np_draw_vid_prog(1.0, "1/3 Скачивание yt-dlp...")
            _np_max_dl_p = 1.0
            _fmts_list = (
                "bv*[height<=360][ext=mp4]+ba[ext=m4a]/bv*[height<=360]+ba/b[height<=360][ext=mp4]/b[height<=360]/bv*[height<=360]/worst",
                "bv*[height<=480][ext=mp4]+ba[ext=m4a]/bv*[height<=480]+ba/b[height<=480][ext=mp4]/b[height<=480]/bv*[height<=480]",
                "bv*[height<=720]+ba/b[height<=720]/bv*+ba/b",
                "bestvideo*+bestaudio/best",
            )
            for _f_idx, _fmt_dl in enumerate(_fmts_list):
                _base_p = _f_idx * 12.0
                try:
                    _cookie_fn = globals().get("_np_yt_cookie_args")
                    _c_args = _cookie_fn() if callable(_cookie_fn) else []
                    _dl_cmd = [
                        _yt_bin, "--no-warnings", "--newline", "--no-playlist", "--no-cache-dir",
                        "--no-part", "--concurrent-fragments", "8",
                        "-f", _fmt_dl,
                        "-o", _out_tpl,
                        *_c_args,
                        u,
                    ]
                    _proc_dl = _sp_v.Popen(
                        _dl_cmd,
                        stdout=_sp_v.PIPE,
                        stderr=_sp_v.STDOUT,
                        text=True,
                        encoding="utf-8",
                        errors="replace",
                    )
                    _t_start_dl = _t_v.monotonic()
                    _last_draw = 0.0
                    _raw_p = max(2.0, _base_p + 2.0)
                    _np_max_dl_p = max(_np_max_dl_p, _raw_p)
                    _cur_p = _np_max_dl_p
                    _np_draw_vid_prog(_cur_p, f"1/3 Загрузка (попытка {_f_idx + 1}/{len(_fmts_list)})")
                    if _proc_dl.stdout is not None:
                        _yt_tail_lines = []
                        for _raw_line in _proc_dl.stdout:
                            _cln = _raw_line.strip()
                            if _cln:
                                _yt_tail_lines.append(_cln)
                                if len(_yt_tail_lines) > 30:
                                    _yt_tail_lines.pop(0)
                            _m_pct = _re_v.search(r"\[download\]\s+(\d+(?:\.\d+)?)%", _raw_line)
                            if _m_pct:
                                _dl_frac = max(0.0, min(1.0, float(_m_pct.group(1)) / 100.0))
                                _raw_p = min(45.0, _base_p + 2.0 + _dl_frac * (43.0 - _base_p))
                                _np_max_dl_p = max(_np_max_dl_p, _raw_p)
                                _cur_p = _np_max_dl_p
                            else:
                                _el = _t_v.monotonic() - _t_start_dl
                                _raw_p = min(44.0, max(_cur_p, _base_p + 2.0 + min(12.0, _el * 1.5)))
                                _np_max_dl_p = max(_np_max_dl_p, _raw_p)
                                _cur_p = _np_max_dl_p
                            _now_d = _t_v.monotonic()
                            if _now_d - _last_draw >= 0.12:
                                _last_draw = _now_d
                                _np_draw_vid_prog(_cur_p, f"1/3 Загрузка видео ({_f_idx + 1}/{len(_fmts_list)})")
                    _proc_dl.wait()
                    _matches = sorted(
                        [
                            _f for _f in _tmp_dir.glob(f"yt_ch_{_n_pl + 1}_*")
                            if _f.is_file()
                            and "_aud." not in _f.name
                            and _f.suffix.lower() in _vid_exts
                            and not _f.name.endswith(".part")
                            and not _f.name.endswith(".ytdl")
                            and _f.stat().st_size > 0
                        ],
                        key=lambda _x: _x.stat().st_mtime,
                        reverse=True,
                    )
                    if _matches:
                        _yt_got = str(_matches[0])
                        _np_draw_vid_prog(45.0, "1/3 Видео загружено")
                        break
                except Exception as _dl_ex:
                    _last_dl_err = str(_dl_ex)
                    try:
                        if "_proc_dl" in locals() and _proc_dl.poll() is None:
                            _proc_dl.kill()
                    except Exception:
                        pass
            _sys_v.stdout.write("\n")
            _sys_v.stdout.flush()
        if _yt_got:
            _target_pl = _yt_got
            _yt_tmp_file = _yt_got
            print(f"  [+] Готов локальный файл: {_yt_got}")
        else:
            _dl_reason = locals().get("_last_dl_err") or ""
            print("  [!] Не удалось загрузить видеопоток через yt-dlp (антибот YouTube или недоступный поток).")
            _yt_logs = locals().get("_yt_tail_lines") or []
            _yt_err = [_x for _x in _yt_logs if "ERROR:" in _x or "WARNING:" in _x or "bot" in _x.lower() or "format" in _x.lower()]
            _yt_show = _yt_err[-6:] if _yt_err else _yt_logs[-6:]
            for _s in _yt_show:
                print(f"      {_s[:180]}")
            if _dl_reason:
                print(f"  [i] Детали: {_dl_reason[:220]}")
            input("  Нажмите Enter для возврата...")
            return

    if not _ff:
        print("  [!] ffmpeg не найден в PATH.")
        input("  Enter...")
        return

    _vol_def = max(0, min(100, int(CFG.get("music_vol", 60))))
    _lbl_show = f"{title} — {u}" if title else u
    print(f"  [*] Запуск [{_n_pl + 1}]: {_lbl_show}")

    _fps_raw = input("  FPS [1=12, 2=18, 3=24, 4=30 или число, Enter=30]: ").strip()
    _fps_map = {"1": 12, "2": 18, "3": 24, "4": 30}
    _fps_n = _fps_map.get(_fps_raw, int(_fps_raw) if _fps_raw.isdigit() and 1 <= int(_fps_raw) <= 120 else 30)

    _min_raw = input("  Длительность в мин [0/all=весь ролик, Enter=0/all]: ").strip().lower().replace(",", ".")
    _full_vid = _min_raw in ("", "0", "all", "full", "max", "всё", "все")
    if _full_vid:
        _max_f = None
    else:
        try:
            _mins_v = float(_min_raw)
            _max_f = max(1, int(round(_mins_v * 60.0 * _fps_n))) if _mins_v > 0 else None
        except Exception:
            _max_f = None

    _w_cur, _h_cur = _sh_v.get_terminal_size((180, 48))
    if _os_v.name == "nt":
        try:
            import ctypes
            _h_out = ctypes.windll.kernel32.GetStdHandle(-11)
            class _COORD(ctypes.Structure):
                _fields_ = [("X", ctypes.c_short), ("Y", ctypes.c_short)]
            class _SMALL_RECT(ctypes.Structure):
                _fields_ = [("Left", ctypes.c_short), ("Top", ctypes.c_short), ("Right", ctypes.c_short), ("Bottom", ctypes.c_short)]
            class _CSBI(ctypes.Structure):
                _fields_ = [
                    ("dwSize", _COORD),
                    ("dwCursorPosition", _COORD),
                    ("wAttributes", ctypes.c_ushort),
                    ("srWindow", _SMALL_RECT),
                    ("dwMaximumWindowSize", _COORD),
                ]
            _csbi = _CSBI()
            if ctypes.windll.kernel32.GetConsoleScreenBufferInfo(_h_out, ctypes.byref(_csbi)):
                _win_w = int(_csbi.srWindow.Right - _csbi.srWindow.Left + 1)
                _win_h = int(_csbi.srWindow.Bottom - _csbi.srWindow.Top + 1)
                _buf_w = int(_csbi.dwSize.X)
                _buf_h = int(_csbi.dwSize.Y)
                _w_cur = max(_w_cur, _win_w, min(_buf_w, 240))
                _h_cur = max(_h_cur, _win_h, _buf_h if _buf_h > 0 else _win_h)
        except Exception:
            pass

    _max_cols = max(60, min(240, _w_cur - 2))
    _max_rows = max(16, min(75, _h_cur - 5))
    _vis_w = _win_w if "_win_w" in locals() and _win_w > 0 else _w_cur
    _vis_h = _win_h if "_win_h" in locals() and _win_h > 0 else _h_cur
    try:
        _ts_full = _sh_v.get_terminal_size(fallback=(_vis_w, _vis_h))
        _ts_w = int(_ts_full.columns)
        _ts_h = int(_ts_full.lines)
        _full_w = min(_vis_w, _ts_w) if _ts_w > 0 else _vis_w
        _full_h = min(_vis_h, _ts_h) if _ts_h > 0 else _vis_h
    except Exception:
        _full_w, _full_h = _vis_w, _vis_h
    try:
        _ts_now = shutil.get_terminal_size(fallback=(_full_w, _full_h))
        _full_w, _full_h = max(_full_w, _ts_now.columns), max(_full_h, _ts_now.lines)
    except Exception:
        pass
    _fs_cols = max(60, min(_full_w, _vis_w) - 2 if "_vis_w" in locals() and _vis_w > 0 else max(60, _full_w - 2))
    _fs_rows = max(20, (min(_full_h, _vis_h) if "_vis_h" in locals() and _vis_h > 0 else _full_h) - 7)

    _sz_raw = input(f"  Размер [1=88x24, 2=124x34, 3=156x42, 4=MAX({_max_cols}x{_max_rows}), 5=FULL({_fs_cols}x{_fs_rows}), Enter=4]: ").strip() or "4"
    _sz_map = {
        "1": (88, 24),
        "2": (124, 34),
        "3": (156, 42),
        "4": (_max_cols, _max_rows),
        "5": (_fs_cols, _fs_rows),
    }
    _cols, _rows = _sz_map.get(_sz_raw, (_max_cols, _max_rows))
    _vol_raw = input(f"  Громкость 0-100 [0=без звука, Enter={_vol_def}]: ").strip()
    try:
        _vol = max(0, min(100, int(_vol_raw) if _vol_raw else _vol_def))
    except Exception:
        _vol = _vol_def
    _q_raw = input("  Качество [1=нормальное, 2=хорошее/блоки, 3=ультра, 4=ультра-ультра, Enter=1]: ").strip() or "1"
    _ultra2_q = (_q_raw == "4")
    _ultra_q = (_q_raw in ("3", "4"))
    _high_q = (_q_raw in ("2", "3", "4"))
    _ramp = " .\x27`^\",:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$" if _high_q else " .:-=+*#%@"

    _aud_proc = None
    _aud_wav = None
    _aud_src = _target_pl
    _has_audio = False
    _np_draw_vid_prog(48.0, "2/3 Проверка аудиодорожки...")
    if _vol > 0:
        try:
            _probe = _sp_v.run([_ff, "-i", _target_pl, "-hide_banner"], capture_output=True, text=True)
            _has_audio = "Audio:" in (_probe.stderr or "")
        except Exception:
            _has_audio = False
        if not _has_audio and str(_target_pl).lower().endswith(".mp4"):
            try:
                _yt_bin = _sh_v.which("yt-dlp")
                _base_stem = Path(_target_pl).stem
                _aud_cand_dir = Path(_target_pl).parent
                if _yt_bin and u:
                    _aud_out = str(_aud_cand_dir / f"{_base_stem}_aud.%(ext)s")
                    _cookie_fn = globals().get("_np_yt_cookie_args")
                    _c_args = _cookie_fn() if callable(_cookie_fn) else []
                    _sp_v.run(
                        [_yt_bin, "--no-warnings", "-f", "ba[ext=m4a]/ba/bestaudio", "-o", _aud_out, *_c_args, u],
                        capture_output=True, text=True,
                    )
                    _a_files = sorted(
                        [f for f in _aud_cand_dir.glob(f"{_base_stem}_aud.*") if f.is_file() and f.stat().st_size > 0],
                        key=lambda x: x.stat().st_mtime, reverse=True,
                    )
                    if _a_files:
                        _aud_src = str(_a_files[0])
                        _has_audio = True
            except Exception:
                pass

    _is_http = str(_target_pl).lower().startswith(("http://", "https://"))
    _w_even = max(2, int(_cols) - (int(_cols) % 2))
    _h_even = max(2, int(_rows) - (int(_rows) % 2))
    _cols = _w_even
    _rows = _h_even
    _scale_mult = 3 if _ultra2_q else (2 if _ultra_q else 1)
    _v_sub = 2 if _high_q else 1
    _dec_w = _w_even * _scale_mult
    _dec_h = _h_even * _scale_mult * _v_sub
    _cmd = [
        _ff, "-loglevel", "error", "-nostats",
        *(["-user_agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"] if _is_http else []),
        *(["-headers", "Referer: https://www.youtube.com/\r\n"] if _is_http else []),
        "-i", _target_pl,
        "-map", "0:v:0?",
        "-vf", (
            f"fps={max(1, int(_fps_n))},scale={_dec_w}:{_dec_h}:flags=lanczos"
            if (_sz_raw == "5" or _scale_mult > 1)
            else f"fps={max(1, int(_fps_n))},scale={_w_even}:{_h_even}:force_original_aspect_ratio=decrease:flags={('lanczos' if _high_q else 'fast_bilinear')},pad={_w_even}:{_h_even}:(ow-iw)/2:(oh-ih)/2:black"
        ),
        *(["-frames:v", str(int(_max_f))] if _max_f else []),
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
    ]
    _px_step = max(1, _dec_w * _dec_h * 3)
    _raw_buf = bytearray()
    _err_lines = []
    _proc = _sp_v.Popen(_cmd, stdout=_sp_v.PIPE, stderr=_sp_v.PIPE)

    def _drain_stdout():
        try:
            while True:
                _chunk = _proc.stdout.read(262144)
                if not _chunk:
                    break
                _raw_buf.extend(_chunk)
        except Exception:
            pass

    _t_out = _th_v.Thread(target=_drain_stdout, daemon=True)
    _t_out.start()
    _prog_frames = 0
    _last_draw = 0.0
    try:
        while True:
            _line = _proc.stderr.readline()
            if not _line:
                if _proc.poll() is not None:
                    break
                _t_v.sleep(0.05)
                continue
            _s = _line.decode("utf-8", errors="ignore").strip()
            if _s.startswith("frame="):
                try:
                    _prog_frames = int(_s.split("=", 1)[1].strip())
                except Exception:
                    pass
            elif _s and not _s.startswith(("fps=", "bitrate=", "total_size=", "out_time_us=", "out_time_ms=", "out_time=", "dup_frames=", "drop_frames=", "speed=", "progress=")):
                _err_lines.append(_s)
            _now = _t_v.perf_counter()
            if _now - _last_draw >= 0.12:
                _last_draw = _now
                _cur_f = max(_prog_frames, len(_raw_buf) // _px_step)
                _mb = len(_raw_buf) / (1024 * 1024)
                if _max_f and _max_f > 0:
                    _pct = min(100, int((_cur_f * 100) / _max_f))
                    _filled = min(24, (_pct * 24) // 100)
                    _bar = "#" * _filled + "-" * (24 - _filled)
                    _sys_v.stdout.write(f"\r  Декодирование: [{_bar}] {_pct:3d}% | {_cur_f}/{_max_f} кадров ({_mb:.1f} МБ)   ")
                else:
                    _spin = "|/-\\"[int(_now * 8) % 4]
                    _sys_v.stdout.write(f"\r  Декодирование {_spin}: {_cur_f} кадров ({_mb:.1f} МБ)   ")
                _sys_v.stdout.flush()
    finally:
        _proc.wait()
        _t_out.join(timeout=2)
        _sys_v.stdout.write("\n")
        _sys_v.stdout.flush()

    _raw = bytes(_raw_buf)
    _px = _dec_w * _dec_h * 3
    _frames = []
    _tot_raw_f = max(1, (len(_raw) - _px + 1 + _px - 1) // _px) if len(_raw) >= _px else 0
    _b_last = 0.0
    _row_cache = {}
    _prev_ch = None
    _ramp_len = len(_ramp)
    _row_bytes = _dec_w * 3
    _half_h = (_rows // 2) if _high_q else 0
    _f_stride = 1
    if _tot_raw_f > 3600:
        _f_stride = 3
    elif _tot_raw_f > 1800:
        _f_stride = 2
    _lum_sym = [_ramp[min(_ramp_len - 1, (_l * _ramp_len) // 256)] for _l in range(256)]
    _step_bytes = _px * _f_stride
    _eff_tot_f = max(1, (len(_raw) - _px + _step_bytes) // _step_bytes) if len(_raw) >= _px else 0
    if _eff_tot_f > 0:
        _tot_raw_f = _eff_tot_f

    for _idx_f, _off in enumerate(range(0, len(_raw) - _px + 1, _step_bytes), 1):
        _ch = _raw[_off:_off + _px]
        if _prev_ch is not None and _ch == _prev_ch and _frames:
            _frames.append(_frames[-1])
        else:
            _rlines = []
            if _high_q and _half_h > 0:
                for _hr in range(_half_h):
                    _top_off = (_hr * 2 * _scale_mult) * _row_bytes
                    _bot_off = (_hr * 2 * _scale_mult + _scale_mult) * _row_bytes
                    _pair_raw = bytes(_ch[_top_off:_top_off + _row_bytes] + _ch[_bot_off:_bot_off + _row_bytes])
                    _cached_row = _row_cache.get(_pair_raw)
                    if _cached_row is not None:
                        _rlines.append(_cached_row)
                        continue
                    _row_s = []
                    for _c in range(_cols):
                        if _scale_mult == 3:
                            _i9 = _c * 9
                            _tr = (_pair_raw[_i9] + _pair_raw[_i9 + 3] + _pair_raw[_i9 + 6]) // 3
                            _tg = (_pair_raw[_i9 + 1] + _pair_raw[_i9 + 4] + _pair_raw[_i9 + 7]) // 3
                            _tb = (_pair_raw[_i9 + 2] + _pair_raw[_i9 + 5] + _pair_raw[_i9 + 8]) // 3
                            _bi9 = _row_bytes + _i9
                            _br = (_pair_raw[_bi9] + _pair_raw[_bi9 + 3] + _pair_raw[_bi9 + 6]) // 3
                            _bg = (_pair_raw[_bi9 + 1] + _pair_raw[_bi9 + 4] + _pair_raw[_bi9 + 7]) // 3
                            _bb = (_pair_raw[_bi9 + 2] + _pair_raw[_bi9 + 5] + _pair_raw[_bi9 + 8]) // 3
                        elif _scale_mult == 2:
                            _i6 = _c * 6
                            _tr = (_pair_raw[_i6] + _pair_raw[_i6 + 3]) >> 1
                            _tg = (_pair_raw[_i6 + 1] + _pair_raw[_i6 + 4]) >> 1
                            _tb = (_pair_raw[_i6 + 2] + _pair_raw[_i6 + 5]) >> 1
                            _bi6 = _row_bytes + _i6
                            _br = (_pair_raw[_bi6] + _pair_raw[_bi6 + 3]) >> 1
                            _bg = (_pair_raw[_bi6 + 1] + _pair_raw[_bi6 + 4]) >> 1
                            _bb = (_pair_raw[_bi6 + 2] + _pair_raw[_bi6 + 5]) >> 1
                        else:
                            _i3 = _c * 3
                            _tr, _tg, _tb = _pair_raw[_i3], _pair_raw[_i3 + 1], _pair_raw[_i3 + 2]
                            _bi3 = _row_bytes + _i3
                            _br, _bg, _bb = _pair_raw[_bi3], _pair_raw[_bi3 + 1], _pair_raw[_bi3 + 2]
                        _row_s.append(f"\033[38;2;{_tr};{_tg};{_tb};48;2;{_br};{_bg};{_bb}m▀")
                    _row_s.append("\033[0m")
                    _built_row = "".join(_row_s)
                    if len(_row_cache) < 25000:
                        _row_cache[_pair_raw] = _built_row
                    _rlines.append(_built_row)
            else:
                for _r in range(_rows):
                    _ro = _r * _row_bytes
                    _row_s = []
                    for _c in range(_cols):
                        _po = _ro + _c * 3
                        _pr_v, _pg_v, _pb_v = _ch[_po], _ch[_po + 1], _ch[_po + 2]
                        _lum = (_pr_v * 77 + _pg_v * 150 + _pb_v * 29) >> 8
                        _row_s.append(f"\033[38;2;{_pr_v};{_pg_v};{_pb_v}m{_lum_sym[_lum]}")
                    _row_s.append("\033[0m")
                    _rlines.append("".join(_row_s))
            _frames.append(_rlines)
            _prev_ch = _ch
        _b_now = _t_v.perf_counter()
        if _b_now - _b_last >= 0.12 or _idx_f == _tot_raw_f:
            _b_last = _b_now
            _bpct = min(100, int((_idx_f * 100) / max(1, _tot_raw_f)))
            _bbar = "#" * min(24, (_bpct * 24) // 100) + "-" * (24 - min(24, (_bpct * 24) // 100))
            _tot_pct = 60.0 + (_bpct / 100.0) * 40.0
            _tot_bar = "#" * int(round((_tot_pct / 100.0) * 28)) + "-" * max(0, 28 - int(round((_tot_pct / 100.0) * 28)))
            _sys_v.stdout.write(f"\r  Общий прогресс: [{_tot_bar}] {_tot_pct:5.1f}% | Кадры [{_bbar}] {_bpct:3d}% ({_idx_f}/{_tot_raw_f})   ")
            _sys_v.stdout.flush()

    if _tot_raw_f > 0:
        _sys_v.stdout.write("\n")
        _sys_v.stdout.flush()

    if not _frames:
        print("  [!] Не удалось декодировать кадры видео.")
        if _err_lines:
            print("  Детали ffmpeg:", " | ".join(_err_lines[-3:]))
        input("  Enter...")
        return

    _p_dur = len(_frames) / max(1, _fps_n)
    _p_aud = f"AUDIO ON ({_vol}%)" if (_vol > 0 and _has_audio) else "AUDIO OFF"
    _sys_v.stdout.write("\033[2J\033[H")
    _sys_v.stdout.write(
        f"=== ПРЕВЬЮ РОЛИКА [#{_n_pl + 1}] ===\n"
        f"Источник: {_lbl_show[:72]}\n"
        f"Кадров: {len(_frames)} (~{_p_dur:.1f}s @ {_fps_n}fps) | Сетка: {_cols}x{_rows} | {_p_aud}\n"
        f"[Enter] — смотреть  |  [S/Q] — отмена: "
    )
    _sys_v.stdout.write("\n".join(_frames[0]) + "\n\033[J")
    _sys_v.stdout.flush()
    _p_ans = input().strip().lower()
    if _p_ans in ("s", "q", "x", "esc", "cancel", "skip"):
        return

    if _vol > 0 and _has_audio and _ffp:
        try:
            _aud_proc = _sp_v.Popen(
                [_ffp, "-nodisp", "-autoexit", "-loglevel", "quiet", "-volume", str(_vol), _aud_src],
                stdout=_sp_v.DEVNULL,
                stderr=_sp_v.DEVNULL,
            )
        except Exception:
            _aud_proc = None
    elif _vol > 0 and _has_audio and _os_v.name == "nt":
        try:
            import winsound
            _fd, _wav_p = _tmp_v.mkstemp(prefix="np_aud_", suffix=".wav")
            _os_v.close(_fd)
            _gain = max(0.0, min(2.0, _vol / 50.0))
            _conv = _sp_v.run(
                [_ff, "-y", "-loglevel", "quiet", "-i", _aud_src, "-af", f"volume={_gain:.2f}", "-ac", "1", "-ar", "22050", _wav_p],
                capture_output=True, timeout=30,
            )
            if _conv.returncode == 0 and Path(_wav_p).exists() and Path(_wav_p).stat().st_size > 44:
                _aud_wav = _wav_p
                winsound.PlaySound(_aud_wav, winsound.SND_ASYNC | winsound.SND_FILENAME)
        except Exception:
            _aud_wav = None

    try:
        import msvcrt as _msvc_v
    except Exception:
        _msvc_v = None

    def _poll_key_v():
        if _msvc_v is not None:
            try:
                if _msvc_v.kbhit():
                    _ch_k = _msvc_v.getwch()
                    if _ch_k in ("\x00", "\xe0") and _msvc_v.kbhit():
                        _ext_k = _msvc_v.getwch()
                        return f"EXT:{_ext_k}"
                    return _ch_k
            except Exception:
                return None
        return None

    _paused_v = False
    _restart_v = False
    _stop_all_v = False
    _cur_fps_n = max(1, int(_fps_n))

    while True:
        _frame_dt = 1.0 / max(1, _cur_fps_n)
        _restart_v = False
        _stop_all_v = False
        _paused_v = False
        try:
            for _fi, _fr in enumerate(_frames):
                while True:
                    _k_in = _poll_key_v()
                    if _k_in is not None:
                        _kl = _k_in.lower()
                        if _kl in ("q", "\x1b"):
                            _stop_all_v = True
                            break
                        if _kl == "r":
                            _restart_v = True
                            break
                        if _kl in (" ", "p"):
                            _paused_v = not _paused_v
                            if _paused_v:
                                if _os_v.name == "nt":
                                    try:
                                        import winsound
                                        winsound.PlaySound(None, winsound.SND_PURGE)
                                    except Exception:
                                        pass
                                if _aud_proc is not None and _aud_proc.poll() is None:
                                    try:
                                        if _os_v.name == "nt" and getattr(_aud_proc, "pid", None):
                                            _sp_v.run(
                                                ["taskkill", "/F", "/T", "/PID", str(_aud_proc.pid)],
                                                stdout=_sp_v.DEVNULL,
                                                stderr=_sp_v.DEVNULL,
                                                timeout=2,
                                            )
                                        if _aud_proc.poll() is None:
                                            _aud_proc.terminate()
                                            _aud_proc.wait(timeout=0.8)
                                    except Exception:
                                        pass
                                _aud_proc = None
                                _sys_v.stdout.write(
                                    f"\r\033[2K[ПАУЗА] Кадр {_fi + 1}/{len(_frames)} ({_cur_fps_n} FPS) | "
                                    f"[Space/P] Продолжить  [R] Сначала  [M] Меню  [Q] Выход"
                                )
                                _sys_v.stdout.flush()
                            else:
                                _sys_v.stdout.write("\r\033[2K")
                                _pos_sec = max(0.0, _fi / max(1, _cur_fps_n))
                                if _vol > 0 and _has_audio and _ffp:
                                    try:
                                        _aud_proc = _sp_v.Popen(
                                            [
                                                _ffp, "-nodisp", "-autoexit", "-loglevel", "quiet",
                                                "-ss", f"{_pos_sec:.2f}",
                                                "-volume", str(_vol), _aud_src,
                                            ],
                                            stdout=_sp_v.DEVNULL,
                                            stderr=_sp_v.DEVNULL,
                                        )
                                    except Exception:
                                        _aud_proc = None
                                elif _os_v.name == "nt" and _aud_wav and _vol > 0:
                                    try:
                                        import winsound
                                        winsound.PlaySound(_aud_wav, winsound.SND_ASYNC | winsound.SND_FILENAME)
                                    except Exception:
                                        pass
                                _sys_v.stdout.flush()
                        elif _kl == "m":
                            _sys_v.stdout.write(
                                f"\n=== МЕНЮ ВО ВРЕМЯ ПРОСМОТРА (кадр {_fi + 1}/{len(_frames)}, {_cur_fps_n} FPS) ===\n"
                                f"  [Enter / C] Продолжить воспроизведение\n"
                                f"  [Space / P] Пауза / Продолжить\n"
                                f"  [R] Начать ролик сначала\n"
                                f"  [F] Сменить FPS\n"
                                f"  [Q] Завершить просмотр и открыть меню после видео\n"
                                f"Выбор > "
                            )
                            _sys_v.stdout.flush()
                            _m_ans = input().strip().lower()
                            if _m_ans in ("q", "exit", "выход"):
                                _stop_all_v = True
                                break
                            if _m_ans in ("r", "restart"):
                                _restart_v = True
                                break
                            if _m_ans in ("f", "fps"):
                                _nf_raw = input(f"Новый FPS [текущий {_cur_fps_n}]: ").strip()
                                if _nf_raw.isdigit() and 1 <= int(_nf_raw) <= 120:
                                    _cur_fps_n = int(_nf_raw)
                                    _frame_dt = 1.0 / max(1, _cur_fps_n)
                            _paused_v = False
                    if not _paused_v:
                        break
                    _t_v.sleep(0.05)

                if _stop_all_v or _restart_v:
                    break

                _t0 = _t_v.perf_counter()
                _hud = f"\033[0m\r\033[2K[{_fi + 1}/{len(_frames)} | {_cur_fps_n}fps | P:пауза M:меню Q:выход]"
                _sys_v.stdout.write("\033[H" + "\n".join(_fr) + "\033[J" + _hud)
                _sys_v.stdout.flush()
                _slp = _frame_dt - (_t_v.perf_counter() - _t0)
                if _slp > 0:
                    _t_v.sleep(_slp)
        except KeyboardInterrupt:
            _stop_all_v = True

        if _stop_all_v:
            break
        if _restart_v:
            continue

        _sys_v.stdout.write(
            f"\n=== МЕНЮ ПОСЛЕ ВИДЕО ===\n"
            f"  Ролик: {_lbl_show[:68]} ({len(_frames)} кадров @ {_cur_fps_n} FPS)\n"
            f"  [1 / Enter] Пересмотреть ещё раз\n"
            f"  [2] Сменить FPS и пересмотреть\n"
            f"  [3 / Q / 0] Вернуться к списку / меню\n"
            f"Выбор > "
        )
        _sys_v.stdout.flush()
        _post_ans = input().strip().lower()
        if _post_ans in ("", "1", "replay", "again", "повтор"):
            continue
        if _post_ans in ("2", "fps"):
            _pf_raw = input(f"Новый FPS [текущий {_cur_fps_n}]: ").strip()
            if _pf_raw.isdigit() and 1 <= int(_pf_raw) <= 120:
                _cur_fps_n = int(_pf_raw)
            continue
        break

    if _aud_proc is not None and _aud_proc.poll() is None:
        try:
            _aud_proc.terminate()
        except Exception:
            pass
    if _os_v.name == "nt":
        try:
            import winsound
            winsound.PlaySound(None, winsound.SND_PURGE)
        except Exception:
            pass
    if _aud_wav and Path(_aud_wav).exists():
        try:
            Path(_wav_p).unlink()
        except Exception:
            pass
    if _yt_tmp_file and Path(_yt_tmp_file).exists():
        try:
            Path(_yt_tmp_file).unlink()
        except Exception:
            pass

play_terminal_video = _np_mod_play_terminal_video
globals()["play_terminal_video"] = _np_mod_play_terminal_video


def _np_mod_check_and_install_deps(interactive_install: bool = True):
    import importlib.util as _ilu
    import shutil as _sh_dp
    import subprocess as _sp_dp
    import sys as _sys_dp

    yt_dlp_path = _sh_dp.which("yt-dlp")
    ffmpeg_path = _sh_dp.which("ffmpeg")
    pil_spec = _ilu.find_spec("PIL")

    print("\n=== ПРОВЕРКА ЗАВИСИМОСТЕЙ ПЛЕЕРА / YOUTUBE ===")
    print(f"  yt-dlp : {'[OK] ' + yt_dlp_path if yt_dlp_path else '[!] Не найден'}")
    print(f"  ffmpeg : {'[OK] ' + ffmpeg_path if ffmpeg_path else '[!] Не найден'}")
    print(f"  Pillow : {'[OK] установлен (PIL)' if pil_spec else '[!] Не установлен'}")

    missing_pip = []
    if not pil_spec:
        missing_pip.append("Pillow")
    if not yt_dlp_path:
        missing_pip.append("yt-dlp")

    need_ffmpeg = not bool(ffmpeg_path)

    if not missing_pip and not need_ffmpeg:
        print("  [+] Все базовые зависимости уже на месте.")
        return True

    if not interactive_install:
        return False

    ans = input("\nУстановить недостающие зависимости сейчас? [y/N]: ").strip().lower()
    if ans not in ("y", "yes", "д", "да"):
        print("  [*] Установка отменена.")
        return False

    if missing_pip:
        print(f"  [*] Ставлю через pip: {', '.join(missing_pip)} ...")
        try:
            _sp_dp.run(
                [_sys_dp.executable, "-m", "pip", "install", "-U", *missing_pip],
                check=False,
            )
        except Exception as _e_pip:
            print(f"  [!] Ошибка pip: {_e_pip}")

    if need_ffmpeg:
        winget_path = _sh_dp.which("winget")
        if winget_path:
            print("  [*] Пробую установить ffmpeg через winget...")
            try:
                _sp_dp.run(
                    [winget_path, "install", "--id", "Gyan.FFmpeg", "-e", "--accept-source-agreements", "--accept-package-agreements"],
                    check=False,
                )
            except Exception as _e_wg:
                print(f"  [!] Ошибка winget: {_e_wg}")
        else:
            print("  [!] winget не найден. Установи ffmpeg вручную и добавь его в PATH.")

    print("\n--- Повторная проверка ---")
    print(f"  yt-dlp : {_sh_dp.which('yt-dlp') or 'всё ещё не в PATH (может потребоваться перезапуск терминала)'}")
    print(f"  ffmpeg : {_sh_dp.which('ffmpeg') or 'всё ещё не в PATH (может потребоваться перезапуск терминала)'}")
    print(f"  Pillow : {'установлен' if _ilu.find_spec('PIL') else 'не найден'}")
    return True

def _np_norm_yt_channel(raw_val: str, tab: str = "videos"):
    import re as _re_nc
    from urllib.parse import urlparse as _up_nc

    s = (raw_val or "").strip().strip('"').strip("'")
    if not s:
        return ""
    tab_clean = (tab or "videos").strip().lstrip("/").lower()
    if tab_clean not in ("videos", "shorts", "playlists", "streams", "featured"):
        tab_clean = "videos"

    if s.startswith("@"):
        handle = s.split("/", 1)[0].split("?", 1)[0].strip()
        if _re_nc.fullmatch(r"@[A-Za-z0-9._-]{1,64}", handle):
            return f"https://www.youtube.com/{handle}/{tab_clean}"
        return ""

    if "youtube.com/" in s or "youtu.be/" in s or s.startswith(("http://", "https://")):
        if not s.startswith(("http://", "https://")):
            s = "https://" + s
        pr = _up_nc(s)
        host = (pr.netloc or "").lower()
        if "youtube.com" not in host:
            return ""
        parts = [x for x in (pr.path or "").split("/") if x]
        if not parts:
            return ""
        if parts[0].startswith("@") or parts[0] in ("channel", "c", "user"):
            if parts[0] == "channel" and len(parts) < 2:
                return ""
            base_parts = parts[:2] if parts[0] in ("channel", "c", "user") else [parts[0]]
            return "https://www.youtube.com/" + "/".join(base_parts) + f"/{tab_clean}"
        return ""

    if _re_nc.fullmatch(r"UC[A-Za-z0-9_-]{20,}", s):
        return f"https://www.youtube.com/channel/{s}/{tab_clean}"

    return ""

def multitool_hub_ui():


    c = CFG["color"]
    _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(CFG.get("color", "\033[96m")) if "_get_visual_colors" in globals() else (CFG["color"], CFG["color"], CFG["color"], "auto")



    while True:


        os.system("cls" if os.name == "nt" else "clear")


        print(f"{c}{b_line('top', 72)}\n{box_row('NETPULSE • ИНТЕРНЕТ-МУЛЬТИТУЛ (ЭКСПЕРИМЕНТЫ)', c)}\n{b_line('bot', 72)}{RST}")


        print(f"  {c}1.{RST} VLC-конус медиаплеер")


        print(f"  {c}2.{RST} Консольный поисковый браузер (Google / Яндекс)")


        print(f"  {c}3.{RST} P2P друзья и мессенджер (эксперимент)")


        print(f"  {c}4.{RST} Свои запросы поиска (серверы / музыка)")


        print(f"  {c}5.{RST} Скачать музыку по запросу в music/")


        print(f"  {c}6.{RST} Закладки и заметки (bookmarks.json / notes.txt)")


        print(f"  {c}7.{RST} Чекер домена / SNI и портов")


        print(f"  {c}8.{RST} Прямой TCP P2P-мессенджер (LAN / туннель)")


        print(f"  {c}9.{RST} YouTube (подписки, каналы, рекомендации и cookies)")


        print(f"  {c}10.{RST} DNS / TLS / IP инспектор")


        print(f"  {c}11.{RST} Конвертер (Base64/URL) и генератор паролей/UUID")

        print(f"  {c}12.{RST} Видеоплеер по ссылке / файлу (меню)")


        print(f"  {c}0.{RST} Назад")


        sel = input("\n> ").strip()


        if sel == "0" or not sel:


            break


        elif sel == "1":


            vlc_cone_player_ui()


        elif sel == "2":


            text_search_browser_ui()


        elif sel == "3":


            p2p_hub_ui()


        elif sel == "4":


            set_custom_queries_ui()


        elif sel == "5":


            download_music_by_query(CFG.get("custom_music_query", ""))


            input("\nНажмите Enter...")


        elif sel == "9":
            while True:
                print("\n=== YOUTUBE ХАБ ===")
                print("  1. Подписки — видео (ytsub)")
                print("  2. Подписки — каналы (ytsubc)")
                print("  3. Рекомендации / главная (ytrec)")
                print("  4. Поиск каналов (ytc)")
                print("  5. Настроить cookies аккаунта (ytcookie)")
                print("  6. Открыть читалку")
                print("  7. Проверить / установить зависимости")
                print("  8. Поиск видео на YouTube")
                print("  0. Назад")
                _yt_ch = input("\nYouTube > ").strip()
                if _yt_ch == "0" or not _yt_ch:
                    break
                elif _yt_ch == "1":
                    _items = _np_fetch_yt_feed_items("https://www.youtube.com/feed/subscriptions", limit=60)
                    if not _items:
                        print("  [!] Лента подписок пуста или требует cookies.")
                        input("  Enter...")
                        continue
                    print(f"\n--- ПОДПИСКИ: ВИДЕО ({len(_items)}) ---")
                    for _i, (_t, _u) in enumerate(_items, 1):
                        print(f"  [{_i}] {_t} — {_u}")
                    _pick = input("\nНомер видео (или Enter): ").strip()
                    if _pick.isdigit() and 1 <= int(_pick) <= len(_items):
                        _np_open_in_reader(_items[int(_pick) - 1][1])
                elif _yt_ch == "2":
                    _chs = _np_fetch_yt_sub_channels(limit=150)
                    if not _chs:
                        print("  [!] Каналы подписок не найдены или требуют cookies.")
                        input("  Enter...")
                        continue
                    print(f"\n--- ПОДПИСКИ: КАНАЛЫ ({len(_chs)}) ---")
                    for _i, (_t, _u) in enumerate(_chs, 1):
                        print(f"  [{_i}] {_t} — {_u}")
                    print("  Подсказка: введи номер (например 1) для видео или 1s (или 1/shorts) для шортсов.")
                    _pick = input("\nНомер канала (или Enter): ").strip()
                    if _pick:
                        _m = re.fullmatch(r"(\d+)\s*(?:s|/shorts)?", _pick, flags=re.I)
                        _want_shorts = bool(re.search(r"(?:s|/shorts)\s*$", _pick, flags=re.I))
                        if _m:
                            _idx = int(_m.group(1))
                            if 1 <= _idx <= len(_chs):
                                _ch_url = _chs[_idx - 1][1]
                                if _want_shorts:
                                    _sh_url = _np_norm_yt_channel(_ch_url, tab="shorts")
                                    _np_open_in_reader(_sh_url or (_ch_url.rstrip("/") + "/shorts"))
                                else:
                                    _np_open_in_reader(_ch_url)
                elif _yt_ch == "8":
                    _vq = input("Запрос для поиска видео на YouTube: ").strip()
                    if _vq:
                        import json as _j_vs, shutil as _sh_vs, subprocess as _sp_vs
                        _yt_b = _sh_vs.which("yt-dlp")
                        _v_items = []
                        if _yt_b:
                            try:
                                _c_fn = globals().get("_np_yt_cookie_args")
                                _c_a = _c_fn() if callable(_c_fn) else []
                                _cmd_vs = [
                                    _yt_b, "--no-warnings", "--flat-playlist", "--dump-single-json",
                                    "--playlist-end", "25", *_c_a, f"ytsearch25:{_vq}"
                                ]
                                _r_vs = _sp_vs.run(_cmd_vs, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=45)
                                if _r_vs.stdout:
                                    _d_vs = _j_vs.loads(_r_vs.stdout)
                                    for _ent in (_d_vs.get("entries") or []):
                                        if not isinstance(_ent, dict):
                                            continue
                                        _vid = str(_ent.get("id") or "").strip()
                                        _vurl = str(_ent.get("webpage_url") or _ent.get("url") or "").strip()
                                        if _vid and not _vurl.startswith(("http://", "https://")):
                                            _vurl = f"https://www.youtube.com/watch?v={_vid}"
                                        _vtitle = " ".join(str(_ent.get("title") or _vid or _vurl).split()).strip()
                                        if _vurl.startswith(("http://", "https://")):
                                            _v_items.append((_vtitle, _vurl))
                            except Exception as _vs_ex:
                                print(f"  [!] Ошибка поиска видео: {_vs_ex}")
                        if not _v_items:
                            print("  [!] Видео не найдены.")
                            input("  Enter...")
                            continue
                        print(f"\n--- ВИДЕО: {_vq} ({len(_v_items)}) ---")
                        for _i, (_t, _u) in enumerate(_v_items, 1):
                            print(f"  [{_i}] {_t} — {_u}")
                        _pick = input("\nНомер видео для запуска в плеере (или Enter): ").strip()
                        if _pick.isdigit() and 1 <= int(_pick) <= len(_v_items):
                            _vt, _vu = _v_items[int(_pick) - 1]
                            _fn_pl = globals().get("play_terminal_video") or globals().get("_np_mod_play_terminal_video")
                            if callable(_fn_pl):
                                _fn_pl(_vu, _vt, int(_pick))

                elif _yt_ch == "3":
                    _items = _np_fetch_yt_feed_items("https://www.youtube.com/", limit=60)
                    if not _items:
                        print("  [!] Рекомендации пусты или требуют cookies.")
                        input("  Enter...")
                        continue
                    print(f"\n--- РЕКОМЕНДАЦИИ ({len(_items)}) ---")
                    for _i, (_t, _u) in enumerate(_items, 1):
                        print(f"  [{_i}] {_t} — {_u}")
                    _pick = input("\nНомер видео (или Enter): ").strip()
                    if _pick.isdigit() and 1 <= int(_pick) <= len(_items):
                        _np_open_in_reader(_items[int(_pick) - 1][1])
                elif _yt_ch == "4":
                    _yt_q = input("Запрос для поиска канала: ").strip()
                    if _yt_q:
                        _found = _np_search_yt_channels(_yt_q, limit=20)
                        if not _found:
                            print("  [!] Каналы не найдены.")
                            input("  Enter...")
                            continue
                        print(f"\n--- КАНАЛЫ: {_yt_q} ({len(_found)}) ---")
                        for _i, (_t, _u) in enumerate(_found, 1):
                            print(f"  [{_i}] {_t} — {_u}")
                        _pick = input("\nНомер канала (или Enter): ").strip()
                        if _pick.isdigit() and 1 <= int(_pick) <= len(_found):
                            _np_open_in_reader(_found[int(_pick) - 1][1])
                elif _yt_ch == "5":
                    _cur = str(CFG.get("yt_cookie") or "")
                    print(f"  Текущий источник cookies: {_cur or ('./cookies.txt' if Path('cookies.txt').is_file() else 'не задан')}")
                    _ck_in = input("Путь к cookies.txt, browser:chrome или clear (Enter = оставить): ").strip().strip('"').strip("'")
                    if _ck_in:
                        if _ck_in.lower() in ("clear", "off", "none", "-"):
                            CFG["yt_cookie"] = ""
                            print("  [+] Настройка cookies сброшена.")
                        else:
                            CFG["yt_cookie"] = _ck_in
                            print(f"  [+] Сохранён источник cookies: {_ck_in}")
                        input("  Enter...")
                elif _yt_ch == "6":
                    text_search_browser_ui()
                elif _yt_ch == "7":
                    _np_mod_check_and_install_deps(interactive_install=True)
                    input("  Enter...")
        elif sel == "6":


            bookmarks_notes_ui()


        elif sel == "7":


            sni_port_checker_ui()


        elif sel == "8":


            p2p_messenger_ui()


        elif sel == "9":


            net_inspector_ui()


        elif sel == "10":


            codec_gen_ui()








def _render_folder_header(folder_choice, c, term_w=80):


    _base_c = locals().get("c") or CFG.get("color", "\033[96m")
    _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(_base_c) if "_get_visual_colors" in globals() else (_base_c, _base_c, _base_c, "auto")
    lines = []


    bg_s = section_bg_strip(0, width=min(74, max(24, term_w - 4)), c=_bg_c, rows=2)


    if bg_s:


        lines.extend(bg_s.splitlines())


    lines.append(f"  {section_pulse_line(width=min(74, max(24, term_w - 4)), c=_ui_c)}")


    lines.append("")


    if folder_choice == "1":


        cc_now = ", ".join(sorted(CFG.get("countries", set()))) if CFG.get("countries") else "ВСЕ (кроме RU)"


        if "_ui_c" not in locals() or "_txt_c" not in locals():
            _base_c = locals().get("c", CFG.get("color", "\033[96m"))
            _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(_base_c) if "_get_visual_colors" in globals() else (_base_c, _base_c, _base_c, "auto")
        lines.append(f"{_ui_c}[Папка 1: VPN / Прокси / Сканер]{RST} {DIM}[Страны: {cc_now}]{RST}")


        lines.append(f"{_txt_c}  1. Скан серверов       2. Скан буфера/файла   3. Подключить VPN     4. Отключить VPN{RST}")


        lines.append(f"{_txt_c}  5. Менеджер серверов   6. Выбор страны/прот.  7. Источники/Приор.   8. Авто-лечение ТОР{RST}")


        lines.append(f"{_txt_c}  9. Свой запрос серв.  10. Чекер SNI/портов   11. Чёрный список     0. Назад{RST}")


    elif folder_choice == "2":


        lines.append(f"{_ui_c}[Папка 2: Музыка и Плейлисты]{RST}")


        lines.append(f"{_txt_c}  1. Вкл/Выкл музыку   2. След. трек         3. Папки плейлистов   4. Скачать в music/{RST}")


        lines.append("  5. Свой запрос муз.  6. VLC-конус плеер    0. Назад")


    elif folder_choice == "3":


        lines.append(f"{_ui_c}[Папка 3: Настройки]{RST}")


        lines.append(f"{_txt_c}  1. Системный прокси  2. Проверка ядер       3. Аудит VPN на ПК    4. Целостность кода{RST}")


        lines.append("  5. Туториал          6. Режим разработчика   0. Назад")


    elif folder_choice == "4":


        if "_ui_c" not in locals() or "_txt_c" not in locals():
            _base_c = locals().get("c") or CFG.get("color", "\033[96m")
            _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(_base_c) if "_get_visual_colors" in globals() else (_base_c, _base_c, _base_c, "auto")
        lines.append(f"{_ui_c}[Папка 4: Кастомизация]{RST}")


        lines.append(f"{_txt_c}  1. Тема/Цвет/Фон/Шрифт  2. HUD-оверлей [O]  3. Пасхалки  0. Назад{RST}")


    return lines





def _live_folder_input(folder_choice, c):


    try:


        term_w = os.get_terminal_size().columns


    except Exception:


        term_w = 80


    hdr = _render_folder_header(folder_choice, c, term_w)


    os.system("cls" if os.name == "nt" else "clear")


    for ln in hdr:


        print(ln)


    if os.name != "nt":


        return input("> ").strip()


    try:


        import msvcrt


    except Exception:


        return input("> ").strip()


    buf = ""


    inp_row = len(hdr) + 1


    now_init = time.time()


    last_t = now_init


    last_w_t = now_init


    sys.stdout.write(f"> {buf}")


    sys.stdout.flush()


    while True:


        now = time.time()


        if now - last_w_t >= 0.5:


            last_w_t = now


            try:


                term_w = os.get_terminal_size().columns


            except Exception:


                pass


        if now - last_t >= 0.06:


            last_t = now


            cur_hdr = _render_folder_header(folder_choice, c, term_w)


            top_only = cur_hdr[:3]


            max_w = max(10, term_w - 2)


            sys.stdout.write("\033[?7l")


            for idx, ln in enumerate(top_only):


                # Обрезаем по видимой длине грубо, чтобы не задеть правый край


                sys.stdout.write(f"\033[{idx + 1};1H{ln}\033[K")


            sys.stdout.write(f"\033[?7h\033[{inp_row};{3 + len(buf)}H")


            sys.stdout.flush()


        if msvcrt.kbhit():


            ch = msvcrt.getwch()


            if ch in ("\r", "\n"):


                sys.stdout.write(f"\033[{inp_row};1H> {buf}\n")


                sys.stdout.flush()


                return buf.strip()


            elif ch == "\b":


                if buf:


                    buf = buf[:-1]


                    sys.stdout.write(f"\033[{inp_row};1H\033[K> {buf}")


                    sys.stdout.flush()


            elif ch in ("\x00", "\xe0"):


                if msvcrt.kbhit():


                    msvcrt.getwch()


            elif ch.isprintable():


                buf += ch


                sys.stdout.write(ch)


                sys.stdout.flush()


        time.sleep(0.015)





def proxy_blacklist_ui():
    import time
    c = CFG.get("color", "")
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        bl = load_bl()
        now = time.time()
        print(f"{c}=== ЧЁРНЫЙ СПИСОК ПРОКСИ / ИСТОЧНИКОВ ({len(bl)}) ==={RST}")
        print("[1] Показать  [2] Добавить (24ч)  [3] Удалить по номеру  [4] Очистить  [0] Назад")
        act = input("> ").strip()
        if act == "0": break
        if act == "1":
            if not bl: print("Список пуст.")
            for idx, (k, exp) in enumerate(bl.items(), 1):
                print(f"{idx}. {k} (осталось {max(0.0, (exp - now) / 3600.0):.1f} ч)")
            input("\nEnter...")
        if act == "2":
            val = input("Введите ключ/хост/источник для ЧС: ").strip()
            if val:
                bl[val] = time.time() + 86400
                save_bl(bl)
                print("[OK] Добавлено в чёрный список на 24ч.")
            input("\nEnter...")
        if act == "3":
            keys = list(bl.keys())
            raw = input("Номер для удаления: ").strip()
            if raw.isdigit() and 1 <= int(raw) <= len(keys):
                del bl[keys[int(raw) - 1]]
                save_bl(bl)
                print("[OK] Удалено.")
            input("\nEnter...")
        if act == "4":
            save_bl({})
            print("[OK] Чёрный список очищен.")
            input("\nEnter...")


def folder_menu_router(folder_choice):


    c = CFG["color"]
    _ui_c, _txt_c, _bg_c, _s_k = _get_visual_colors(c) if "_get_visual_colors" in globals() else (c, c, c, "auto")


    if folder_choice == "1":


        sub = _live_folder_input("1", c)


        if sub == "1":


            rem_c = max(0, len(load_cache().get("nodes", list())) - load_cache().get("offset", 0))


            if rem_c > 0:


                sc_sel = input(f"  1. Новый полный поиск\n  2. Допроверить кэш ({rem_c})\n> ").strip()


                if sc_sel in ("1", "2"): run_scan(from_cache=(sc_sel == "2"))


            else:


                run_scan(from_cache=False)


            input(f"\n{tr('back')}")


        elif sub == "2":


            run_clipboard_scan(); input(f"\n{tr('back')}")


        elif sub == "11":
            proxy_blacklist_ui()
        elif sub == "3":


            rows_q = [ln.strip() for ln in open("best_configs.txt", encoding="utf-8") if ln.strip()] if os.path.exists("best_configs.txt") else list()


            if not rows_q:


                print(f"\n{c}[!] Список серверов пуст. Сначала запустите скан (пункт 1) или импорт в менеджере (пункт 5).{RST}")


                time.sleep(1.4)


            else:


                picked_row = None


                want_cc = {(_norm_cc(x) or str(x).strip().upper()) for x in CFG.get("countries", set())}


                if want_cc:


                    for ln in rows_q:


                        _, _, cc_i, _, _, _ = parse_row_info(ln)


                        if cc_i.split("+")[0].upper() in want_cc:


                            picked_row = ln


                            break


                if not picked_row:


                    picked_row = rows_q[0]


                uri_v, sc_v, cc_v, _, _, _ = parse_row_info(picked_row)


                print(f"\n{c}[*] Подключение к {sc_v}_{cc_v}...{RST}")


                ok_v = connect_vpn(uri_v, f"{sc_v}_{cc_v}")


                print(f"{c}[+] Подключено!{RST}" if ok_v else "\033[91m[!] Ошибка запуска VPN (проверьте лог/ядра).\033[0m")


                time.sleep(1.2)


        elif sub == "4":


            disconnect_vpn(); print("[*] VPN отключен."); time.sleep(0.8)


        elif sub == "5":


            manage_servers()


        elif sub == "6":


            cp_sel = input("  1. Выбор стран (без RU)\n  2. Фильтр протоколов (vless+trojan, trojan+hy2...)\n> ").strip()


            if cp_sel == "1":


                for code, name in COUNTRIES_INFO:


                    print(f"  {c}{code}{RST} - {name}")


                picked = {x for x in re.findall(r'[A-Z]{2}', ru2en(input("\nDE NL ES FI... (Enter = ALL кроме RU) > ")).upper()) if x not in BLOCKED_COUNTRIES}


                CFG["countries"] = picked


                if CFG["countries"]:


                    CFG["geoip"] = True


                save_cfg()


            elif cp_sel == "2":


                print(f"  Доступные: {c}vless{RST}, {c}trojan{RST}, {c}ss{RST}, {c}hy2{RST}, {c}tuic{RST} (напр.: vless+trojan | trojan+hy2, Enter = ВСЕ)")


                p_parsed = parse_proto_set(ru2en(input("> ").strip()))


                CFG["proto"] = "+".join(sorted(p_parsed)) if p_parsed else ""


                save_cfg()


        elif sub == "7":


            manage_sources()


        elif sub == "8":


            auto_heal_top(force=True)


        elif sub == "9":


            set_custom_queries_ui()


        elif sub == "10":


            sni_port_checker_ui()


    elif folder_choice == "2":


        sub = _live_folder_input("2", c)


        if sub == "1":


            CFG["music"] = not CFG.get("music", False); save_cfg(); apply_music_state()


        elif sub == "2":


            next_music_track()


        elif sub == "3":


            playlist_folders_ui()


        elif sub == "4":


            download_music_by_query(CFG.get("custom_music_query", "")); time.sleep(1.1)


        elif sub == "5":


            set_custom_queries_ui()


        elif sub == "6":


            vlc_cone_player_ui()


    elif folder_choice == "3":


        sub = _live_folder_input("3", c)


        if sub == "1":


            CFG["use_px"] = not CFG.get("use_px", False); save_cfg()


        elif sub == "2":


            download_cores(True); input(f"\n{tr('back')}")


        elif sub == "3":


            audit_installed_vpns_ui()


        elif sub == "4":


            integrity_check_ui()


        elif sub == "5":


            tutorial_ui(False)


        elif sub == "6":


            dev_mode_ui()


    elif folder_choice == "4":


        sub = _live_folder_input("4", c)


        if sub == "1": customize_ui()


        elif sub == "2": start_hud_overlay()


        elif sub == "3": easter_egg_ui()


    elif folder_choice == "5":


        _bg = section_bg_strip(4, c=c)


        if _bg: print(_bg)


        print(f"  {section_pulse_line(c=c)}")


        multitool_hub_ui()





CFG.setdefault("auto_admin", False)
maybe_relaunch_admin(force_now=False)
threading.Thread(target=ui_telemetry_worker, daemon=True).start()


threading.Thread(target=playlist_watcher_loop, daemon=True).start()


splash_screen()


if not os.path.exists(CFG_FILE) and "--tray" not in sys.argv: tutorial_ui(True)


if CFG.get("music", False): apply_music_state()


if CFG.get("overlay", False): start_hud_overlay()


threading.Thread(target=auto_connect_on_boot, daemon=True).start()


if "--tray" in sys.argv: threading.Thread(target=lambda: (time.sleep(0.6), minimize_to_tray()), daemon=True).start()


threading.Thread(target=failover_loop, daemon=True).start(); threading.Thread(target=quarantine_loop, daemon=True).start(); threading.Thread(target=auto_heal_loop, daemon=True).start()


try: show_menu()


except KeyboardInterrupt: disconnect_vpn(); sys.stdout.write("\033[?25h")


except Exception: disconnect_vpn(); traceback.print_exc(); input("\nEnter...")







### === NETPULSE FULL UPGRADE SUITE (ATOMIC / HEALTH / FAILOVER / EXPORT) ===
import json as _np_json
import os as _np_os
import tempfile as _np_tempfile
import time as _np_time
from pathlib import Path as _np_Path

_NP_HEALTH_FILE = _np_Path(__file__).resolve().with_name("node_health.json")
_NP_HEALTH_LOCK = _np_th.Lock() if "_np_th" in globals() else __import__("threading").Lock()

def _np_visual_palette(base_c: str = ""):
    raw_base = base_c or (CFG.get("color", "\033[96m") if "CFG" in globals() else "\033[96m")
    if "_get_visual_colors" in globals():
        try:
            return _get_visual_colors(raw_base)
        except Exception:
            pass
    return (raw_base, raw_base, raw_base, "auto")

def _np_atomic_write_json(path_obj, payload, indent=2):
    target_p = _np_Path(path_obj)
    target_p.parent.mkdir(parents=True, exist_ok=True)
    data_txt = _np_json.dumps(payload, ensure_ascii=False, indent=indent)
    fd, tmp_name = _np_tempfile.mkstemp(prefix=".np_tmp_", suffix=".json", dir=str(target_p.parent))
    try:
        with _np_os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(data_txt)
            fh.flush()
            _np_os.fsync(fh.fileno())
        _np_os.replace(tmp_name, str(target_p))
    except Exception:
        try:
            if _np_os.path.exists(tmp_name):
                _np_os.unlink(tmp_name)
        except Exception:
            pass
        raise

def _np_load_health():
    with _NP_HEALTH_LOCK:
        if not _NP_HEALTH_FILE.exists():
            return {}
        try:
            raw = _np_json.loads(_NP_HEALTH_FILE.read_text(encoding="utf-8"))
            return raw if isinstance(raw, dict) else {}
        except Exception:
            return {}

def _np_record_node_health(uri: str, ok: bool, ping_ms=None, speed_mbps=None):
    if not uri:
        return
    base_key = uri.split("#", 1)[0].strip()
    if not base_key:
        return
    with _NP_HEALTH_LOCK:
        try:
            db = _np_json.loads(_NP_HEALTH_FILE.read_text(encoding="utf-8")) if _NP_HEALTH_FILE.exists() else {}
            if not isinstance(db, dict):
                db = {}
        except Exception:
            db = {}
        entry = db.get(base_key) if isinstance(db.get(base_key), dict) else {"ok": 0, "fail": 0, "last_ok": 0.0, "last_ping": None, "last_speed": None}
        if ok:
            entry["ok"] = int(entry.get("ok", 0)) + 1
            entry["last_ok"] = _np_time.time()
            if ping_ms is not None:
                entry["last_ping"] = ping_ms
            if speed_mbps is not None:
                entry["last_speed"] = speed_mbps
        else:
            entry["fail"] = int(entry.get("fail", 0)) + 1
        db[base_key] = entry
        try:
            _np_atomic_write_json(_NP_HEALTH_FILE, db, indent=2)
        except Exception:
            pass

def _np_rank_nodes_by_health(rows):
    db = _np_load_health()
    if not db or not rows:
        return list(rows)
    now_ts = _np_time.time()
    scored = []
    for idx_r, item in enumerate(rows):
        uri_s = item[1] if isinstance(item, (list, tuple)) and len(item) >= 2 else str(item)
        base_k = uri_s.split("#", 1)[0].strip()
        st = db.get(base_k) if isinstance(db.get(base_k), dict) else {}
        ok_c = int(st.get("ok", 0))
        fail_c = int(st.get("fail", 0))
        last_ok = float(st.get("last_ok", 0.0) or 0.0)
        recent_bonus = 2.0 if (last_ok > 0 and (now_ts - last_ok) < 86400) else 0.0
        score = (ok_c * 3.0) + recent_bonus - (fail_c * 2.5)
        scored.append((-score, idx_r, item))
    scored.sort(key=lambda t: (t[0], t[1]))
    return [t[2] for t in scored]

def _np_source_hit_rate(st_dict: dict) -> float:
    if not isinstance(st_dict, dict):
        return 0.0
    tot = int(st_dict.get("collected", 0) or 0)
    wrk = int(st_dict.get("working", 0) or 0)
    if tot <= 0:
        return 0.0
    return round((wrk / tot) * 100.0, 1)

def _np_export_bundle(out_path="netpulse_bundle_export.json"):
    snap_cfg = dict(CFG) if "CFG" in globals() else {}
    if isinstance(snap_cfg.get("countries"), set):
        snap_cfg["countries"] = sorted(list(snap_cfg["countries"]))
    bundle = {
        "exported_at": int(_np_time.time()),
        "cfg": snap_cfg,
        "health_count": len(_np_load_health()),
    }
    dest = _np_Path(__file__).resolve().with_name(out_path)
    _np_atomic_write_json(dest, bundle, indent=2)
    return str(dest)
