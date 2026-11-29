#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""WOM Emergencia · recargas directas contra Ekia.

Script AUTONOMO: no depende del VPS. Habla directo con el portal usando
magic-code. Rota entre las dos cuentas del pool en cada arranque.

INSTALAR EN TERMUX (Android):
    pkg install python
    pip install requests
    python wom_emergencia.py

INSTALAR EN iSH (iPhone):
    apk add python3 py3-pyi
    pip3 install --user requests
    python3 wom_emergencia.py

REQUISITO: VPN de Colombia activa (Ekia solo responde desde IP colombiana).
"""

import json
import os
import random
import sys
import time
from datetime import datetime, timedelta, timezone

try:
    import requests
except ImportError:
    print("Falta 'requests'.\n"
          "  Termux: pkg install python && pip install requests\n"
          "  iSH:    apk add python3 py3-pip && pip3 install --user requests")
    sys.exit(1)


                                                                
               
                                                                
BASE = "https://ekia.alb.com.co"
PORTAL = BASE + "/portal"

                                                         
_d = [
    {"user": "jose.jimenez", "party": "139620", "nombre": "Jose Jimenez"},
    {"user": "juan.robayo",  "party": "95778",  "nombre": "Juan Robayo"},
]

CANAL_MCCM = 505
ILIMITADO = "999999999999999"

                                                                          
                                                                            
                                                   
SESION_TTL = 10 * 60
RUTA_SESION = os.path.join(os.path.expanduser("~"), ".wom_emergencia.json")

UA = ("Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/153.0.0.0 Mobile Safari/537.36")

                                                                  
_q = [0x31, 0x32, 0x33, 0x34, 0x35, 0x36, 0x37, 0x38,
      0x31, 0x32, 0x33, 0x34, 0x35, 0x36, 0x37, 0x38]


def _ay():
    return "".join(chr(_ap) for _ap in _q).lower()


                                        
SALDO_BASE = ("MAINBALANCE", "MAIN_BALANCE", "FREE_MONEY_BAL")
RIDS_BASE = ("1", "2", "1818")

import base64 as _b64, zlib as _zl
CATALOGO = json.loads(_zl.decompress(_b64.b64decode(
    '''eNrNlk1u2zAQha8iaO3FDIcckt3FSBMYjiujERKghmEYcRYC6jZosihQ9Eg9RS9WUXYj0ZYl0gtD3lF6osn53vwsfqXFJv2QpC+YjpL023r77Fbidpz8TCjZ/P2zds9ffhRP7oUCgHJZvD1vX8vlYpEaICe4vsqz+9VjNnMLgVJLQyxNuaLlKFmkDNiQzeeryd3EPbD+712P1tT6+edsloV8xSDqr27G0z69bOofPn7Kr04cn3bHf8i+7GR9G5MRcLBz/1mqv7ifBeiXv0fJOzjRBEcVOK7AvTbJmSByJAQKoaR2m3Lk1TnyHnwWaY70E0c6g0OdwfGk2SdHTXK2IqePySEEobPMxJolcrnSHZfwGOv4S+hIW+hIW+jzCgDE1hmINMb+HoS2/iCfTPNsurqb5ddH/tA+bNmEjbKijdCCm4JwowISZJQixxuhA3gpMRosVoz3yg7irfJg2hgbVjwT3JkGCfdheTAPoPIaJO4AqhaAOqxJlilolDYEzhmoOgBqhYxWaDa1sgNgm/xS4Y3grvrzyStV/y8ebkUVS1z5xNkjvktZ0ZayNoy40mzLF1q7jUVXyhplrCWprKiVw0MoemtJ2z3CAYrYlBUHKau90Wg/1LYAFGFzLUlSVlNZ4E2zoLQBRDSIyAAsa2ncVBgbregCR0P1FR1gNE2M8jRGCpuUpAKrUTGDGXgUOvzltf9B+6uzwnvDxiF32+Q++Vpsi7f15vuJtkvHOdw3DkFQOz3ZWC5lmQt2PIRTIW/LN4bAkNdzMcCQ7erHAvti4QJwO25GxIZGhKUUrg5JOfSILP8BnlE/3g==''')).decode())


                                                                
                                        
                                                                
def _y():
    """True solo si la terminal puede dibujar caracteres de caja UTF-8.
    `…` existe en cp1252, asi que se prueba con uno que NO esta ahi."""
    _bj = (getattr(sys.stdout, "encoding", None) or "").lower()
    if not _bj.replace("-", "").startswith("utf8"):
        return False
    try:
        "─│✓".encode(sys.stdout.encoding)
        return True
    except Exception:
        return False


_l = _y()

_k = "\033[91m"; _m = "\033[92m"; _a = "\033[93m"; _c = "\033[96m"
_g = "\033[95m"; _b = "\033[1m"; _e = "\033[2m"; _n = "\033[0m"
_i = "OK" if not _l else "✓"
_h = "x"
_j = "-"
_f = "-" if not _l else "─"


def col(_dd, _ap):
    return "%s%s%s" % (_ap, _dd, _n)


def ancho():
    try:
        import shutil
        return max(30, min(shutil.get_terminal_size().columns, 46))
    except Exception:
        return 40


def limpiar():
    print("\033[H\033[2J", end="")


def linea():
    print(col(_f * ancho(), _e))


def pedir(_cf):
    try:
        return (input(_cf) or "").strip()
    except (EOFError, KeyboardInterrupt):
        return ""


                                                                
                        
                                                                
_p = 0xFFFFFFFF
_o = 0x9E3779B9


def _z(_da):
    _ai = _da.encode("utf-8")
    if len(_ai) % 4:
        _ai += b"\x00" * (4 - len(_ai) % 4)
    return [int.from_bytes(_ai[_bx:_bx + 4], "little") for _bx in range(0, len(_ai), 4)]


def _w(_dp, _do, _dc, _co, _bi, _bz):
    return (((((_dp >> 5) ^ ((_do << 2) & _p)) +
              ((_do >> 3) ^ ((_dp << 4) & _p))) ^
             (((_dc ^ _do) + (_bz[(_co & 3) ^ _bi] ^ _dp)) & _p)) & _p)


def _aw(_ax):
    _dk = _z(_ax)
    if len(_dk) <= 1:
        _dk = [0, _dk[0] if _dk else 0]
    _cg = len(_dk)
    _cv = 6 + 52 // _cg
    _dc, _dp = 0, _dk[_cg - 1]
    _bz = _z(_ay()[:16])
    for _u in range(_cv):
        _dc = (_dc + _o) & _p
        _bi = (_dc >> 2) & 3
        for _co in range(_cg):
            _do = _dk[(_co + 1) % _cg]
            _dk[_co] = (_dk[_co] + _w(_dp, _do, _dc, _co, _bi, _bz)) & _p
            _dp = _dk[_co]
    return "-".join((_dn & _p).to_bytes(4, "little").hex() for _dn in _dk)


def _bu():
    """Siempre hora de Colombia (UTC-5). NUNCA la del dispositivo:
    con la hora del telefono el portal crea la bolsa pero no activa el servicio."""
    return datetime.now(timezone.utc) - timedelta(hours=5)


def _bv(_bw):
    return (datetime.now(timezone.utc) - timedelta(hours=5 + _bw)).strftime(
        "%Y/%m/%d %H:%M:%S")


                                                                
                          
                                                                
def _v():
    try:
        with open(RUTA_SESION, encoding="utf-8") as _bp:
            return json.load(_bp)
    except Exception:
        return {}


def _t(_bf):
    try:
        with open(RUTA_SESION, "w", encoding="utf-8") as _bp:
            json.dump(_bf, _bp)
    except Exception:
        pass


def _s(_ap):
    if not _ap or not _ap.get("user") or not _ap.get("csrf"):
        return False
    if time.time() - float(_ap.get("cuando") or 0) > SESION_TTL:
        return False
    return True


def _r():
    try:
        os.remove(RUTA_SESION)
    except Exception:
        pass


                                                                
        
                                                                
class Sesion:
    def __init__(self, usuario, csrf="", cookies=None):
        self.usuario = usuario
        self.csrf = csrf
        self.http = requests.Session()
        self.http.trust_env = False                                      
        if cookies:
            for _bz, _dk in cookies.items():
                try:
                    self.http.cookies.set(_bz, _dk)
                except Exception:
                    pass
        self.http.headers.update({
            "User-Agent": UA,
            "Referer": PORTAL + "/",
            "Accept": "application/json, text/javascript, */*; q=0.01",
            "Accept-Language": "es,es-ES;q=0.9,en;q=0.8",
            "X-Requested-With": "XMLHttpRequest",
            "Origin": BASE,
        })

    def _ab(self):
        _df = _aw("%s;%d" % (self.usuario, int(time.time())))
        try:
            self.http.get(PORTAL + "/?magic=" + _df, timeout=45,
                          allow_redirects=True, verify=True)
        except requests.exceptions.SSLError:
            raise RuntimeError("Error de certificado. Revisa la fecha/hora del telefono.")
        except requests.exceptions.ConnectionError:
            raise RuntimeError("Sin conexion. Activa la VPN de Colombia.")

        _cw = self.http.get(PORTAL + "/prod/logged", timeout=30)
        if _cw.status_code >= 400:
            raise RuntimeError("Sesion rechazada (HTTP %d)" % _cw.status_code)
        try:
            _ca = _cw.json()
        except Exception:
            raise RuntimeError("Respuesta invalida del portal")
        if not _ca.get("userId"):
            raise RuntimeError("El portal no abrio sesion. Revisa la VPN de Colombia.")
        self.csrf = (_ca.get("_csrf") or {}).get("token", "")
        if not self.csrf:
            raise RuntimeError("El portal no devolvio CSRF")
                                                            
        _t({
            "user": self.usuario,
            "csrf": self.csrf,
            "cuando": time.time(),
            "cookies": self.http.cookies.get_dict(),
        })
        return _ca

    def _as(self):
        try:
            self.http.post(PORTAL + "/logout", timeout=15)
        except Exception:
            pass
        _r()

    def _x(self, _dj, _bd=None):
        _bt = {"X-CSRF-TOKEN": self.csrf, "Content-Type": "application/json"}
        try:
            _cw = self.http.post(_dj, json=_bd, headers=_bt, timeout=60)
        except requests.exceptions.ConnectionError:
            raise RuntimeError("Sin conexion con el portal")
        if _cw.status_code == 401:
            raise RuntimeError("La sesion expiro")
        return _cw.text

    def _aa(self, _ci, _bo=None):
        _bf = {"zsmart_dubbo_service_name": _ci, "zsmart_fish_flag": True,
             "zsmart_referer_url": PORTAL + "/"}
        if _bo:
            _bf.update(_bo)
        _bd = {"ServiceName": "CallOcsDubboService", "Data": _bf,
                  "zsmart_origin_menu": {"menuId": "-2",
                                         "menuUrl": "modules/workspace/views/WorkspaceView",
                                         "menuParam": {}, "comprivList": []}}
        _dh = self._x("%s/cvbs/callservice.json?service=%s&serviceName=%s"
                         % (PORTAL, _ci, _ci), _bd)
        try:
            return json.loads(_dh)
        except Exception:
            raise RuntimeError("Respuesta invalida de %s" % _ci)

                                                                
    def _ba(self, _ck):
        _by = self._aa("QrySubsDetail", {"ACC_NBR": _ck})
        _db = _by.get("subs") or {}
        _af = str((_db.get("acctEx") or {}).get("acctId") or "")
        if not _af:
            raise RuntimeError("Ese numero no existe")
        _al = _db.get("subsBaseDetail") or {}
        _be = _db.get("subsCust") or {}
        _av = str(_al.get("billingCycleTypeName") or "")
        _ct = str(_al.get("subsPlanName") or "")
        _de = str(_be.get("custName") or "") or \
            str((_db.get("acctEx") or {}).get("custName") or "") or "—"
        _cu = _av.lower().startswith("pre") or "prepago" in _ct.lower()
        return {"numero": _ck, "acct_id": _af, "titular": _de,
                "linea": "Prepago" if _cu else (_av or "—"),
                "plan": _ct}

    def _ao(self, _af):
        _dh = self._x(PORTAL + "/cvbs/api/bal/qryBal/filterExpire",
                         {"acctId": _af})
        try:
            _by = json.loads(_dh)
        except Exception:
            raise RuntimeError("Respuesta invalida de qryBal")
        return _by.get("balList") or []

    def _ag(self, _ck, _af, _cy, _dl, _bh):
        _ah = _bu()
        _bd = {
            "bal": {
                "acctNbr": _ck, "acctResId": _cy, "balance": str(int(_dl)),
                "effDate": _ah.strftime("%Y/%m/%d %H:%M:%S"),
                "expDate": (_ah + timedelta(days=int(_bh))).strftime(
                    "%Y-%m-%d %H:%M:%S"),
                "acctId": _af, "grossBal": "-" + str(int(_dl)),
                "contactChannelId": CANAL_MCCM, "routingId": "1",
            },
            "acctId": _af, "partyType": "E", "partyCode": None,
            "contactChannelId": CANAL_MCCM, "spId": "0",
            "zsmart_fish_flag": "true",
        }
        _dh = self._x(PORTAL + "/cvbs/api/bal/add", _bd)
        return '"flag":"SUCCESS"' in _dh or '"callServiceSuccess":"true"' in _dh

    def _bn(self, _ck, _af, _ai):
        _ak = _ai.get("balId")
        _cy = str(_ai.get("acctResId"))
        if _cy in RIDS_BASE:
            return "base"
        _ah = _bv(1)
        _bd = {
            "postpaid": "N", "balId": _ak, "acctId": _af, "acctResId": _cy,
            "partyType": "E", "partyCode": None, "adjustReasonId": "",
            "effDate": _ah, "contactChannelId": CANAL_MCCM,
            "userName": self.usuario, "charge": 0, "spId": "0",
            "expDate": _ah, "expiryExtention": 0, "opType": "AB",
            "action": "checkAuditIsNeed", "jobId": "", "staffJobId": "",
            "zsmart_fish_flag": "true",
        }
        _dh = self._x(PORTAL + "/cvbs/api/bal/adjust", _bd)
        if '"bal"' in _dh or '"flag":"SUCCESS"' in _dh:
            return "ok"
        _aj = _dh.lower()
        if "does not allow balance adjustment" in _aj or '"respcode":1' in _aj:
            return "no_ajusta"
        return "error"


                                                                
                            
                                                                
def _cj(_cz):
    _cb = {"DATOS_PROMO_WPP_ILI": "WhatsApp promo", "DATOS_WPP_ILI": "WhatsApp",
         "DATOS_VENTA_ILI": "Datos ilimitados", "DATOS_VENTA": "Datos compartir",
         "DATOS_WOM": "Datos WOM", "DATOS_FBK_ILI": "Facebook",
         "DATOS_TIKTOK_LMTD": "TikTok", "VOZ_VENTA_ILI": "Minutos",
         "SMS_VENTA_ILI": "SMS", "MAINBALANCE": "Saldo principal",
         "FREE_MONEY_BAL": "Saldo dinero"}
    _di = str(_cz or "").upper()
    return _cb.get(_di, str(_cz or "Bolsa").replace("_", " ").title())


def _br(_dk, _cz):
    try:
        _cg = abs(int(_dk))
    except (TypeError, ValueError):
        return str(_dk)
    if _cg >= 999999999999999:
        return "Ilimitado"
    _di = str(_cz or "").upper()
    if "VOZ" in _di:
        return "{:,} min".format(_cg // 60).replace(",", ".")
    if "SMS" in _di:
        return "{:,} SMS".format(_cg).replace(",", ".")
    if "MONEY" in _di:
        return "$" + "{:,.0f}".format(_cg / 10000).replace(",", ".")
    _bs = _cg / (1024.0 ** 3)
    if _bs >= 1:
        return ("%.0f GB" % _bs) if abs(_bs - round(_bs)) < 0.05 else ("%.1f GB" % _bs)
    return "%.0f MB" % (_cg / (1024.0 ** 2))


def _cr(_dk):
    try:
        return "$" + "{:,}".format(int(_dk)).replace(",", ".")
    except Exception:
        return str(_dk)


def _bq(_ai):
    """Igual que la app: realBal en negativo, unidades segun el tipo."""
    _cy = str(_ai.get("acctResId") or "")
    _ch = str(_ai.get("acctResName") or "")
    if _cy in ("1", "2") or "MONEY" in _ch.upper():
        try:
            return _cr(abs(int(_ai.get("realBal") or 0)) / 10000)
        except Exception:
            return "—"
    return _br(_ai.get("realBal"), _ch)


                                                                
           
                                                                
def _aq(_bc):
    _dm = ancho()
    print(col("+" + "=" * (_dm - 2) + "+", _g))
    _dd = "  WOM EMERGENCIA"
    print(col("|", _g) + col(_dd.ljust(_dm - 2), _b + _c) + col("|", _g))
    print(col("|", _g) + col(("  " + _bc["nombre"]).ljust(_dm - 2), _e) + col("|", _g))
    print(col("|", _g) + col("  hora Colombia".ljust(_dm - 2), _e) + col("|", _g))
    print(col("+" + "=" * (_dm - 2) + "+", _g))
    try:
        print(col("  " + _bu().strftime("%d/%m/%Y %H:%M"), _e))
    except Exception:
        pass


def _cd():
    print()
    print(col("  [1]", _c) + " Consultar / ver bolsas")
    print(col("  [2]", _c) + " Recargar paquete")
    print(col("  [3]", _c) + " Expirar bolsas")
    print(col("  [4]", _c) + " Cambiar de cuenta")
    print(col("  [0]", _e) + " Salir")
    linea()
    return pedir(col("  Opcion: ", _b + _c))


def _cq():
    while True:
        _cg = pedir(col("  Numero (10 digitos): ", _c))
        _cg = "".join(_au for _au in _cg if _au.isdigit())
        if len(_cg) == 10:
            return _cg
        if not _cg:
            return ""
        print(col("  Debe tener 10 digitos.", _k))


def pausa():
    pedir(col("\n  Enter para volver...", _e))


def _ce(_da, _ck):
    _bf = _da._ba(_ck)
    _an = _da._ao(_bf["acct_id"])
    print()
    print(col("  " + _bf["titular"], _b + _m))
    print("  Numero: %s" % _ck)
    print("  Linea : %s" % _bf["linea"])
    if _bf["plan"]:
        print("  Plan  : %s" % _bf["plan"][:34])
    print()
    print(col("  Bolsas: %d" % len(_an), _b))
    for _ai in _an:
        _ch = _cj(_ai.get("acctResName"))
        _bm = str(_ai.get("expDate") or "")[:10]
        print("  %s %-20s %-12s %s" % (_j, _ch[:20], _bq(_ai), _bm))
    return _bf, _an


def _ac(_da):
    limpiar()
    print(col("\n  CONSULTAR / VER BOLSAS", _b + _c))
    linea()
    _cg = _cq()
    if not _cg:
        return
    try:
        print(col("  Consultando...", _e))
        _ce(_da, _cg)
    except Exception as _bi:
        print(col("\n  " + _h + " " + str(_bi)[:70], _k))
    pausa()


def _ae(_da):
    limpiar()
    print(col("\n  RECARGAR", _b + _c))
    linea()
    _cg = _cq()
    if not _cg:
        return
    try:
        print(col("  Consultando...", _e))
        _bf, _an = _ce(_da, _cg)
    except Exception as _bi:
        print(col("\n  " + _h + " " + str(_bi)[:70], _k))
        pausa()
        return

    print()
    print(col("  PAQUETES", _b))
    for _co in CATALOGO:
        _bg = ", ".join("%s %s" % (_cj(_bx[1])[:14], _br(_bx[2], _bx[1]))
                        for _bx in _co["items"][:2])
        print("  [%-4s] %-24s %9s" % (_co["id"], _co["name"][:24], _cr(_co["price"])))
        print(col("         " + _bg[:44], _e))
    print()
    _cs = pedir(col("  Paquete (id): ", _b + _c)).lower()
    _cp = next((_co for _co in CATALOGO if _co["id"] == _cs), None)
    if not _cp:
        print(col("  Paquete invalido.", _k))
        pausa()
        return
    _at = pedir(col("  Cargar %s a %s? (s/n): " % (_cs, _cg), _a + _b)).lower()
    if _at not in ("s", "si", "sí", "y"):
        return

    print()
    _cl = 0
    for (_cy, _cz, _dl, _bh) in _cp["items"]:
        _bk = ""
        try:
            _am = _da._ag(_cg, _bf["acct_id"], _cy, _dl, _bh)
        except Exception as ex:
            _am = False
            _bk = str(ex)[:26]
        if _am:
            _cl += 1
            print(col("  %s %-20s %s" % (_i, _cj(_cz)[:20],
                                          _br(_dl, _cz)), _m))
        else:
            print(col("  %s %-20s %s" % (_h, _cj(_cz)[:20],
                                          _bk or "fallo"), _k))
    print()
    _dg = len(_cp["items"])
    if _cl == _dg:
        print(col("  RECARGA OK (%d/%d)" % (_cl, _dg), _b + _m))
    else:
        print(col("  PARCIAL (%d/%d)" % (_cl, _dg), _b + _a))
    pausa()


def _ad(_da):
    limpiar()
    print(col("\n  EXPIRAR BOLSAS", _b + _a))
    linea()
    _cg = _cq()
    if not _cg:
        return
    print(col("  Esto deja el numero sin beneficios.", _k))
    _at = pedir(col("  Confirmar? (s/n): ", _a + _b)).lower()
    if _at not in ("s", "si", "sí", "y"):
        return
    try:
        _bf = _da._ba(_cg)
        _an = _da._ao(_bf["acct_id"])
    except Exception as _bi:
        print(col("\n  " + _h + " " + str(_bi)[:70], _k))
        pausa()
        return

    print()
    _cl = 0
    _dg = 0
    for _ai in _an:
        _ch = _cj(_ai.get("acctResName"))
        _cy = str(_ai.get("acctResId"))
        if _cy in RIDS_BASE:
            print(col("  %s %-20s saldo base (no se toca)" % (_j, _ch[:20]), _e))
            continue
        try:
            _bl = _da._bn(_cg, _bf["acct_id"], _ai)
        except Exception as _bi:
            _bl = "error"
        if _bl == "ok":
            _cl += 1
            _dg += 1
            print(col("  %s %-20s expirada" % (_i, _ch[:20]), _m))
        elif _bl == "no_ajusta":
            print(col("  %s %-20s no ajustable" % (_j, _ch[:20]), _e))
        else:
            _dg += 1
            print(col("  %s %-20s fallo" % (_h, _ch[:20]), _k))
    print()
    if _dg and _cl == _dg:
        print(col("  EXPIRADAS OK (%d/%d)" % (_cl, _dg), _b + _m))
    else:
        print(col("  PARCIAL (%d/%d)" % (_cl, _dg), _b + _a))
    pausa()


                                                                
          
                                                                
def _az():
    """Reutiliza la sesión guardada (10 min) o rota entre las cuentas."""
                                             
    _ar = _v()
    if _s(_ar):
        _bb = next((_ap for _ap in _d if _ap["user"] == _ar["user"]), None)
        if _bb:
            _da = Sesion(_bb["user"], csrf=_ar.get("csrf", ""),
                       cookies=_ar.get("cookies") or {})
            try:
                print(col("  Reutilizando sesión guardada...", _e))
                                                       
                _cw = _da.http.get(PORTAL + "/prod/logged", timeout=25)
                _ca = _cw.json() if _cw.status_code < 400 else {}
                if _ca.get("userId"):
                    _cx = int(SESION_TTL - (time.time() - float(_ar["cuando"])))
                    print(col("  Conectado (%s) · quedan %d min"
                              % (_bb["nombre"], max(1, _cx // 60)), _m))
                    time.sleep(0.4)
                    return _da, _bb
            except Exception:
                pass
            print(col("  La sesión guardada caducó.", _e))
            _r()

                                                  
    _cn = list(_d)
    random.shuffle(_cn)
    for _bb in _cn:
        try:
            print(col("  Conectando con el portal...", _e))
            _da = Sesion(_bb["user"])
            _da._ab()
            print(col("  Conectado (%s)." % _bb["nombre"], _m))
            time.sleep(0.4)
            return _da, _bb
        except Exception as _bi:
            print(col("  " + _h + " " + str(_bi)[:64], _k))
            time.sleep(1)
    return None, None


def _cc():
    while True:
        limpiar()
        print(col("\n  WOM EMERGENCIA", _b + _g))
        print(col("  Recargas directas. No usa el servidor.", _e))
        linea()
        _da, _bb = _az()
        if not _da:
            print()
            print(col("  No se pudo conectar con ninguna cuenta.", _k))
            print(col("  Revisa que la VPN de Colombia este activa.", _a))
            print()
            print(col("  [1] Reintentar    [0] Salir", _c))
            if pedir(col("  Opcion: ", _b + _c)) != "1":
                return
            continue

        while True:
            limpiar()
            _aq(_bb)
            _cm = _cd()
                                                                          
                                                                    
            if _cm in ("1", "2", "3"):
                try:
                    if _cm == "1":
                        _ac(_da)
                    elif _cm == "2":
                        _ae(_da)
                    else:
                        _ad(_da)
                except KeyboardInterrupt:
                    raise
                except Exception as _bi:
                    _cf = str(_bi)
                    print(col("\n  " + _h + " " + _cf[:70], _k))
                    if "sesion" in _cf.lower() or "conexion" in _cf.lower():
                        print(col("  La sesión se perdió. Reconectando...", _a))
                        try:
                            _da = Sesion(_da.usuario)
                            _da._ab()
                            print(col("  Reconectado.", _m))
                        except Exception:
                            _r()
                    pausa()
            elif _cm == "4":
                break
            elif _cm == "0":
                _da._as()
                print(col("\n  Hasta luego.", _m))
                return


if __name__ == "__main__":
    try:
        _cc()
    except KeyboardInterrupt:
        print("")
