"""Build assets/plans/sri-lanka-reminders.ics from _data/reminders.json (each event has an alert 1 day before)."""
import json, datetime as D, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
items = json.load(open(os.path.join(R, '_data', 'reminders.json'), encoding='utf-8'))
UTC = D.timezone.utc
def fmt(d): return d.astimezone(UTC).strftime('%Y%m%dT%H%M%SZ')
def esc(s): return s.replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,').replace('\n', '\\n')
out = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Travel Train//Sri Lanka reminders//EN', 'CALSCALE:GREGORIAN', 'X-WR-CALNAME:Sri Lanka 2027 reminders']
for i in items:
    s = D.datetime.fromisoformat(i['at'])
    e = s + D.timedelta(minutes=30)
    desc = i['detail'] + ((' ' + i['link']) if i.get('link') else '')
    out += ['BEGIN:VEVENT', 'UID:%s@travel-train-sri-lanka' % i['id'], 'DTSTAMP:20261209T000000Z', 'DTSTART:' + fmt(s), 'DTEND:' + fmt(e),
            'SUMMARY:' + esc(i['title']), 'DESCRIPTION:' + esc(desc)]
    for act in ('DISPLAY', 'EMAIL'):
        out += ['BEGIN:VALARM', 'ACTION:' + act, 'TRIGGER:-P1D', 'DESCRIPTION:' + esc(i['title']), 'SUMMARY:' + esc(i['title']), 'END:VALARM']
    out.append('END:VEVENT')
out.append('END:VCALENDAR')
open(os.path.join(R, 'assets', 'plans', 'sri-lanka-reminders.ics'), 'w', encoding='utf-8', newline='').write('\r\n'.join(out) + '\r\n')
print(len(items), 'events')
