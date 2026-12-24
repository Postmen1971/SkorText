# -*- coding: utf-8 -*-
from __future__ import absolute_import
import io
import json
import os

TXT = {
	"de": {
		"overview": u"Übersicht", "results": u"Ergebnisse", "table": u"Tabelle", "liveTable": u"Live-Tabelle",
		"md": u"%d. Spieltag", "live": u"Live", "allLive": u"Alle Live-Spiele", "help": u"Bedienung",
		"settings": u"Einstellungen", "noLive": u"Zurzeit keine Live-Spiele", "ht": u"HZ", "ft": u"Ende",
		"pp": u"Abg.", "goal": u"TOR!", "revoked": u"TOR ABERKANNT", "half": u"HALBZEIT", "end": u"ENDSTAND", "notValid": u"Das Tor von %s zählt nicht", "notValid0": u"Ein Tor zählt nicht",
		"before": u"vorher %s", "ownGoal": u"Eigentor", "penalty": u"Elfmeter", "andMore": u"und %d weitere", "tkDelay": u"Verzögerung: %s · ändern unter Einstellungen (900)", "club": u"Verein", "pl": u"Pl", "sp": u"Sp", "w": u"S", "d": u"U",
		"l": u"N", "goals": u"Tore", "diff": u"Diff", "pts": u"Pkt",
		"fast": [u"Deutschland", u"Türkei", u"Europa", u"LIVE"],
		"days": [u"Mo", u"Di", u"Mi", u"Do", u"Fr", u"Sa", u"So"],
		"notfound": u"Seite %d nicht vorhanden", "stand": u"Stand",
		"cDE": u"DEUTSCHLAND", "cTR": u"TÜRKEI", "cEU": u"EUROPA",
		"openHint": u"▲▼◄► wählen · OK öffnen", "home": u"0 / EXIT = Übersicht",
		"exitAgain": u"Übersicht · EXIT nochmal = Fernsehbild",
		"mixOn": u"Mix an", "mixOff": u"Mix aus", "setHint": u"▲▼ wählen · ◄► ändern · EXIT zurück", "lselRow": u"Ligen auswählen", "lselOpen": u"öffnen (%d eingeblendet)", "lselInfo": u"Was auf der Hauptseite stehen soll – mit OK Haken setzen oder entfernen.",
		"lselHead": u"Haken = auf der Hauptseite eingeblendet", "lselHint": u"▲▼ wählen · OK Haken an/aus · EXIT zurück", "lselMore": u"weitere",
		"lselOn": u"Eingeblendet", "lselOff": u"Ausgeblendet", "cEUx": u"Weitere Ligen Europas",
		"loading": u"Lade Daten …", "noData": u"Keine Daten erreichbar.",
		"noData2": u"Internetverbindung und Uhrzeit des Receivers prüfen.",
		"noGames": u"Keine Spiele gefunden.", "noTable": u"Keine Tabelle verfügbar.",
		"ticker": u"Tor-Ticker", "tkOn": u"AN", "tkOff": u"AUS",
		"tk1": u"Ist der Ticker an, erscheint beim Fernsehen", "tk2": u"unten links ein kleines Fenster: Tor mit Schütze,",
		"tk3": u"aberkannte Tore, Halbzeit und Endstand.",
		"tkHint": u"▲▼ wählen · OK = übernehmen + Fernsehbild", "tkOffMsg": u"Tor-Ticker aus",
		"source": u"Daten: LiveScore, FuPa, ESPN",
		"mdNow": u"(aktuell)", "mdBrowse": u"Spieltag", "noMore": u"Kein weiterer Spieltag",
		"cNEWS": u"HABERLER", "cNEWSde": u"NACHRICHTEN", "newsHint": u"▲▼ wählen · OK lesen · ◄► Rubrik",
		"dlRow": u"Android-App laden: Downloader-Code %s  (aftv.news/%s)",
		"cNAT": u"LÄNDERSPIELE", "cRANK": u"RANGLISTEN", "cMORE": u"WEITERES", "more": u"▼ mehr: Länderspiele, Ranglisten",
		"ardRow": u"ARD Text (Videotext online)", "ardLoad": u"ARD Text wird geladen …", "ardErr": u"ARD-Seite %s nicht erreichbar", "ardHint": u"▲▼ Seitenzahl wählen · OK öffnen · ◄► blättern · EXIT zurück",
		"fav": u"Mein Verein", "today": u"Heute", "tv": u"Heute im TV", "tvHint": u"▲▼ Spiel · OK Sender · EXIT zu", "tvNone": u"keine Sender bekannt", "yesterday": u"Gestern", "tomorrow": u"Morgen", "dayHint": u"◄► Tag wechseln",
		"last": u"Letzte Spiele", "next": u"Nächste Spiele", "noFav": u"Kein Lieblingsverein gewählt.",
		"noFav2": u"Unter MENU → Einstellungen (900) auswählen.", "place": u"Platz",
		"scorers": u"Torschützen", "noDet": u"Keine Details verfügbar", "detHint": u"OK = Tabelle · ▲▼ blättern",
		"pen": u"E", "og": u"ET", "rkFifa": u"FIFA-Weltrangliste", "rkUefa": u"UEFA-Länderwertung", "rkClub": u"UEFA-Klubwertung",
		"points": u"Punkte", "season": u"Saison", "nation": u"Land", "rkHint": u"◄► Rangliste · ▲▼ blättern", "asOf": u"Stand",
		"noMatches": u"Keine Spiele an diesem Tag.", "nlHint": u"◄► ▲▼ nächste Gruppe", "natEU": u"Länderspiele Europa",
		"helpOpen": u"OK = öffnen", "updRow": u"Update suchen", "updOpen": u"OK = jetzt prüfen",
		"updInfo": u"Neue Version von GitHub laden und installieren. Installiert:", "updNone": u"SkorText ist aktuell",
		"updAsk": u"Neue Version %s gefunden (installiert: %s).\nJetzt herunterladen und installieren?", "updLoad": u"Update %s wird installiert …",
		"updDone": u"SkorText %s ist installiert.\nOberfläche jetzt neu starten?", "updErr": u"Update fehlgeschlagen", "helpInfo": u"Alle Tasten und Seiten auf einen Blick (auch mit INFO).",
		"articleHint": u"▲▼ / ◄► nächste Meldung · OK / EXIT zurück",
		"helpRows": [
			(u"TEXT lang", u"SkorText starten (aus dem TV-Bild)"), (u"TEXT kurz", u"im SkorText: Mix an/aus"),
			(u"◄ ►", u"Liga wechseln"), (u"OK", u"Ergebnisse ⇄ Tabelle"), (u"▲ ▼", u"Ergebnisse: Spieltag vor/zurück"),
			(u"ROT", u"Deutschland (200)"), (u"GRÜN", u"Türkei (300)"), (u"GELB", u"Europa (400)"),
			(u"BLAU", u"Alle Live-Spiele (500)"), (u"0–9", u"Seite direkt, z. B. 301"),
			(u"0", u"sofort zur Übersicht (100)"), (u"150", u"Tor-Ticker im TV-Bild an/aus"),
			(u"320 / 322", u"2. Lig: Beyaz / Kırmızı Grup"), (u"295 / 305", u"DFB-Pokal / Türkiye Kupası"),
			(u"510", u"Heute: alle Spiele des Tages (◄► Tag)"),
			(u"520", u"Heute im TV: ▲▼ Spiel, OK zeigt alle Sender (liveonsat.com)"),
			(u"110", u"Mein Verein"), (u"470", u"Länderspiele Europa: NL / EM- / WM-Quali (◄►)"), (u"480–484", u"Ranglisten: FIFA, UEFA-Länder, UEFA-Klubs"),
			(u"600–660", u"Nachrichten (türkisch oder deutsch, siehe Einstellungen) · türk.: 650/660 Kahramanmaraş"),
			(u"EXIT", u"Übersicht, nochmal EXIT = TV"), (u"MENU", u"Einstellungen (900)"),
			(u"INFO", u"diese Hilfe (190)"), (u"CH+ / CH−", u"nächste / vorige Seite")],
	},
	"tr": {
		"overview": u"Genel Bakış", "results": u"Sonuçlar", "table": u"Puan Durumu", "liveTable": u"Canlı Puan Durumu",
		"md": u"%d. Hafta", "live": u"Canlı", "allLive": u"Tüm Canlı Maçlar", "help": u"Kullanım",
		"settings": u"Ayarlar", "noLive": u"Şu an canlı maç yok", "ht": u"İY", "ft": u"MS",
		"pp": u"Ert.", "goal": u"GOL!", "revoked": u"GOL İPTAL", "half": u"İLK YARI", "end": u"MAÇ SONU", "notValid": u"%s golü geçersiz", "notValid0": u"Bir gol geçersiz",
		"before": u"önce %s", "ownGoal": u"kendi kalesine", "penalty": u"penaltı", "andMore": u"ve %d maç daha", "tkDelay": u"Gecikme: %s · Ayarlar (900) altından değiştir", "club": u"Takım", "pl": u"S", "sp": u"O", "w": u"G", "d": u"B",
		"l": u"M", "goals": u"Gol", "diff": u"Av", "pts": u"P",
		"fast": [u"Almanya", u"Türkiye", u"Avrupa", u"CANLI"],
		"days": [u"Pzt", u"Sal", u"Çar", u"Per", u"Cum", u"Cmt", u"Paz"],
		"notfound": u"Sayfa %d yok", "stand": u"Güncel",
		"cDE": u"ALMANYA", "cTR": u"TÜRKİYE", "cEU": u"AVRUPA",
		"openHint": u"▲▼◄► seç · OK aç", "home": u"0 / EXIT = Genel Bakış",
		"exitAgain": u"Genel Bakış · tekrar EXIT = TV",
		"mixOn": u"Mix açık", "mixOff": u"Mix kapalı", "setHint": u"▲▼ seç · ◄► değiştir · EXIT geri", "lselRow": u"Ligleri seç", "lselOpen": u"aç (%d görünür)", "lselInfo": u"Ana sayfada ne görünsün – OK ile işaretle veya kaldır.",
		"lselHead": u"İşaretli = ana sayfada görünür", "lselHint": u"▲▼ seç · OK işaret aç/kapa · EXIT geri", "lselMore": u"devamı",
		"lselOn": u"Gösteriliyor", "lselOff": u"Gizlendi", "cEUx": u"Diğer Avrupa ligleri",
		"loading": u"Veriler yükleniyor …", "noData": u"Veri alınamadı.",
		"noData2": u"İnternet bağlantısını ve alıcının saatini kontrol et.",
		"noGames": u"Maç bulunamadı.", "noTable": u"Puan durumu yok.",
		"ticker": u"Gol Bildirimi", "tkOn": u"AÇIK", "tkOff": u"KAPALI",
		"tk1": u"Açıksa TV izlerken sol altta küçük pencere:", "tk2": u"golü atan, iptal edilen goller,",
		"tk3": u"devre arası ve maç sonu.",
		"tkHint": u"▲▼ seç · OK = kaydet + TV", "tkOffMsg": u"Gol bildirimi kapalı",
		"source": u"Veri: LiveScore, FuPa, ESPN",
		"mdNow": u"(güncel)", "mdBrowse": u"Hafta", "noMore": u"Başka hafta yok",
		"cNEWS": u"HABERLER", "cNEWSde": u"HABERLER (ALMANCA)", "newsHint": u"▲▼ seç · OK oku · ◄► kategori",
		"dlRow": u"Android uygulaması: Downloader kodu %s  (aftv.news/%s)",
		"cNAT": u"MİLLİ MAÇLAR", "cRANK": u"SIRALAMALAR", "cMORE": u"DİĞER", "more": u"▼ devamı: Milli maçlar, sıralamalar",
		"ardRow": u"ARD Text (Almanca teletext)", "ardLoad": u"ARD Text yükleniyor …", "ardErr": u"ARD sayfası %s açılamadı", "ardHint": u"▲▼ sayfa no. seç · OK aç · ◄► sayfa çevir · EXIT geri",
		"fav": u"Takımım", "today": u"Bugün", "tv": u"Bugün TV'de", "tvHint": u"▲▼ maç · OK kanallar · EXIT kapat", "tvNone": u"kanal bilgisi yok", "yesterday": u"Dün", "tomorrow": u"Yarın", "dayHint": u"◄► gün değiştir",
		"last": u"Son maçlar", "next": u"Sıradaki maçlar", "noFav": u"Favori takım seçilmedi.",
		"noFav2": u"MENU → Ayarlar (900) altından seç.", "place": u"Sıra",
		"scorers": u"Goller", "noDet": u"Ayrıntı yok", "detHint": u"OK = Puan durumu · ▲▼ sayfa",
		"pen": u"P", "og": u"KK", "rkFifa": u"FIFA Dünya Sıralaması", "rkUefa": u"UEFA Ülke Puanı", "rkClub": u"UEFA Kulüp Puanı",
		"points": u"Puan", "season": u"Sezon", "nation": u"Ülke", "rkHint": u"◄► sıralama · ▲▼ sayfa", "asOf": u"Güncel",
		"noMatches": u"Bu gün maç yok.", "nlHint": u"◄► ▲▼ sonraki grup", "natEU": u"Avrupa milli maçları",
		"helpOpen": u"OK = aç", "updRow": u"Güncelleme ara", "updOpen": u"OK = şimdi kontrol et",
		"updInfo": u"GitHub'dan yeni sürümü indir ve kur. Kurulu:", "updNone": u"SkorText güncel",
		"updAsk": u"Yeni sürüm %s bulundu (kurulu: %s).\nŞimdi indirip kurulsun mu?", "updLoad": u"Güncelleme %s kuruluyor …",
		"updDone": u"SkorText %s kuruldu.\nArayüz şimdi yeniden başlatılsın mı?", "updErr": u"Güncelleme başarısız", "helpInfo": u"Tüm tuşlar ve sayfalar (INFO ile de açılır).",
		"articleHint": u"▲▼ / ◄► sonraki haber · OK / EXIT geri",
		"helpRows": [
			(u"TEXT uzun", u"SkorText'i başlat (TV'den)"), (u"TEXT kısa", u"SkorText'te: Mix aç/kapa"),
			(u"◄ ►", u"Lig değiştir"), (u"OK", u"Sonuçlar ⇄ Puan Durumu"), (u"▲ ▼", u"Sonuçlar: önceki/sonraki hafta"),
			(u"KIRMIZI", u"Almanya (200)"), (u"YEŞİL", u"Türkiye (300)"), (u"SARI", u"Avrupa (400)"),
			(u"MAVİ", u"Tüm canlı maçlar (500)"), (u"0–9", u"Sayfaya git, örn. 301"),
			(u"0", u"hemen Genel Bakış (100)"), (u"150", u"TV'de gol bildirimi aç/kapa"),
			(u"320 / 322", u"2. Lig: Beyaz / Kırmızı Grup"), (u"295 / 305", u"Almanya Kupası / Türkiye Kupası"),
			(u"510", u"Bugün: günün tüm maçları (◄► gün)"),
			(u"520", u"Bugün TV'de: maç başına kanallar (liveonsat.com)"),
			(u"110", u"Takımım"), (u"470", u"Avrupa milli maçlar: UL / EURO / DK eleme (◄►)"), (u"480–484", u"Sıralamalar: FIFA, UEFA ülke, UEFA kulüp"),
			(u"600–660", u"Haberler (Türkçe veya Almanca, bkz. Ayarlar) · 650/660 Kahramanmaraş"),
			(u"EXIT", u"Genel Bakış, tekrar EXIT = TV"), (u"MENU", u"Ayarlar (900)"),
			(u"INFO", u"bu yardım (190)"), (u"CH+ / CH−", u"sonraki / önceki sayfa")],
	},
}

# Einstellungen: Schluessel, Beschriftung, Auswahl [(wert, de, tr)]
SETTINGS = [
	("startkey", (u"Starttaste", u"Başlatma tuşu"), [
		("text_long", u"TEXT lang", u"TEXT uzun"), ("help", u"HELP", u"HELP"),
		("blue_long", u"BLAU lang", u"MAVİ uzun"), ("ext", u"Nur Erweiterungen", u"Sadece Eklentiler")],
		(u"Vom Fernsehbild direkt starten, gilt sofort.", u"TV'den doğrudan başlat, hemen geçerli.")),
	("startpage", (u"Startseite", u"Açılış sayfası"), [
		("100", u"100 Übersicht", u"100 Genel Bakış"), ("500", u"500 Live", u"500 Canlı"),
		("200", u"200 1. Bundesliga", u"200 Bundesliga"), ("300", u"300 Süper Lig", u"300 Süper Lig")],
		(u"Welche Seite nach dem Start erscheint.", u"Başlatınca açılan sayfa.")),
	("fav", (u"Lieblingsverein", u"Favori takım"), [
		("", u"– keiner –", u"– yok –"), ("VfB Stuttgart", u"VfB Stuttgart", u"VfB Stuttgart"),
		("Stuttgarter Kickers", u"Stuttgarter Kickers", u"Stuttgarter Kickers"),
		("Großaspach", u"SG Sonnenhof Großaspach", u"SG Sonnenhof Großaspach"),
		("Göppinger", u"1. Göppinger SV", u"1. Göppinger SV"),
		("Bayern München", u"FC Bayern München", u"FC Bayern München"),
		("Dortmund", u"Borussia Dortmund", u"Borussia Dortmund"),
		("Galatasaray", u"Galatasaray", u"Galatasaray"), ("Fenerbahçe", u"Fenerbahçe", u"Fenerbahçe"),
		("Beşiktaş", u"Beşiktaş", u"Beşiktaş"), ("Trabzonspor", u"Trabzonspor", u"Trabzonspor"),
		("Başakşehir", u"Başakşehir", u"Başakşehir")],
		(u"Wird in Ergebnissen und Tabellen markiert.", u"Sonuç ve tabloda işaretlenir.")),
	("alarm", (u"Tor-Ticker im TV (150)", u"TV'de gol bildirimi (150)"), [
		("off", u"Aus", u"Kapalı"), ("all", u"Alle Live-Spiele", u"Tüm canlı maçlar"),
		("top", u"Nur 1. Liga DE + TR", u"Sadece Bundesliga + Süper Lig"),
		("fav", u"Nur Lieblingsverein", u"Sadece favori takım")],
		(u"Kleines Tor-Fenster unten links beim Fernsehen.", u"TV izlerken sol altta gol penceresi.")),
	("delay", (u"Tor-Ticker: Verzögerung", u"Gol bildirimi: gecikme"), [
		("0", u"keine", u"yok")] + [(_s, u"%s s" % _s, u"%s sn" % _s) for _s in ("10", "20", "30", "45", "60", "75", "90", "120")],
		(u"Dein Bild läuft hinterher? Dann kommt das Tor-Fenster erst nach dem Tor.", u"Yayın geriden mi geliyor? Gol penceresi golden önce çıkmasın diye.")),
	("breaks", (u"Tor-Ticker: Halbzeit + Ende", u"Gol bildirimi: devre + son"), [
		("on", u"Anzeigen", u"Göster"), ("off", u"Aus", u"Kapalı")],
		(u"Zeigt auch den Stand zur Pause und am Ende.", u"Devre arası ve maç sonu skorunu da gösterir.")),
	("refresh", (u"Aktualisierung", u"Güncelleme"), [
		("60", u"alle 60 s", u"60 sn'de bir"), ("30", u"alle 30 s", u"30 sn'de bir"),
		("120", u"alle 120 s", u"120 sn'de bir")],
		(u"Wie oft neue Daten geholt werden.", u"Verilerin ne sıklıkla çekileceği.")),
	("rotate", (u"Unterseiten blättern", u"Alt sayfa çevirme"), [
		("man", u"Manuell (▲▼)", u"Manuel (▲▼)"), ("10", u"Automatisch alle 10 s", u"10 sn'de bir otomatik")],
		(u"Bei Gruppen (2./3. Lig) und langen Seiten.", u"Gruplarda ve uzun sayfalarda.")),
	("bg", (u"Hintergrund", u"Arka plan"), [
		("black", u"Schwarz (klassisch)", u"Siyah (klasik)"), ("navy", u"Dunkelblau", u"Lacivert"),
		("mix", u"Durchsichtig (Mix)", u"Şeffaf (Mix)")],
		(u"TEXT kurz schaltet Mix auch direkt um.", u"TEXT kısa ile Mix açılır/kapanır.")),
	("lang", (u"Sprache / Dil", u"Dil / Sprache"), [
		("de", u"Deutsch", u"Deutsch"), ("tr", u"Türkçe", u"Türkçe")],
		(u"Sprache der Seiten.", u"Sayfa dili.")),
	("style", (u"Stil / Optik", u"Görünüm"), [
		("tt", u"Videotext (klassisch)", u"Teletext (klasik)"), ("modern", u"Modern (wie Webseite)", u"Modern (web sitesi gibi)")],
		(u"Wird sofort umgeschaltet – einfach vergleichen.", u"Hemen değişir – karşılaştırabilirsin.")),
	("autoupd", (u"Auto-Update", u"Otomatik güncelleme"), [
		("on", u"Beim Start prüfen", u"Açılışta kontrol et"), ("off", u"Aus", u"Kapalı")],
		(u"Sucht beim Start auf GitHub nach einer neuen Version.", u"Açılışta GitHub'da yeni sürüm arar.")),
	("news", (u"Nachrichten (600)", u"Haberler (600)"), [
		("tr", u"Türkisch (TRT, AA)", u"Türkçe (TRT, AA)"), ("de", u"Deutsch (tagesschau, kicker)", u"Almanca (tagesschau, kicker)")],
		(u"Türkische oder deutsche Schlagzeilen, Welt, Sport … auf den Seiten 600 ff.", u"600 ve sonrası: Türkçe veya Almanca manşet, dünya, spor …")),
]
DL_CODE = u"5694507"   # Downloader-Code fuer die Android-App (aftv.news/5694507)


# ---------------- weitere Sprachen ----------------
# Englisch, Franzoesisch, Spanisch, Italienisch, Schwedisch, Daenisch, Norwegisch - gemeinsam mit der Android-App
# (app/src/main/assets/www/sprachen.js, beim Bauen als sprachen.json hierher kopiert). Fehlt ein Text: Englisch, sonst Deutsch.
def _load_extra():
	try:
		p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sprachen.json")
		with io.open(p, "rb") as f:
			d = json.loads(f.read().decode("utf-8"))
		return d if isinstance(d, dict) else {}
	except Exception:
		return {}


XS = _load_extra()
LANG_ORDER = [l for l in XS.get("order", []) if isinstance(XS.get(l), dict)]
for _l in LANG_ORDER:
	_src = XS[_l].get("txt", {})
	_t = dict((k, v) for k, v in _src.items() if not k.startswith("e2_"))
	# e2_... = Fassung fuer die GigaBlue (EXIT/MENU-Tasten statt ZURUECK)
	_t.update(dict((k[3:], v) for k, v in _src.items() if k.startswith("e2_")))
	if "helpRows" in _t:
		_t["helpRows"] = [tuple(r) for r in _t["helpRows"]]
	TXT[_l] = _t
for _k, _lbl, _opts, _info in SETTINGS:
	if _k == "lang":
		for _l in LANG_ORDER:
			_n = XS.get("names", {}).get(_l, _l)
			_opts.append((_l, _n, _n))

# Meldungen aus dem Datenmodul, die bisher auch auf Tuerkisch deutsch waren
TR_TX = {
	u"Datenquelle sperrt den Zugriff (HTTP 403) – neuer Versuch in 5 Min.": u"Veri kaynağı erişimi engelledi (HTTP 403) – 5 dk sonra tekrar",
	u"Liga bei der Datenquelle nicht gefunden": u"Lig veri kaynağında bulunamadı",
	u"Zeitüberschreitung – Internet langsam oder weg": u"Zaman aşımı – internet yavaş veya yok",
	u"Keine Internetverbindung (DNS)": u"İnternet bağlantısı yok (DNS)",
	u"SSL-Fehler – Uhrzeit des Receivers prüfen": u"SSL hatası – alıcının saatini kontrol et",
	u"Keine Länderspiele gefunden": u"Milli maç bulunamadı",
	u"Verl": u"Uz.", u"Elf": u"Pen.", u"Kurs": u"Kur", u"EZB": u"AMB",
	u"Gruppe %s": u"Grup %s", u"TEXT lang → Details": u"TEXT uzun → Detay",
}


def tx(de, tr=None, lang="de"):
	"""Text nach deutschem Original in Sprache lang (tr = tuerkische Fassung daneben)."""
	if lang == "tr":
		return tr if tr is not None else TR_TX.get(de, de)
	if lang == "de" or lang not in XS:
		return de
	d = XS[lang].get("tx", {})
	if de in d:
		return d[de]
	return XS.get("en", {}).get("tx", {}).get(de, de)


def text_for(lang, key):
	"""Seitentext: Sprache, sonst Englisch, sonst Deutsch."""
	for l in (lang, "en", "de"):
		t = TXT.get(l)
		if t is not None and key in t:
			return t[key]
	return u""


# aktuelle Sprache fuer Meldungen aus dem Datenmodul (setzt das Plugin beim Start)
_LANG = [lambda: "de"]


def set_lang_getter(f):
	_LANG[0] = f


def cur_lang():
	try:
		return _LANG[0]()
	except Exception:
		return "de"


def min_txt(m):
	"""Spielminute "Verl" (Verlaengerung) / "Elf" (Elfmeterschiessen) in der eingestellten Sprache."""
	return tx(m, None, cur_lang()) if m in (u"Verl", u"Elf") else (m or u"")


def tr_upper(s):
	"""Grossschreibung mit korrektem i -> İ und ı -> I."""
	return s.replace(u"i", u"İ").replace(u"ı", u"I").upper()


# Laendernamen (LiveScore/FIFA/UEFA liefern englisch) -> (deutsch, tuerkisch)
NATIONS = {
	u"Germany": (u"Deutschland", u"Almanya"), u"Türkiye": (u"Türkei", u"Türkiye"), u"Turkey": (u"Türkei", u"Türkiye"),
	u"Netherlands": (u"Niederlande", u"Hollanda"), u"Greece": (u"Griechenland", u"Yunanistan"), u"Serbia": (u"Serbien", u"Sırbistan"),
	u"France": (u"Frankreich", u"Fransa"), u"Italy": (u"Italien", u"İtalya"), u"Belgium": (u"Belgien", u"Belçika"),
	u"Spain": (u"Spanien", u"İspanya"), u"England": (u"England", u"İngiltere"), u"Portugal": (u"Portugal", u"Portekiz"),
	u"Croatia": (u"Kroatien", u"Hırvatistan"), u"Czechia": (u"Tschechien", u"Çekya"), u"Czech Republic": (u"Tschechien", u"Çekya"),
	u"Denmark": (u"Dänemark", u"Danimarka"), u"Norway": (u"Norwegen", u"Norveç"), u"Wales": (u"Wales", u"Galler"),
	u"Scotland": (u"Schottland", u"İskoçya"), u"Switzerland": (u"Schweiz", u"İsviçre"), u"Slovenia": (u"Slowenien", u"Slovenya"),
	u"North Macedonia": (u"Nordmazedonien", u"Kuzey Makedonya"), u"Georgia": (u"Georgien", u"Gürcistan"), u"Hungary": (u"Ungarn", u"Macaristan"),
	u"Northern Ireland": (u"Nordirland", u"Kuzey İrlanda"), u"Ukraine": (u"Ukraine", u"Ukrayna"), u"Austria": (u"Österreich", u"Avusturya"),
	u"Ireland": (u"Irland", u"İrlanda"), u"Republic of Ireland": (u"Irland", u"İrlanda"), u"Israel": (u"Israel", u"İsrail"), u"Kosovo": (u"Kosovo", u"Kosova"),
	u"Bosnia and Herzegovina": (u"Bosnien-Herzegowina", u"Bosna-Hersek"), u"Poland": (u"Polen", u"Polonya"), u"Romania": (u"Rumänien", u"Romanya"),
	u"Sweden": (u"Schweden", u"İsveç"), u"Albania": (u"Albanien", u"Arnavutluk"), u"Belarus": (u"Belarus", u"Belarus"), u"Finland": (u"Finnland", u"Finlandiya"),
	u"San Marino": (u"San Marino", u"San Marino"), u"Armenia": (u"Armenien", u"Ermenistan"), u"Cyprus": (u"Zypern", u"Kıbrıs Rum Kesimi"),
	u"Latvia": (u"Lettland", u"Letonya"), u"Montenegro": (u"Montenegro", u"Karadağ"), u"Faroe Islands": (u"Färöer", u"Faroe Adaları"),
	u"Kazakhstan": (u"Kasachstan", u"Kazakistan"), u"Moldova": (u"Moldau", u"Moldova"), u"Slovakia": (u"Slowakei", u"Slovakya"),
	u"Bulgaria": (u"Bulgarien", u"Bulgaristan"), u"Estonia": (u"Estland", u"Estonya"), u"Iceland": (u"Island", u"İzlanda"),
	u"Luxembourg": (u"Luxemburg", u"Lüksemburg"), u"Lithuania": (u"Litauen", u"Litvanya"), u"Azerbaijan": (u"Aserbaidschan", u"Azerbaycan"),
	u"Malta": (u"Malta", u"Malta"), u"Andorra": (u"Andorra", u"Andorra"), u"Liechtenstein": (u"Liechtenstein", u"Lihtenştayn"), u"Gibraltar": (u"Gibraltar", u"Cebelitarık"),
	u"Russia": (u"Russland", u"Rusya"),
	u"Argentina": (u"Argentinien", u"Arjantin"), u"Brazil": (u"Brasilien", u"Brezilya"), u"Uruguay": (u"Uruguay", u"Uruguay"), u"Colombia": (u"Kolumbien", u"Kolombiya"),
	u"Ecuador": (u"Ecuador", u"Ekvador"), u"Paraguay": (u"Paraguay", u"Paraguay"), u"Peru": (u"Peru", u"Peru"), u"Chile": (u"Chile", u"Şili"),
	u"Venezuela": (u"Venezuela", u"Venezuela"), u"Bolivia": (u"Bolivien", u"Bolivya"),
	u"USA": (u"USA", u"ABD"), u"United States": (u"USA", u"ABD"), u"Mexico": (u"Mexiko", u"Meksika"), u"Canada": (u"Kanada", u"Kanada"),
	u"Panama": (u"Panama", u"Panama"), u"Costa Rica": (u"Costa Rica", u"Kosta Rika"), u"Jamaica": (u"Jamaika", u"Jamaika"),
	u"Morocco": (u"Marokko", u"Fas"), u"Senegal": (u"Senegal", u"Senegal"), u"Egypt": (u"Ägypten", u"Mısır"), u"Algeria": (u"Algerien", u"Cezayir"),
	u"Tunisia": (u"Tunesien", u"Tunus"), u"Nigeria": (u"Nigeria", u"Nijerya"), u"Cameroon": (u"Kamerun", u"Kamerun"), u"Ghana": (u"Ghana", u"Gana"),
	u"Ivory Coast": (u"Elfenbeinküste", u"Fildişi Sahili"), u"Côte d'Ivoire": (u"Elfenbeinküste", u"Fildişi Sahili"), u"Mali": (u"Mali", u"Mali"),
	u"South Africa": (u"Südafrika", u"Güney Afrika"), u"DR Congo": (u"DR Kongo", u"DK Kongo"), u"Congo DR": (u"DR Kongo", u"DK Kongo"),
	u"Burkina Faso": (u"Burkina Faso", u"Burkina Faso"), u"Cape Verde": (u"Kap Verde", u"Yeşil Burun Adaları"), u"Cabo Verde": (u"Kap Verde", u"Yeşil Burun Adaları"),
	u"Japan": (u"Japan", u"Japonya"), u"South Korea": (u"Südkorea", u"Güney Kore"), u"Korea Republic": (u"Südkorea", u"Güney Kore"),
	u"IR Iran": (u"Iran", u"İran"), u"Iran": (u"Iran", u"İran"), u"Australia": (u"Australien", u"Avustralya"), u"Saudi Arabia": (u"Saudi-Arabien", u"Suudi Arabistan"),
	u"Qatar": (u"Katar", u"Katar"), u"Iraq": (u"Irak", u"Irak"), u"Uzbekistan": (u"Usbekistan", u"Özbekistan"), u"Jordan": (u"Jordanien", u"Ürdün"),
	u"United Arab Emirates": (u"VAE", u"BAE"), u"China PR": (u"China", u"Çin"), u"China": (u"China", u"Çin"), u"New Zealand": (u"Neuseeland", u"Yeni Zelanda"),
}


def nation(name, lang):
	if lang not in ("de", "tr") and lang in XS:
		return XS[lang].get("nations", {}).get(name, name)
	t = NATIONS.get(name)
	if t is None:
		return name
	return t[1] if lang == "tr" else t[0]


# Lieblingsverein -> Seiten der Wettbewerbe, in denen er spielen kann
FAV_LEAGUES = {
	u"VfB Stuttgart": [200, 295, 440, 450, 460], u"Bayern München": [200, 295, 440, 450, 460], u"Dortmund": [200, 295, 440, 450, 460],
	u"Stuttgarter Kickers": [230, 280, 295], u"Großaspach": [230, 280, 295], u"Göppinger": [290],
	u"Galatasaray": [300, 305, 440, 450, 460], u"Fenerbahçe": [300, 305, 440, 450, 460], u"Beşiktaş": [300, 305, 440, 450, 460],
	u"Trabzonspor": [300, 305, 440, 450, 460], u"Başakşehir": [300, 305, 440, 450, 460],
}
