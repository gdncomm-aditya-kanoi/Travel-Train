"""Send one email for every reminder dated tomorrow (Sri Lanka / India time, UTC+5:30).

Needs three environment variables (GitHub Actions secrets): MAIL_USERNAME, MAIL_PASSWORD (a Gmail app password), MAIL_TO.
Options: --date YYYY-MM-DD  pretend today is that date, --dry-run  print instead of sending.
"""
import json, os, sys, smtplib, datetime as D
from email.message import EmailMessage

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IST = D.timezone(D.timedelta(hours=5, minutes=30))
args = sys.argv[1:]
dry = '--dry-run' in args
today = D.datetime.now(IST).date()
if '--date' in args:
    today = D.date.fromisoformat(args[args.index('--date') + 1])
tomorrow = today + D.timedelta(days=1)
items = json.load(open(os.path.join(R, '_data', 'reminders.json'), encoding='utf-8'))
due = [i for i in items if D.datetime.fromisoformat(i['at']).astimezone(IST).date() == tomorrow]
if not due:
    print('Nothing due on', tomorrow)
    sys.exit(0)
lines = []
for i in due:
    lines.append('%s\n%s%s%s\n' % (i['title'].upper(), i['when'] + '\n', i['detail'] + '\n', (i['link'] + '\n') if i.get('link') else ''))
body = 'Sri Lanka trip, 13 to 21 March 2027. Due tomorrow (%s):\n\n%s\nAll dates are on the Reminders page of the Travel Train site.\n' % (tomorrow.strftime('%a %-d %b %Y'), '\n'.join(lines))
subject = 'Sri Lanka reminder tomorrow: ' + '; '.join(i['title'] for i in due)[:150]
if dry:
    print('Subject:', subject); print(body); sys.exit(0)
msg = EmailMessage()
msg['Subject'] = subject
msg['From'] = os.environ['MAIL_USERNAME']
msg['To'] = os.environ['MAIL_TO']
msg.set_content(body)
with smtplib.SMTP_SSL('smtp.gmail.com', 465) as s:
    s.login(os.environ['MAIL_USERNAME'], os.environ['MAIL_PASSWORD'])
    s.send_message(msg)
print('Sent', len(due), 'reminder(s) for', tomorrow)
