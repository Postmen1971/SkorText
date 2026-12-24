# -*- coding: utf-8 -*-
"""Tor-Ticker der GigaBlue mit nachgebautem Enigma pruefen: python3 tests/test_ticker.py"""
import json, os, sys, types, time as _t
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = os.path.join(ROOT, "enigma2/usr/lib/enigma2/python")
sys.path.insert(0, PY)


def mod(name, **kw):
	m = types.ModuleType(name)
	m.__dict__.update(kw)
	sys.modules[name] = m
	return m


class Any(object):
	def __init__(self, *a, **k):
		self.children = {}
	def __setitem__(self, k, v):
		self.children[k] = v
	def __getitem__(self, k):
		return self.children[k]
	def show(self):
		self.vis = True
	def hide(self):
		self.vis = False


class Label(object):
	def __init__(self, t):
		self.t = t
	def setText(self, t):
		self.t = t


CLOCK = [1766930000.0]
TIMERS = []


class eTimer(object):
	def __init__(self):
		self.callback, self.at = [], None
		TIMERS.append(self)
	def start(self, ms, once=False):
		self.at = CLOCK[0] + ms / 1000.0
	def stop(self):
		self.at = None
	def isActive(self):
		return self.at is not None


def run(sec):
	end = CLOCK[0] + sec
	while True:
		due = [t for t in TIMERS if t.at is not None and t.at <= end]
		if not due:
			break
		t = min(due, key=lambda x: x.at)
		CLOCK[0], t.at = max(CLOCK[0], t.at), None
		for c in t.callback:
			c()
	CLOCK[0] = end


class Opt(object):
	def __init__(self, default=None, choices=None, **k):
		self.value = default
	def save(self):
		pass


class Deferred(object):
	def __init__(self, f, a):
		self.f, self.a = f, a
	def addCallbacks(self, ok, err):
		try:
			r = self.f(*self.a)
		except Exception as e:
			err(types.SimpleNamespace(value=e))
			return
		ok(r)


class Size(object):
	def width(self): return 1920
	def height(self): return 1080


mod("enigma", eListboxPythonMultiContent=Any, gFont=Any, getDesktop=lambda i: types.SimpleNamespace(size=Size), eTimer=eTimer, addFont=lambda *a: None,
	eActionMap=types.SimpleNamespace(getInstance=lambda: types.SimpleNamespace(bindAction=lambda *a: None)),
	RT_HALIGN_LEFT=1, RT_HALIGN_RIGHT=2, RT_HALIGN_CENTER=4, RT_VALIGN_CENTER=8)
for p in ("Screens", "Components", "Tools"):
	mod(p).__path__ = []
mod("Screens.Screen", Screen=Any)
IB = types.SimpleNamespace(instance=object())
mod("Screens.InfoBar", InfoBar=IB)
mod("Screens.MessageBox", MessageBox=Any)
mod("Components.ActionMap", NumberActionMap=Any)
mod("Components.MenuList", MenuList=Any)
mod("Components.MultiContent", MultiContentEntryText=lambda **k: k)
mod("Components.Label", Label=Label)
cfgroot = types.SimpleNamespace(plugins=types.SimpleNamespace())
mod("Components.config", config=cfgroot, ConfigSubsection=types.SimpleNamespace, ConfigSelection=Opt, ConfigText=Opt, configfile=types.SimpleNamespace(save=lambda: None))
import importlib.util
mod("Plugins").__path__ = [os.path.join(PY, "Plugins")]
mod("Plugins.Extensions").__path__ = [os.path.join(PY, "Plugins/Extensions")]
mod("Plugins.Plugin", PluginDescriptor=Any)
mod("twisted").__path__ = []
mod("twisted.internet", threads=types.SimpleNamespace(deferToThread=lambda f, *a: Deferred(f, a)))

from Plugins.Extensions.SkorText import plugin, data, ticker, texts
plugin.time.time = lambda: CLOCK[0]
LOG = []
plugin.log = lambda m: LOG.append(m)


class Session(object):
	current_dialog = IB.instance
	shown = []
	def instantiateDialog(self, c, *a):
		d = c(self, *a)
		self.shown.append(d)
		return d
	def deleteDialog(self, d):
		d.deleted = True


def ev(i, h, a, hs, as_, state="in", mn="10", ut="germany/bundesliga", inc=None):
	e = {"id": i, "h": h, "a": a, "hs": hs, "as": as_, "state": state, "min": mn, "ts": CLOCK[0], "ut": ut, "hs_name": "", "as_name": "", "round": 1, "group": ""}
	if inc is not None:
		e["inc"] = inc
	return e


LIVE, POST, FINAL, INC, SRC = {}, [], [], {}, ["ls"]


def fetch_live():
	plugin.STORE.live_src = SRC[0]
	plugin.STORE.live_post = list(POST)
	return dict((k, dict(v)) for k, v in LIVE.items())


plugin.STORE.fetch_live = fetch_live
plugin.STORE.fetch_final = lambda evs: [dict(x) for x in FINAL]
plugin.STORE.details.load = lambda e: list(INC.get(e["id"], []))
plugin.set_cfg("alarm", "all")


def txt(d):
	return [d["kind"].t] + [d["line%d" % i].t for i in range(d.nlines)] + ([d["sub"].t] if d.has_sub else [])


def check(what, got, want):
	if got != want:
		print("FEHLER %s\n  ist:  %r\n  soll: %r\n%s" % (what, got, want, "\n".join(LOG[-8:])))
		sys.exit(1)
	print("ok  %s" % what)


S = Session.shown
bg = plugin.Background(Session())
g1 = {"side": 1, "min": u"23", "sort": 2300, "type": "goal", "name": u"Kane"}
g2 = {"side": 1, "min": u"61", "sort": 6100, "type": "pen", "name": u"Olise"}
LIVE["1"] = ev("1", u"Bayern München", u"Dortmund", 1, 0, mn="58")
LIVE["2"] = ev("2", u"Galatasaray", u"Fenerbahçe", 0, 0, mn="40", ut="turkey/super-lig")
INC["1"] = [g1]
run(16); check("erste Abfrage meldet nichts", len(S), 0)
LIVE["1"].update({"hs": 2, "min": "61"}); INC["1"] = [g1, g2]
run(60); check("Tor mit Schuetze", txt(S[-1]), [u"TOR! · 1. Bundesliga · 61'", u"Bayern München  2:0  Dortmund", u"Olise, 61' (Elfmeter)"])
run(60); check("Karte verschwindet", (len(S), S[-1].vis, S[-1].deleted), (1, False, True))
LIVE["1"].update({"hs": 1, "min": "63"}); INC["1"] = [g1]
run(60); check("Rueckfall erst bestaetigen", len(S), 1)
run(60); check("aberkannt", txt(S[-1]), [u"TOR ABERKANNT · 1. Bundesliga · 63'", u"Bayern München  1:0  Dortmund", u"Das Tor von Bayern München zählt nicht · Olise, 61' (Elfmeter) · vorher 2:0"])
LIVE["2"].update({"state": "ht", "min": ""}); run(60)
check("Halbzeit", txt(S[-1]), [u"HALBZEIT · Trendyol Süper Lig", u"Galatasaray  0:0  Fenerbahçe"])
plugin.set_cfg("delay", "45"); n = len(S)
LIVE["2"].update({"state": "in", "min": "47", "as": 1}); INC["2"] = []
while not bg.queue:
	run(1)
run(43); check("Verzoegerung: noch nichts", len(S), n)
run(3); check("Verzoegerung: nach 45 s", txt(S[-1]), [u"TOR! · Trendyol Süper Lig · 47'", u"Galatasaray  0:1  Fenerbahçe", u""])
plugin.set_cfg("delay", "0"); run(60); n = len(S)
FINAL.append(ev("1", u"Bayern München", u"Dortmund", 1, 0, "post", "")); del LIVE["1"]
run(60); check("Endstand, wenn das Spiel aus der Liste faellt", txt(S[-1]), [u"ENDSTAND · 1. Bundesliga", u"Bayern München  1:0  Dortmund"])
run(120); check("Endstand nur einmal", len(S), n + 1)
plugin.set_cfg("breaks", "off"); n = len(S)
LIVE["2"].update({"state": "ht"}); run(60); check("Halbzeit abgeschaltet", len(S), n)
# Menue offen: Meldung wartet hoechstens 30 s
Session.current_dialog = None; LIVE["2"].update({"state": "in", "as": 2}); run(120)
check("nicht ueber ein Menue", len(S), n); Session.current_dialog = IB.instance; run(60); check("und nicht verspaetet", len(S), n)
# Quelle wechselt: neue Nummern melden nichts, danach Tore mit Schuetze aus ESPN
SRC[0] = "espn"; LIVE.clear(); LIVE["espn9"] = ev("espn9", u"Galatasaray", u"Fenerbahçe", 0, 2, mn="70", ut="turkey/super-lig", inc=[]); run(60)
check("Quellenwechsel meldet nichts", len(S), n)
LIVE["espn9"].update({"hs": 1, "min": "71", "inc": [{"side": 1, "min": u"71", "sort": 1, "type": "og", "name": u"B. Özer"}]}); run(60)
check("ESPN: Tor", txt(S[-1])[1], u"Galatasaray  1:2  Fenerbahçe")
plugin.set_cfg("breaks", "on"); plugin.set_cfg("lang", "tr"); POST.append(ev("espn9", u"Galatasaray", u"Fenerbahçe", 1, 2, "post", "", ut="turkey/super-lig")); LIVE.clear(); run(60)
check("Endstand tuerkisch", txt(S[-1]), [u"MAÇ SONU · Trendyol Süper Lig" if "Trendyol" in S[-1]["kind"].t else u"MAÇ SONU · Süper Lig", u"Galatasaray  1:2  Fenerbahçe"])
# echte ESPN-Antwort: Eigentor zaehlt fuer die richtige Seite
d = json.load(open(os.path.join(ROOT, "samples/espn_sb_uefa.champions_20261021.json"), encoding="utf-8"))
for x in d["events"]:
	e = data.parse_espn_event(x, "x")
	if e["state"] == "post":
		c = [len([g for g in e["inc"] if g["side"] == s]) for s in (1, 2)]
		if c != [e["hs"], e["as"]]:
			check("ESPN-Torliste %s" % e["h"], c, [e["hs"], e["as"]])
print("ok  ESPN-Torlisten passen zum Stand")
# alle Sprachen: Texte und Platzhalter vorhanden
for l in ["de", "tr"] + texts.LANG_ORDER:
	plugin.set_cfg("lang", l)
	for k in (ticker.GOAL, ticker.REVOKED, ticker.HALF, ticker.END):
		nn = ticker.Notice(k, [ev("1", "A", "B", 1, 0)] * 8, "h", (2, 0)); nn.who = ("X", "3", "og")
		assert len(plugin.notice_texts(nn)[1]) == 6
	assert texts.text_for(l, "tkDelay") % "30 s"
# Einstellungen passen auf eine Seite (20 Zeilen)
sk = plugin.SkorText.__new__(plugin.SkorText); sk.set_sel = 4; sk.tick_sel = 0; sk.cols = 60; sk.page = 900; sk.children = {}
for pg in (900, 150):
	sk.page = pg
	for l in ("de", "en"):
		plugin.set_cfg("lang", l)
		n = len(sk.subpages()[0]["lines"])
		assert n <= 20, (pg, l, n)
bad = [m for m in LOG if "Tor-Ticker: %r" in m or "Tor-Fenster" in m or "Error" in m]
check("keine Fehler im Logbuch", bad, [])
