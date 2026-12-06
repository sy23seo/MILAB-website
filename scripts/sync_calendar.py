"""Sync only public event names and times from the existing MILAB Google Calendar."""
import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo
from icalendar import Calendar
import recurring_ical_events

URL = "https://calendar.google.com/calendar/ical/qight2sirf817jb7qfhot30o24%40group.calendar.google.com/public/basic.ics"
KST = ZoneInfo("Asia/Seoul")
now = datetime.now(KST)
window_start = now.date() - timedelta(days=366)
window_end = now.date() + timedelta(days=550)
start = datetime.combine(window_start, datetime.min.time(), KST)
end = datetime.combine(window_end + timedelta(days=1), datetime.min.time(), KST)
with urlopen(Request(URL, headers={"User-Agent": "MILAB public calendar sync"}), timeout=30) as response:
    payload = response.read(12_000_001)
if len(payload) > 12_000_000 or not payload.lstrip().startswith(b"BEGIN:VCALENDAR"):
    raise RuntimeError("Public iCal feed did not return a valid calendar")
calendar = Calendar.from_ical(payload)
events = []
def as_kst(value):
    if value.tzinfo is None:
        value = value.replace(tzinfo=KST)
    return value.astimezone(KST)
for event in recurring_ical_events.of(calendar).between(start, end):
    if str(event.get("STATUS", "")).upper() == "CANCELLED":
        continue
    if str(event.get("CLASS", "")).upper() in ("PRIVATE", "CONFIDENTIAL"):
        continue
    title = str(event.get("SUMMARY", "")).strip()
    if not title or "DTSTART" not in event:
        continue
    a = event.decoded("DTSTART")
    z = event.decoded("DTEND") if "DTEND" in event else a + (event.decoded("DURATION") if "DURATION" in event else timedelta(days=1) if type(a) is date else timedelta(0))
    all_day = type(a) is date
    if all_day:
        last = max(a, z - timedelta(days=1))
        item = {"title": title, "allDay": True, "start": a.isoformat(), "end": z.isoformat(), "startDay": a.isoformat(), "endDay": last.isoformat()}
    else:
        a, z = as_kst(a), as_kst(z)
        last = max(a, z - timedelta(microseconds=1)).date()
        item = {"title": title, "allDay": False, "start": a.isoformat(), "end": z.isoformat(), "startDay": a.date().isoformat(), "endDay": last.isoformat()}
    events.append(item)
events = sorted({json.dumps(e, ensure_ascii=False, sort_keys=True): e for e in events}.values(), key=lambda e: (e["start"], e["title"]))
path = Path("assets/calendar/events.json")
path.parent.mkdir(parents=True, exist_ok=True)
data = {"schema": 1, "timezone": "Asia/Seoul", "windowStart": window_start.isoformat(), "windowEnd": window_end.isoformat(), "events": events}
if path.exists():
    old = json.loads(path.read_text(encoding="utf-8"))
    stamp = old.pop("updatedAt", None)
    if old == data and stamp and datetime.now(timezone.utc) - datetime.fromisoformat(stamp) < timedelta(hours=24):
        print("Calendar unchanged")
        raise SystemExit(0)
data["updatedAt"] = datetime.now(timezone.utc).isoformat()
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Synced {len(events)} public occurrences")
