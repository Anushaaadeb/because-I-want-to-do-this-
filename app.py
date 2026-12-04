import html
import random
from datetime import datetime, date, time, timedelta

import pandas as pd
import streamlit as st

try:
    from zoneinfo import ZoneInfo
    _TZ = ZoneInfo("Asia/Kolkata")
except Exception:
    _TZ = None

st.set_page_config(page_title="CARELINK | Assisted Living", page_icon="💙", layout="wide")
S = st.session_state
esc = html.escape


def now():
    return datetime.now(_TZ).replace(tzinfo=None) if _TZ else datetime.now()


def ago(t):
    m = int((now() - t).total_seconds() // 60)
    if m < 1:
        return "just now"
    if m < 60:
        return f"{m} min ago"
    if m < 1440:
        return f"{m // 60} h ago"
    return t.strftime("%d %b")


# ----------------------------- Accessibility styling -----------------------------
SIZES = {"Standard": 18, "Large": 21, "Extra large": 24}
size = SIZES[S.get("text_size", "Standard")]
hc = S.get("high_contrast", False)
pal = dict(ink="#000", bg="#fff", card="#fff", line="#000", brand="#00424A", sub="#000", bw="3px") if hc else \
    dict(ink="#14232B", bg="#F4F7F8", card="#fff", line="#B9C6CC", brand="#0B6B6B", sub="#3F5058", bw="2px")

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap');
:root{--ink:INK;--bg:BG;--card:CARD;--line:LINE;--brand:BRAND;--sub:SUB;--bw:BW}
.stApp{background:var(--bg);color:var(--ink);font-family:'Atkinson Hyperlegible',Verdana,sans-serif}
.stApp p,.stApp li,.stApp label,.stApp input,.stApp textarea,.stApp [data-baseweb="select"] div,
.stApp button p,.stApp [data-testid="stWidgetLabel"] p,.stApp td,.stApp th{font-size:FSpx !important;line-height:1.5}
.stApp h1,.stApp h2,.stApp h3,.stApp h4{color:var(--ink);font-family:'Atkinson Hyperlegible',Verdana,sans-serif}
.block-container{padding-top:1.2rem;max-width:1200px}
section[data-testid="stSidebar"]{background:var(--card);border-right:var(--bw) solid var(--line)}
*:focus-visible{outline:4px solid #1B4FD8 !important;outline-offset:2px}
.stButton>button,.stFormSubmitButton>button,.stDownloadButton>button{min-height:3.2rem;border-radius:12px;
  border:var(--bw) solid var(--brand);font-weight:700;color:var(--brand);background:var(--card)}
button[kind="primary"],button[data-testid="stBaseButton-primary"],button[data-testid="stBaseButton-primaryFormSubmit"]{
  background:var(--brand) !important;color:#fff !important}
button[kind="primary"] p,button[data-testid="stBaseButton-primary"] p,button[data-testid="stBaseButton-primaryFormSubmit"] p{color:#fff !important}
input,textarea,[data-baseweb="select"]>div{border:var(--bw) solid var(--line) !important;min-height:3rem;border-radius:10px !important}
div[role="radiogroup"] label{padding:.35rem .6rem}
.card{background:var(--card);border:var(--bw) solid var(--line);border-radius:14px;padding:.8rem 1.1rem;margin:.5rem 0 .3rem}
.card.e{border-left:12px solid #B3141F;background:#FDECEE}.card.a{border-left:12px solid #A85A00;background:#FFF3E0}
.card.r{border-left:12px solid #B38F00;background:#FFF9DB}.card.n{border-left:12px solid #2F5F9E;background:#EAF1FB}
.card.ok{border-left:12px solid #1E7B3A}
.card,.card *{color:#14232B !important}
.sub{color:var(--sub);opacity:.95}
.chip{display:inline-block;padding:0 .6rem;border-radius:999px;font-weight:700;border:2px solid #14232B;margin-left:.3rem}
.tile{background:var(--card);border:var(--bw) solid var(--line);border-radius:14px;padding:.7rem 1rem}
.tile .n{font-size:2.3em;font-weight:700;line-height:1.1}
.notice{background:var(--card);border:var(--bw) dashed var(--line);border-radius:10px;padding:.5rem .9rem;margin-bottom:.6rem}
.topbar{background:var(--brand);border-radius:14px;padding:.9rem 1.3rem;margin-bottom:.8rem}.topbar,.topbar *{color:#fff !important}.topbar b{font-size:1.4em;letter-spacing:.02em}
.big{font-size:2.6rem;font-weight:700;line-height:1.2}.big2{font-size:1.7rem;line-height:1.5}
@media (prefers-reduced-motion:reduce){*{animation:none !important;transition:none !important}}
</style>
"""
for k, v in {"INK": pal["ink"], "BG": pal["bg"], "CARD": pal["card"], "LINE": pal["line"], "BRAND": pal["brand"],
             "SUB": pal["sub"], "BW": pal["bw"], "FS": str(size)}.items():
    CSS = CSS.replace(k, v)
st.markdown(CSS, unsafe_allow_html=True)

# ----------------------------- Demo data -----------------------------
PRI = {"Emergency": ("🔴", "e"), "Attention": ("🟠", "a"), "Review": ("🟡", "r"), "Routine": ("🔵", "n")}
PRI_ORDER = list(PRI)
TODO = ("Pending", "Self-reported")


def init():
    if "residents" in S:
        return
    S.residents = [
        {"ID": "CL-001", "Name": "Meera Sharma", "Age": 78, "Room": "A-102", "Care level": "Assisted living",
         "Cognitive support": "Memory support", "Status": "Stable", "Conditions": "Hypertension (demo)",
         "Allergies": "None recorded (demo)", "Emergency contact": "Demo contact, daughter",
         "Routine": "Wakes around 7:00 AM; breakfast around 8:00 AM; afternoon music.",
         "Preferences": "Classical music, gardening, family photographs.",
         "Care notes": "Use a calm tone, one instruction at a time, and familiar visual cues."},
        {"ID": "CL-002", "Name": "Arun Menon", "Age": 82, "Room": "B-204", "Care level": "Assisted living",
         "Cognitive support": "Routine support", "Status": "Stable", "Conditions": "Type 2 diabetes (demo)",
         "Allergies": "Penicillin (demo)", "Emergency contact": "Demo contact, son",
         "Routine": "Quiet morning; short accompanied afternoon walk.",
         "Preferences": "Reading, old film music, tea.",
         "Care notes": "Allow extra time to respond; explain changes calmly."},
        {"ID": "CL-003", "Name": "Fatima Khan", "Age": 75, "Room": "A-108", "Care level": "Assisted living",
         "Cognitive support": "Independent", "Status": "Needs review", "Conditions": "Not entered",
         "Allergies": "Not entered", "Emergency contact": "Demo contact, niece",
         "Routine": "Enjoys breakfast with other residents.", "Preferences": "Painting and group activities.",
         "Care notes": "Ask before offering assistance; respect personal space."},
        {"ID": "CL-004", "Name": "Joseph D'Souza", "Age": 86, "Room": "C-301", "Care level": "Higher support",
         "Cognitive support": "Dementia-friendly support", "Status": "Stable", "Conditions": "Osteoarthritis (demo)",
         "Allergies": "Latex (demo)", "Emergency contact": "Demo contact, nephew",
         "Routine": "Prefers a consistent morning routine and early dinner.",
         "Preferences": "Choir music, family stories, plants.",
         "Care notes": "Offer reassurance; avoid rushing; check mobility support plan."},
    ]
    t0 = now()
    f = lambda d: (t0 + timedelta(minutes=d)).strftime("%H:%M")
    S.meds = [
        {"id": 1, "Resident": "Meera Sharma", "Medication": "Example medication A", "Time": f(-5), "Dose": "1 tablet", "Status": "Pending", "By": "", "At": None, "Disp": "Dispensed", "DispAt": t0 - timedelta(minutes=4)},
        {"id": 2, "Resident": "Meera Sharma", "Medication": "Example medication B", "Time": f(-240), "Dose": "1 tablet", "Status": "Given", "By": "demo", "At": None, "Disp": "Dispensed", "DispAt": t0 - timedelta(minutes=238)},
        {"id": 3, "Resident": "Arun Menon", "Medication": "Example medication C", "Time": f(-40), "Dose": "As prescribed", "Status": "Pending", "By": "", "At": None, "Disp": "Not dispensed", "DispAt": None},
        {"id": 4, "Resident": "Joseph D'Souza", "Medication": "Example medication D", "Time": f(90), "Dose": "As prescribed", "Status": "Pending", "By": "", "At": None, "Disp": "Loaded", "DispAt": None},
    ]
    n = now()
    S.alerts = [
        {"id": 3, "Time": n - timedelta(minutes=8), "Resident": "Fatima Khan", "Event": "Vital reading review", "Location": "Room A-108", "Priority": "Review", "Status": "Open", "Details": "Example sensor value outside a fictional configured range. Please verify the measurement."},
        {"id": 2, "Time": n - timedelta(minutes=26), "Resident": "Meera Sharma", "Event": "Doorway activity", "Location": "East corridor", "Priority": "Routine", "Status": "Acknowledged", "Details": "Routine doorway event recorded. No emergency indicated."},
        {"id": 1, "Time": n - timedelta(hours=2), "Resident": "Joseph D'Souza", "Event": "Medication task", "Location": "Room C-301", "Priority": "Attention", "Status": "Resolved", "Details": "Example medication task recorded by staff."},
    ]
    S.next_alert = 4
    S.vitals = [{"Time": n - timedelta(minutes=7), "Resident": "Fatima Khan", "Measure": "Heart rate", "Value": "82 bpm", "Note": "Wearable (demo)"}]
    S.devices = [
        {"Device ID": "DEV-001", "Device": "ESP32 motion sensor", "Zone / resident": "A-102", "Online": True, "Data": "Movement / occupancy"},
        {"Device ID": "DEV-002", "Device": "Door contact sensor", "Zone / resident": "East corridor", "Online": True, "Data": "Doorway event"},
        {"Device ID": "DEV-003", "Device": "Wearable health device", "Zone / resident": "Meera Sharma", "Online": True, "Data": "Activity / heart rate"},
        {"Device ID": "DEV-004", "Device": "BP monitor", "Zone / resident": "Nursing station", "Online": False, "Data": "Blood pressure"},
        {"Device ID": "DEV-005", "Device": "Environmental sensor", "Zone / resident": "Dining area", "Online": True, "Data": "Temperature / humidity"},
        {"Device ID": "DEV-006", "Device": "SOS button", "Zone / resident": "B-204", "Online": True, "Data": "Assistance request"},
    ]
    S.events = [
        {"Time": n - timedelta(minutes=3), "Zone": "A-102", "Device": "Motion", "Event": "Movement detected"},
        {"Time": n - timedelta(minutes=12), "Zone": "C-301", "Device": "Door sensor", "Event": "Door opened"},
    ]
    S.tasks = [
        {"id": 1, "Resident": "Meera Sharma", "Task": "Morning wellbeing check", "Due": "08:00", "Done": False},
        {"id": 2, "Resident": "Arun Menon", "Task": "Accompanied walk (if appropriate)", "Due": "16:00", "Done": False},
        {"id": 3, "Resident": "Fatima Khan", "Task": "Check the flagged reading", "Due": "Now", "Done": False},
        {"id": 4, "Resident": "Joseph D'Souza", "Task": "Evening routine support", "Due": "18:00", "Done": False},
    ]
    S.next_id = 100


init()
S.setdefault("staff", "")
S.setdefault("log_mode", "Vital reading")
S.setdefault("q_pri", "Review")


# ----------------------------- Helpers -----------------------------
def names():
    return [r["Name"] for r in S.residents]


def res_by_name(n):
    return next(r for r in S.residents if r["Name"] == n)


def label(n):
    return f"{n} (Room {res_by_name(n)['Room']})"


def signer():
    return S.staff.strip() or "Unsigned"


def add_alert(resident, event, location, priority, details):
    S.alerts.insert(0, {"id": S.next_alert, "Time": now(), "Resident": resident, "Event": event,
                        "Location": location, "Priority": priority, "Status": "Open", "Details": details})
    S.next_alert += 1


def go(page, mode=None):
    S.page = page
    if mode:
        S.log_mode = mode


def set_alert(aid, status):
    for a in S.alerts:
        if a["id"] == aid:
            a["Status"] = status
    st.toast(f"Alert marked {status.lower()}.", icon="✅")


def set_med(mid, status):
    for m in S.meds:
        if m["id"] == mid:
            m.update(Status=status, By=(S.me if status == "Self-reported" else signer()), At=now() if status != "Pending" else None)
            if status in ("Declined", "Not available", "Escalated"):
                add_alert(m["Resident"], f"Medication {status.lower()}", "Medication station",
                          "Attention" if status == "Escalated" else "Review",
                          f"{m['Medication']} at {m['Time']}: {status}. Logged by {signer()}.")
    st.toast("Medication log updated." if status != "Pending" else "Undone: back to pending.", icon="💊")


def card(title, lines, cls="n"):
    body = "".join(f'<div class="sub">{l}</div>' for l in lines)
    return f'<div class="card {cls}"><b>{title}</b>{body}</div>'


def alert_card(a):
    ic, cls = PRI[a["Priority"]]
    return card(f'{ic} {esc(a["Priority"])}: {esc(a["Event"])} <span class="chip">{esc(a["Status"])}</span>',
                [f'{esc(a["Resident"])}, {esc(a["Location"])}', f'{ago(a["Time"])}', esc(a["Details"])],
                "ok" if a["Status"] == "Resolved" else cls)


def alert_actions(a, ctx):
    if a["Status"] == "Open":
        st.button("Acknowledge: I'm on it", key=f"ack{ctx}{a['id']}", type="primary", on_click=set_alert, args=(a["id"], "Acknowledged"))
    elif a["Status"] == "Acknowledged":
        st.button("Mark as resolved", key=f"res{ctx}{a['id']}", type="primary", on_click=set_alert, args=(a["id"], "Resolved"))


def med_card(m):
    done = m["Status"] != "Pending"
    return card(f'💊 {esc(m["Medication"])} <span class="chip">{esc(m["Status"])}</span>',
                [f'{esc(m["Resident"])}, due {m["Time"]}', f'Dose: {esc(m["Dose"])}', disp_line(m)] +
                ([f'Logged by {esc(m["By"] or "Unsigned")}'] if done else []), "ok" if m["Status"] == "Given" else "r" if m["Status"] == "Self-reported" else "n")


def head(title, hint):
    st.header(title)
    st.caption(hint)


def active_alerts():
    return sorted([a for a in S.alerts if a["Status"] != "Resolved"],
                  key=lambda a: (PRI_ORDER.index(a["Priority"]), -a["Time"].timestamp()))


# ----------------------------- Sidebar -----------------------------
DISP = {"Loaded": ("⚪", "Loaded, not yet due"), "Dispensed": ("🟢", "Dispensed"),
        "Not dispensed": ("🔴", "NOT dispensed"), "Fault": ("🔴", "Dispenser fault")}


def disp_line(m):
    ic, txt = DISP.get(m.get("Disp", "Loaded"), DISP["Loaded"])
    at = f" at {m['DispAt']:%H:%M}" if m.get("DispAt") else ""
    return f"Dispenser: {ic} {txt}{at}"


def alarm_state(m):
    """Done, Self-reported, Upcoming, Due now or Overdue (due time is today)."""
    if m["Status"] == "Self-reported":
        return "Self-reported"
    if m["Status"] != "Pending":
        return "Done"
    hh, mm = map(int, m["Time"].split(":"))
    late = (now() - now().replace(hour=hh, minute=mm, second=0, microsecond=0)).total_seconds() / 60
    return "Upcoming" if late < -10 else "Due now" if late <= 15 else "Overdue"


def check_med_alarms():
    """Raise one staff alert per overdue dose or dispenser fault."""
    for m in S.meds:
        if alarm_state(m) == "Overdue" and not m.get("alerted"):
            m["alerted"] = True
            add_alert(m["Resident"], "Medication overdue", "Medication", "Attention" if m.get("Disp") != "Dispensed" else "Review",
                      f"{m['Medication']} was due at {m['Time']} and is not logged. {disp_line(m)}.")
        if m.get("Disp") == "Fault" and not m.get("fault_alerted"):
            m["fault_alerted"] = True
            add_alert(m["Resident"], "Dispenser fault", "Dispenser", "Attention", f"Dispenser reported a fault for {m['Medication']} due {m['Time']}.")


def snooze(mid):
    for m in S.meds:
        if m["id"] == mid:
            m["Snooze"] = now() + timedelta(minutes=10)


def dispenser_event(mid, event):
    for m in S.meds:
        if m["id"] == mid:
            m["Disp"], m["DispAt"] = event, (now() if event == "Dispensed" else None)
            S.events.append({"Time": now(), "Zone": "Dispenser", "Device": "Medication dispenser", "Event": f"{m['Medication']}: {event}"})
    st.toast(f"Dispenser event recorded: {event}.", icon="💊")


@st.cache_data
def beep():
    import io, math, struct, wave
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000)
        tone = b"".join(struct.pack("<h", int(9000 * math.sin(2 * math.pi * 880 * i / 8000))) for i in range(2000))
        w.writeframes((tone + b"\x00\x00" * 2000) * 3)
    return buf.getvalue()


check_med_alarms()

STAFF = ["Overview", "Quick log", "Residents", "Medication", "Alerts", "Devices & reports", "About & architecture"]
S.setdefault("view", "Resident view")
S.setdefault("page", STAFF[0])
S.setdefault("me", names()[0])


def wearable(name):
    """Simulated wearable data. Stable per resident; not from a real Fitbit."""
    rnd = random.Random(name)
    hr = [rnd.randint(60, 70) + (10 if 7 <= i <= 20 else -5) + rnd.randint(-4, 4) for i in range(24)]
    steps = [0 if i < 7 or i > 21 else rnd.randint(120, 650) for i in range(24)]
    return dict(hr=hr, steps=steps, week=[rnd.randint(2800, 5600) for _ in range(6)], sleep=round(rnd.uniform(6.1, 7.9), 1),
                battery=rnd.randint(55, 95), active=rnd.randint(18, 42), spo2=rnd.randint(95, 98), sync=rnd.randint(1, 6))


def ask_help(name):
    r = res_by_name(name)
    add_alert(name, "Resident asked for help", f"Room {r['Room']}", "Attention", "Help button pressed on the resident view (demo).")
    S.help_sent = now()


def mood(name, feeling, pri):
    add_alert(name, f"Check-in: feeling {feeling}", f"Room {res_by_name(name)['Room']}", pri, f"{name} said they are feeling {feeling} (self check-in).")
    st.toast("Thank you. Your care team can see this.", icon="💙")


def tile(label, value, unit=""):
    return f'<div class="tile"><div class="n">{value}<span style="font-size:.4em"> {unit}</span></div>{label}</div>'


def resident_portal():
    me = S.me
    r, w, hr_now = res_by_name(me), wearable(me), now().hour
    greet = "Good morning" if hr_now < 12 else "Good afternoon" if hr_now < 17 else "Good evening"
    c1, c2 = st.columns([2, 1])
    c1.markdown(f'<div class="big">{greet}, {esc(me.split()[0])}</div><div class="big2">{now():%A, %d %B %Y}</div>', unsafe_allow_html=True)
    c2.button("I need help", type="primary", use_container_width=True, on_click=ask_help, args=(me,))
    if S.get("help_sent") and (now() - S.help_sent).seconds < 900:
        st.success(f"Your care team was told at {S.help_sent:%H:%M}. Someone will come to you.")
    due = [m for m in S.meds if m["Resident"] == me and alarm_state(m) in ("Due now", "Overdue") and now() >= m.get("Snooze", now() - timedelta(1))]
    for m in due:
        ok = m.get("Disp") == "Dispensed"
        msg = "Your dispenser has released this dose. Please take it now." if ok else \
            "Your dispenser has not released this dose yet. Please press I need help, or wait for a staff member."
        st.markdown(card(f'⏰ Time for your medicine: {esc(m["Medication"])}', [f'Due at {m["Time"]}', esc(msg), disp_line(m)], "a"), unsafe_allow_html=True)
        k1, k2 = st.columns(2)
        if ok:
            k1.button("I have taken this", key=f"banner{m['id']}", type="primary", on_click=set_med, args=(m["id"], "Self-reported"))
        k2.button("Remind me in 10 minutes", key=f"snz{m['id']}", on_click=snooze, args=(m["id"],))
    if due and S.get("alarm_sound", True):
        try:
            st.audio(beep(), format="audio/wav", autoplay=True)
        except TypeError:
            st.audio(beep(), format="audio/wav")
    t1, t2, t3 = st.tabs(["My day", "My activity", "My medicine"])
    with t1:
        st.markdown(f'<div class="big2"><b>Your day</b><br>{esc(r["Routine"])}</div><br>'
                    f'<div class="big2"><b>Things you enjoy</b><br>{esc(r["Preferences"])}</div>', unsafe_allow_html=True)
        st.markdown('<div class="big2"><br><b>How are you feeling?</b></div>', unsafe_allow_html=True)
        b1, b2, b3 = st.columns(3)
        b1.button("😊 Good", use_container_width=True, on_click=mood, args=(me, "good", "Routine"))
        b2.button("😐 Okay", use_container_width=True, on_click=mood, args=(me, "okay", "Routine"))
        b3.button("😟 Not so good", use_container_width=True, on_click=mood, args=(me, "not so good", "Review"))
    with t2:
        today = sum(w["steps"][:hr_now + 1])
        st.caption(f"Simulated wearable. Last synced {w['sync']} min ago. Battery {w['battery']}%. This is demo data, not a real Fitbit.")
        cols = st.columns(4)
        for col, (l, v, u) in zip(cols, [("Heart rate now", w["hr"][hr_now], "bpm"), ("Steps today", f"{today:,}", ""),
                                         ("Sleep last night", w["sleep"], "hours"), ("Active minutes", w["active"], "min")]):
            col.markdown(tile(l, v, u), unsafe_allow_html=True)
        st.write("")
        st.progress(min(1.0, today / 5000), text=f"{today:,} of 5,000 steps (daily goal)")
        a, b = st.columns(2)
        a.markdown("**Heart rate today**")
        a.line_chart(pd.DataFrame({"bpm": w["hr"][:hr_now + 1]}, index=[f"{i:02d}:00" for i in range(hr_now + 1)]))
        days = [(now().date() - timedelta(days=i)).strftime("%m-%d") for i in range(6, 0, -1)] + [now().strftime("%m-%d")]
        b.markdown("**Steps this week**")
        b.bar_chart(pd.DataFrame({"steps": w["week"] + [today]}, index=days))
    with t3:
        mine = [m for m in S.meds if m["Resident"] == me]
        if not mine:
            st.info("No medicine scheduled.")
        for m in sorted(mine, key=lambda x: x["Time"]):
            st.markdown(med_card(m), unsafe_allow_html=True)
            if m["Status"] == "Pending" and m.get("Disp") != "Dispensed":
                st.caption("Wait for your dispenser to release this dose.")
            elif m["Status"] == "Pending":
                st.button("I have taken this", key=f"self{m['id']}", type="primary", on_click=set_med, args=(m["id"], "Self-reported"))
            elif m["Status"] == "Self-reported":
                st.caption("Thank you. A staff member will confirm.")


with st.sidebar:
    st.markdown("## CARELINK")
    st.caption("Assisted living platform")
    st.radio("Choose a view", ["Resident view", "Staff console"], key="view",
             help="Resident view is what a resident sees on their screen. Staff console is for alerts and care records.")
    st.divider()
    if S.view == "Staff console":
        st.radio("Go to page", STAFF, key="page", label_visibility="collapsed")
        st.text_input("Your name or initials", key="staff", placeholder="e.g. Nurse A", help="Signs the entries you make.")
    else:
        st.selectbox("Signed in as (demo)", names(), key="me")
    with st.expander("Display and accessibility"):
        st.select_slider("Text size", list(SIZES), key="text_size")
        st.toggle("High contrast", key="high_contrast")
        st.toggle("Alarm sound (resident view)", key="alarm_sound", value=True)
        st.caption("Browser zoom (Ctrl/Cmd and +) also works.")
    st.caption("Fictional demo data. Times in India Standard Time.")

st.markdown(f'<div class="topbar"><b>CARELINK</b><br>{"Resident view: your day, your health and your care team" if S.view == "Resident view" else "Staff console: alerts, residents, medication and devices"}</div>', unsafe_allow_html=True)
st.markdown('<div class="notice"><b>Prototype only.</b> Fictional data. Not a medical device and not for real care or '
            'emergencies. Do not enter real patient information.</div>', unsafe_allow_html=True)
page = S.page

# ----------------------------- Today -----------------------------
if S.view == "Resident view":
    resident_portal()
elif page == STAFF[0]:
    h = now().hour
    head(f"{'Good morning' if h < 12 else 'Good afternoon' if h < 17 else 'Good evening'}, {S.staff.strip() or 'team'}",
         now().strftime("%A, %d %B %Y"))
    pend = [m for m in S.meds if m["Status"] in TODO]
    alarms = [m for m in S.meds if alarm_state(m) in ("Due now", "Overdue")]
    if alarms:
        st.subheader("Medication alarms")
        for m in alarms:
            st.markdown(card(f'⏰ {alarm_state(m)}: {esc(m["Medication"])} for {esc(m["Resident"])}',
                             [f'Due {m["Time"]}', disp_line(m)], "e" if alarm_state(m) == "Overdue" else "a"), unsafe_allow_html=True)
    tiles = [("Alerts to acknowledge", sum(a["Status"] == "Open" for a in S.alerts)),
             ("Medication to give or verify", len(pend)),
             ("Residents to review", sum(r["Status"] != "Stable" for r in S.residents)),
             ("Devices offline", sum(not d["Online"] for d in S.devices))]
    for col, (l, n) in zip(st.columns(4), tiles):
        col.markdown(f'<div class="tile"><div class="n">{n}</div>{l}</div>', unsafe_allow_html=True)
    st.write("")
    q1, q2, q3 = st.columns(3)
    q1.button("Log a reading", use_container_width=True, on_click=go, args=(STAFF[1], "Vital reading"))
    q2.button("Add an observation", use_container_width=True, on_click=go, args=(STAFF[1], "Observation"))
    q3.button("Report a safety event", use_container_width=True, on_click=go, args=(STAFF[1], "Safety event"))
    left, right = st.columns([1.2, 1])
    with left:
        st.subheader("Needs attention")
        act = active_alerts()
        if not act:
            st.success("Nothing needs attention right now.")
        for a in act[:5]:
            st.markdown(alert_card(a), unsafe_allow_html=True)
            alert_actions(a, "t")
    with right:
        st.subheader("Medication due")
        if not pend:
            st.success("All medication is logged.")
        for m in sorted(pend, key=lambda x: x["Time"]):
            st.markdown(med_card(m), unsafe_allow_html=True)
            st.button("Mark as given", key=f"tg{m['id']}", type="primary", on_click=set_med, args=(m["id"], "Given"))
        st.button("More medication options", on_click=go, args=(STAFF[3],))
        st.subheader("Care tasks")
        for t in S.tasks:
            t["Done"] = st.checkbox(f"{t['Resident']}: {t['Task']} (due {t['Due']})", value=t["Done"], key=f"task{t['id']}")
    st.subheader("Residents")
    cols = st.columns(len(S.residents))
    for col, r in zip(cols, S.residents):
        col.markdown(card(esc(r["Name"]), [f"Room {esc(r['Room'])}", esc(r["Cognitive support"]),
                                           f"Status: {esc(r['Status'])}", f"⚠ Allergies: {esc(r['Allergies'])}"],
                          "r" if r["Status"] != "Stable" else "n"), unsafe_allow_html=True)
    with st.expander("Who is on duty"):
        st.dataframe(pd.DataFrame([["Nurse A", "Nurse", "Day", "On duty"], ["Caregiver B", "Caregiver", "Day", "On duty"],
                                   ["Nurse C", "Nurse", "Night", "Off duty"], ["Caregiver D", "Caregiver", "Night", "Off duty"]],
                                  columns=["Name", "Role", "Shift", "Status"]), hide_index=True, use_container_width=True)

# ----------------------------- Quick log -----------------------------
elif page == STAFF[1]:
    head("Quick log", "Choose a resident, choose what you are recording, then save. Nothing is saved until you press the save button.")
    who = st.selectbox("1. Who is this for?", names(), format_func=label)
    r = res_by_name(who)
    st.radio("2. What are you recording?", ["Vital reading", "Observation", "Safety event"], key="log_mode", horizontal=True)
    mode = S.log_mode
    st.markdown("**3. Details**")
    if mode == "Vital reading":
        RANGES = {"Heart rate": ("bpm", 20, 250, 40, 140), "Oxygen saturation (SpO₂)": ("%", 50, 100, 90, 100),
                  "Blood pressure": ("mmHg", 30, 300, 0, 0), "Body temperature": ("°C", 30.0, 43.0, 35.0, 38.5),
                  "Blood glucose": ("mg/dL", 20, 600, 60, 250)}
        kind = st.radio("What did you measure?", list(RANGES), horizontal=True)
        unit, lo, hi, tlo, thi = RANGES[kind]
        with st.form("vital", clear_on_submit=True):
            if kind == "Blood pressure":
                c1, c2 = st.columns(2)
                sys_ = c1.number_input("Top number (systolic)", 30, 300, value=None, placeholder="e.g. 120")
                dia = c2.number_input("Bottom number (diastolic)", 20, 200, value=None, placeholder="e.g. 80")
            else:
                step = 0.1 if kind == "Body temperature" else 1.0
                val = st.number_input(f"Value ({unit})", float(lo), float(hi), value=None, step=step, placeholder="Type the number")
            note = st.text_input("Where did it come from? (optional)", placeholder="e.g. Checked by hand, wrist monitor")
            go_save = st.form_submit_button("Save reading", type="primary", use_container_width=True)
        if go_save:
            if kind == "Blood pressure":
                if sys_ is None or dia is None:
                    st.error("Please enter both numbers.")
                elif sys_ <= dia:
                    st.error("The top number should be larger than the bottom number. Please check what you typed.")
                else:
                    S.vitals.insert(0, {"Time": now(), "Resident": who, "Measure": kind, "Value": f"{int(sys_)}/{int(dia)} {unit}", "Note": note or "Manual entry"})
                    st.success(f"Saved at {now():%H:%M} for {who}.")
            elif val is None:
                st.error("Please type a number first.")
            else:
                S.vitals.insert(0, {"Time": now(), "Resident": who, "Measure": kind, "Value": f"{val:g} {unit}", "Note": note or "Manual entry"})
                st.success(f"Saved at {now():%H:%M} for {who}.")
                if not tlo <= val <= thi:
                    st.warning("That number is unusual for a typed entry. Please check you typed it correctly. "
                               "This app does not diagnose; follow your facility's procedure.")
    elif mode == "Observation":
        with st.form("obs", clear_on_submit=True):
            kind = st.selectbox("Type", ["Mood / comfort", "Sleep", "Meals", "Activity", "Mobility", "Possible distress", "Other"])
            quick = st.multiselect("Tap to add common notes (optional)", ["Calm and settled", "Ate well", "Ate little", "Joined an activity",
                                                                       "Stayed in room", "Needed extra reassurance", "Walked with support", "Slept well", "Slept poorly"])
            text = st.text_area("In your own words (optional)", placeholder="Describe what you saw, in plain words.")
            follow = st.text_input("What did you do next? (optional)")
            ok = st.form_submit_button("Save observation", type="primary", use_container_width=True)
        if ok:
            if not quick and not text.strip():
                st.error("Please tap a common note or write a few words.")
            else:
                d = "; ".join(quick + ([text.strip()] if text.strip() else [])) + (f". Follow-up: {follow}" if follow else "")
                add_alert(who, f"Observation: {kind}", f"Room {r['Room']}", "Review" if kind == "Possible distress" else "Routine", d)
                st.success(f"Saved at {now():%H:%M}.")
    else:
        EV = {"Possible fall: needs a staff check": "Emergency", "SOS button pressed": "Emergency", "Unusual inactivity": "Attention",
              "Doorway / exit-zone event": "Review", "Device disconnected": "Review", "Environmental sensor warning": "Review", "Other safety concern": "Attention"}

        def _pri():
            S.q_pri = EV[S.q_event]
        ev = st.selectbox("What happened?", list(EV), key="q_event", on_change=_pri)
        pr = st.radio("How urgent is it?", PRI_ORDER, key="q_pri", horizontal=True, format_func=lambda p: f"{PRI[p][0]} {p}")
        loc = st.selectbox("Where?", ["Resident's room", "Corridor", "Dining area", "Common room", "Garden / outdoors", "Bathroom", "Other"])
        other = st.text_input("Describe the place", placeholder="e.g. Lift lobby, second floor") if loc == "Other" else ""
        det = st.text_area("Extra details (optional)", placeholder="Anything the next person should know.")
        if pr == "Emergency":
            st.error("Demo only. In a real facility, follow your emergency procedure first.")
        if st.button("Create alert", type="primary", use_container_width=True):
            place = f"Room {r['Room']}" if loc == "Resident's room" else (other.strip() or loc)
            if loc == "Other" and not other.strip():
                st.error("Please describe the place.")
            else:
                add_alert(who, ev, place, pr, det.strip() or "Simulated event for demonstration.")
                st.success("Alert created. It now appears under Today and Alerts.")

# ----------------------------- Residents -----------------------------
elif page == STAFF[2]:
    head("Residents", "Choose a person to see their profile, routine and readings.")
    who = st.selectbox("Resident", names(), format_func=label)
    r = res_by_name(who)
    st.markdown(card(f"{esc(r['Name'])}, age {r['Age']}, Room {esc(r['Room'])} <span class='chip'>{esc(r['Status'])}</span>",
                     [f"⚠ Allergies: {esc(r['Allergies'])}", f"Support: {esc(r['Cognitive support'])}"], "a" if r["Allergies"] not in ("Not entered", "None recorded (demo)") else "n"),
                unsafe_allow_html=True)
    t1, t2, t3, t4 = st.tabs(["Overview", "Routine and preferences", "Readings", "Edit profile"])
    with t1:
        for k in ["Care level", "Conditions", "Emergency contact", "Care notes"]:
            st.markdown(f"**{k}:** {r[k]}")
    with t2:
        st.markdown(f"**Daily routine:** {r['Routine']}")
        st.markdown(f"**Enjoys:** {r['Preferences']}")
    with t3:
        v = [x for x in S.vitals if x["Resident"] == who]
        if v:
            st.dataframe(pd.DataFrame(v).assign(Time=lambda d: d["Time"].dt.strftime("%d %b, %H:%M")).drop(columns="Resident"), hide_index=True, use_container_width=True)
        else:
            st.info("No readings yet.")
        st.button("Log a reading", on_click=go, args=(STAFF[1], "Vital reading"), key="lr")
    with t4:
        with st.form(f"edit{r['ID']}"):
            e1, e2 = st.columns(2)
            room = e1.text_input("Room", r["Room"])
            allergies = e2.text_input("Allergies", r["Allergies"])
            routine = st.text_area("Daily routine", r["Routine"])
            prefs = st.text_area("Things they enjoy", r["Preferences"])
            notes = st.text_area("Care notes", r["Care notes"])
            if st.form_submit_button("Save changes", type="primary", use_container_width=True):
                if not room.strip():
                    st.error("Room cannot be empty.")
                else:
                    r.update(Room=room.strip(), Allergies=allergies, Routine=routine, Preferences=prefs, **{"Care notes": notes})
                    st.success("Profile updated.")
    with st.expander("Add a new demo resident"):
        with st.form("new_res", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            nn = c1.text_input("Full name *")
            na = c2.number_input("Age", 18, 120, 75)
            nr = c3.text_input("Room *", placeholder="e.g. B-210")
            care = st.selectbox("Care level", ["Independent living", "Assisted living", "Higher support"])
            cog = st.selectbox("Support needed", ["Independent", "Routine support", "Memory support", "Dementia-friendly support"])
            nrt = st.text_area("Routine and preferences (optional)")
            if st.form_submit_button("Add resident", type="primary", use_container_width=True):
                if nn.strip() and nr.strip():
                    S.residents.append({"ID": f"CL-{len(S.residents) + 1:03d}", "Name": nn.strip(), "Age": int(na), "Room": nr.strip(),
                                        "Care level": care, "Cognitive support": cog, "Status": "New profile", "Conditions": "Not entered",
                                        "Allergies": "Not entered", "Emergency contact": "Not entered", "Routine": nrt or "Not entered",
                                        "Preferences": "Not entered", "Care notes": "Not entered"})
                    st.success(f"Added {nn.strip()}.")
                else:
                    st.error("Please fill in the fields marked with *.")

# ----------------------------- Medication -----------------------------
elif page == STAFF[3]:
    head("Medication", "One tap to log. Made a mistake? Use Undo.")
    if not S.staff.strip():
        st.info("Add your name or initials in the sidebar so entries are signed.")
    f1, f2 = st.columns(2)
    show = f1.radio("Show", ["Still due", "Done", "All"], horizontal=True)
    rf = f2.selectbox("Resident", ["Everyone"] + names())
    items = [m for m in sorted(S.meds, key=lambda x: x["Time"])
             if (rf == "Everyone" or m["Resident"] == rf) and (show == "All" or (show == "Still due") == (m["Status"] in TODO))]
    if not items:
        st.success("Nothing to show here.")
    for m in items:
        st.markdown(med_card(m), unsafe_allow_html=True)
        if m["Status"] in TODO:
            b = st.columns(4)
            for col, (txt, stt) in zip(b, [("✅ Given", "Given"), ("❌ Declined", "Declined"), ("⏸ Not available", "Not available"), ("⚠ Escalate", "Escalated")]):
                col.button(txt, key=f"m{stt}{m['id']}", type="primary" if stt == "Given" else "secondary", use_container_width=True,
                           on_click=set_med, args=(m["id"], stt))
        else:
            st.button("↩ Undo", key=f"u{m['id']}", on_click=set_med, args=(m["id"], "Pending"))
    with st.expander("Add a scheduled item"):
        with st.form("addmed", clear_on_submit=True):
            who = st.selectbox("Resident", names(), format_func=label)
            med = st.text_input("Medication label *", placeholder="Use a fictional placeholder, e.g. Example medication E")
            c1, c2 = st.columns(2)
            tm = c1.time_input("Time", time(9, 0), step=300)
            dose = c2.text_input("Dose label", placeholder="e.g. 1 tablet")
            if st.form_submit_button("Add to schedule", type="primary", use_container_width=True):
                if med.strip():
                    S.next_id += 1
                    S.meds.append({"id": S.next_id, "Resident": who, "Medication": med.strip(), "Time": tm.strftime("%H:%M"),
                                   "Dose": dose or "Not entered", "Status": "Pending", "By": "", "At": None, "Disp": "Loaded", "DispAt": None})
                    st.success("Added.")
                else:
                    st.error("Please enter a medication label.")

# ----------------------------- Alerts -----------------------------
elif page == STAFF[4]:
    head("Alerts", "Most urgent first. Acknowledge, then resolve when handled.")
    f1, f2 = st.columns(2)
    show = f1.radio("Show", ["Needs action", "Resolved", "All"], horizontal=True)
    rf = f2.selectbox("Resident", ["Everyone"] + names())
    items = sorted(S.alerts, key=lambda a: (PRI_ORDER.index(a["Priority"]), -a["Time"].timestamp()))
    items = [a for a in items if (rf == "Everyone" or a["Resident"] == rf) and
             (show == "All" or (show == "Resolved") == (a["Status"] == "Resolved"))]
    st.button("Report a safety event", on_click=go, args=(STAFF[1], "Safety event"), key="newsafe")
    if not items:
        st.success("No alerts here.")
    for a in items:
        st.markdown(alert_card(a), unsafe_allow_html=True)
        alert_actions(a, "p")
    st.caption("Do not rely on this prototype for emergencies. A real system needs tested local alarms, backup power and staffing procedures.")

# ----------------------------- Devices and reports -----------------------------
elif page == STAFF[5]:
    head("Devices and reports", "Device status, recent sensor events and simple summaries.")
    t1, t2, t3, t4 = st.tabs(["Devices", "Event log", "Reports", "Dispenser"])
    with t1:
        d = pd.DataFrame(S.devices)
        d["Status"] = d["Online"].map({True: "🟢 Online", False: "🔴 Offline"})
        st.dataframe(d.drop(columns="Online"), hide_index=True, use_container_width=True)
        st.markdown("**Resident wearables (simulated)**")
        st.dataframe(pd.DataFrame([{"Resident": n, "Battery": f"{wearable(n)['battery']}%", "Last sync": f"{wearable(n)['sync']} min ago",
                                    "Heart rate now": f"{wearable(n)['hr'][now().hour]} bpm", "Steps today": f"{sum(wearable(n)['steps'][:now().hour + 1]):,}"}
                                   for n in names()]), hide_index=True, use_container_width=True)
        with st.expander("Register a device"):
            with st.form("dev", clear_on_submit=True):
                c1, c2 = st.columns(2)
                did = c1.text_input("Device ID *", value=f"DEV-{len(S.devices) + 1:03d}")
                dn = c2.text_input("Device name *", placeholder="e.g. Bed sensor")
                dz = st.text_input("Zone or resident", placeholder="e.g. Room B-204")
                dt = st.selectbox("Data type", ["Motion", "Doorway", "Wearable", "Vitals", "Environmental", "SOS", "Lighting", "Other"])
                if st.form_submit_button("Register device", type="primary", use_container_width=True):
                    if did.strip() and dn.strip():
                        S.devices.append({"Device ID": did.strip(), "Device": dn.strip(), "Zone / resident": dz or "Unassigned", "Online": True, "Data": dt})
                        S.events.append({"Time": now(), "Zone": dz or "Unassigned", "Device": dn, "Event": "Device registered"})
                        st.success("Registered.")
                    else:
                        st.error("Please fill in the fields marked with *.")
    with t2:
        e = pd.DataFrame(S.events).sort_values("Time", ascending=False)
        e["Time"] = e["Time"].dt.strftime("%d %b, %H:%M")
        st.dataframe(e, hide_index=True, use_container_width=True)
    with t3:
        c1, c2 = st.columns(2)
        c1.markdown("**Alerts by priority**")
        c1.bar_chart(pd.Series([sum(a["Priority"] == p for a in S.alerts) for p in PRI_ORDER], index=PRI_ORDER))
        c2.markdown("**Devices online and offline**")
        c2.bar_chart(pd.Series([sum(x["Online"] for x in S.devices), sum(not x["Online"] for x in S.devices)], index=["Online", "Offline"]))
        log = pd.DataFrame(S.alerts).drop(columns="id")
        st.dataframe(log, hide_index=True, use_container_width=True)
        st.download_button("Download alert log (CSV)", log.to_csv(index=False).encode("utf-8"), "carelink_demo_alerts.csv", "text/csv")

    with t4:
        st.caption("Shows what the automatic medication dispenser reported for each dose. In a real deployment the dispenser sends these events to the backend; here you can simulate them.")
        rows = [{"Resident": m["Resident"], "Medication": m["Medication"], "Due": m["Time"], "Alarm": alarm_state(m),
                 "Dispenser": disp_line(m).replace("Dispenser: ", ""), "Taken or given": m["Status"]} for m in sorted(S.meds, key=lambda x: x["Time"])]
        st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
        with st.form("dispsim"):
            pick = st.selectbox("Dose", [m["id"] for m in S.meds], format_func=lambda i: next(f"{m['Resident']}: {m['Medication']} at {m['Time']}" for m in S.meds if m["id"] == i))
            ev = st.radio("Simulate dispenser event", ["Dispensed", "Not dispensed", "Fault", "Loaded"], horizontal=True)
            if st.form_submit_button("Send event", type="primary"):
                dispenser_event(pick, ev)
                st.rerun()

# ----------------------------- About -----------------------------
else:
    head("About and architecture", "How this prototype could grow into a real system.")
    for t, d in [("Data sources", "Wearables, BP and glucose devices, ESP32 motion and door sensors, SOS buttons."),
                 ("Local gateway", "Collects and buffers events, and runs critical safety rules even when the internet is down."),
                 ("Messaging", "MQTT over TLS for devices; HTTPS APIs for apps."),
                 ("Backend", "Python FastAPI services for records, devices, alert rules and audit history."),
                 ("Storage", "PostgreSQL for records; time-series tables for sensor history."),
                 ("Apps", "Streamlit now; a role-based web app later for staff, residents and family."),
                 ("Notifications", "Push, SMS and on-site audible alerts with acknowledgement and escalation.")]:
        with st.container(border=True):
            st.markdown(f"**{t}.** {d}")
    st.markdown("**Before any real use:** clinical and accessibility testing, privacy and legal review, consent processes, "
                "secure sign-in with audit trails, encryption, backups, device security, false-alarm testing, staff training and "
                "documented emergency procedures. Wearable integrations depend on each vendor's current API and terms.")

st.divider()
st.caption("CARELINK university concept prototype. Fictional sample data. Not for clinical or emergency use.")
