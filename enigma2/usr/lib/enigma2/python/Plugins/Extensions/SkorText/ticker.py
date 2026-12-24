# -*- coding: utf-8 -*-
# Tor-Ticker im Fernsehbild: was hat sich seit der letzten Abfrage geaendert? (ohne Enigma, damit es sich testen laesst)
# Tor, aberkanntes Tor, Halbzeit, Endstand - wie der Liveticker im Aze-IPTV-Player.
from __future__ import absolute_import, division

GOAL, REVOKED, HALF, END = "goal", "revoked", "half", "end"


class Notice(object):
	"""Eine Meldung. Tor/aberkannt: ein Spiel, side = "h"/"a"/None (unklar), was = Stand vorher. Halbzeit/Ende: alle Spiele zusammen."""
	def __init__(self, kind, events, side=None, was=None):
		self.kind = kind
		self.events = [dict(e) for e in events]
		self.side = side
		self.was = was
		self.who = None      # (Name, Minute, Art) des Torschuetzen
		self.due = 0

	@property
	def event(self):
		return self.events[0]


def _score(e):
	return None if e.get("hs") is None or e.get("as") is None else (e["hs"], e["as"])


class Tracker(object):
	"""Merkt sich den Stand je Spiel. Unbekannte Spiele (erste Abfrage) melden nichts. Faellt ein Stand zurueck, wird erst
	bei der naechsten Abfrage gemeldet (die Quelle wackelt manchmal kurz) - zur Pause und nach dem Ende sofort."""
	def __init__(self):
		self.known = {}

	def reset(self):
		self.known = {}

	def missing(self, events):
		"""Spiele, die liefen und in der neuen Live-Liste fehlen (wahrscheinlich zu Ende)."""
		ids = set(e["id"] for e in events)
		out = []
		for i, s in self.known.items():
			if i in ids:
				s["gone"] = 0
			elif s["live"] and s["gone"] < 3:   # nicht endlos nachfragen
				s["gone"] += 1
				out.append(s["e"])
		return out

	def forget(self, eid):
		self.known.pop(eid, None)

	def update(self, events):
		out, half, end = [], [], []
		for e in events:
			n = _score(e)
			live = e["state"] in ("in", "ht")
			s = self.known.get(e["id"])
			if s is None:
				self.known[e["id"]] = {"score": n or (0, 0), "state": e["state"], "live": live, "drop": None, "gone": 0, "e": dict(e)}
				continue
			if n is not None:
				o = s["score"]
				if n[0] < o[0] or n[1] < o[1]:
					if s["drop"] == n or e["state"] in ("ht", "post"):
						side = None if (n[0] < o[0] and n[1] < o[1]) else ("h" if n[0] < o[0] else "a")
						out.append(Notice(REVOKED, [e], side, o))
						if n[0] > o[0] or n[1] > o[1]:   # zugleich ein Tor auf der anderen Seite
							out.append(Notice(GOAL, [e], "h" if n[0] > o[0] else "a", o))
						s["score"], s["drop"] = n, None
					else:
						s["drop"] = n
				else:
					s["drop"] = None
					if n != o:
						side = None if (n[0] > o[0] and n[1] > o[1]) else ("h" if n[0] > o[0] else "a")
						out.append(Notice(GOAL, [e], side, o))
						s["score"] = n
			if s["live"] and s["state"] != "ht" and e["state"] == "ht":
				half.append(e)
			if s["live"] and e["state"] == "post":
				end.append(e)
			s["state"], s["live"], s["e"] = e["state"], live, dict(e)
		if half:
			out.append(Notice(HALF, half))
		if end:
			out.append(Notice(END, end))
		return out


def goals_of(inc):
	return [x for x in inc or [] if x["type"] in ("goal", "pen", "og")]


def scorer(inc, side):
	"""letztes Tor der Seite aus der Torliste -> (Name, Minute, Art)"""
	nm = {"h": 1, "a": 2}.get(side)
	lst = [x for x in goals_of(inc) if nm is None or x["side"] == nm]
	return (lst[-1]["name"], lst[-1]["min"], lst[-1]["type"]) if lst and lst[-1]["name"] != u"?" else None


def revoked(before, now, side):
	"""Welches Tor zaehlt nicht mehr? Torliste vorher minus jetzt; None = nicht feststellbar."""
	left = goals_of(before)
	for x in goals_of(now):
		for i in range(len(left) - 1, -1, -1):
			if left[i]["side"] == x["side"] and left[i]["name"] == x["name"]:
				del left[i]
				break
	return scorer(left, side)


def complete(inc, e):
	"""kennt die Torliste schon alle Tore des Stands?"""
	s = _score(e)
	return inc is not None and s is not None and len(goals_of(inc)) >= s[0] + s[1]


def show_ms(n):
	if n.kind == REVOKED:
		return 12000
	return max(10000, min(18000, 8000 + 2000 * len(n.events)))
