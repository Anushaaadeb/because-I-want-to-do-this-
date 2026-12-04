import streamlit as st
import pandas as pd
from datetime import datetime, date, time, timedelta
import random

st.set_page_config(page_title="CARELINK | Smart Assisted Living", page_icon="💙", layout="wide")

# Educational prototype only. All records and sensor readings are fictional.
st.markdown("""
<style>
.main {background:#f6f8fc}
.block-container {padding-top:1.4rem; padding-bottom:2rem}
div[data-testid="stMetric"] {background:white;border:1px solid #e6eaf1;padding:12px 14px;border-radius:12px}
div[data-testid="stTabs"] button {font-weight:600}
.care-note {background:#eef5ff;border-left:4px solid #4779c7;padding:12px 15px;border-radius:8px}
.warning-note {background:#fff6e5;border-left:4px solid #d99a25;padding:12px 15px;border-radius:8px}
</style>
""", unsafe_allow_html=True)

# --------------------------- Session data ---------------------------
def initial_residents():
    return [
        {"ID":"CL-001","Name":"Meera Sharma","Age":78,"Room":"A-102","Care level":"Assisted living",
         "Cognitive support":"Memory and routine support","Status":"Stable","Conditions":"Hypertension (demo)",
         "Allergies":"None recorded (demo)","Emergency contact":"Demo contact – daughter",
         "Routine":"Wakes around 7:00 AM; breakfast around 8:00 AM; afternoon music.",
         "Preferences":"Classical music, gardening, family photographs.",
         "Care notes":"Use a calm tone, one instruction at a time, and familiar visual cues."},
        {"ID":"CL-002","Name":"Arun Menon","Age":82,"Room":"B-204","Care level":"Assisted living",
         "Cognitive support":"Routine support","Status":"Stable","Conditions":"Type 2 diabetes (demo)",
         "Allergies":"Penicillin (demo)","Emergency contact":"Demo contact – son",
         "Routine":"Quiet morning; short accompanied afternoon walk.",
         "Preferences":"Reading, old film music, tea.",
         "Care notes":"Allow extra time to respond; explain changes calmly."},
        {"ID":"CL-003","Name":"Fatima Khan","Age":75,"Room":"A-108","Care level":"Assisted living",
         "Cognitive support":"Independent","Status":"Needs review","Conditions":"Not entered",
         "Allergies":"Not entered","Emergency contact":"Demo contact – niece",
         "Routine":"Enjoys breakfast with other residents.",
         "Preferences":"Painting and group activities.",
         "Care notes":"Ask before offering assistance; respect personal space."},
        {"ID":"CL-004","Name":"Joseph D'Souza","Age":86,"Room":"C-301","Care level":"Higher support",
         "Cognitive support":"Dementia-friendly support","Status":"Stable","Conditions":"Osteoarthritis (demo)",
         "Allergies":"Latex (demo)","Emergency contact":"Demo contact – nephew",
         "Routine":"Prefers a consistent morning routine and early dinner.",
         "Preferences":"Choir music, family stories, plants.",
         "Care notes":"Offer reassurance; avoid rushing; check mobility support plan."},
    ]

if "residents" not in st.session_state:
    st.session_state.residents = initial_residents()
if "meds" not in st.session_state:
    st.session_state.meds = pd.DataFrame([
        ["Meera Sharma","Example medication A","08:00","1 tablet","Pending"],
        ["Meera Sharma","Example medication B","20:00","1 tablet","Given"],
        ["Arun Menon","Example medication C","09:00","As prescribed","Pending"],
        ["Joseph D'Souza","Example medication D","18:00","As prescribed","Pending"],
    ], columns=["Resident","Medication (demo)","Scheduled time","Dose (demo)","Status"])
if "alerts" not in st.session_state:
    now = datetime.now()
    st.session_state.alerts = [
        {"Time":now-timedelta(minutes=8),"Resident":"Fatima Khan","Event":"Vital reading review",
         "Location":"Room A-108","Priority":"Review","Status":"Open",
         "Details":"Example sensor value outside a fictional configured range. Verify the measurement."},
        {"Time":now-timedelta(minutes=26),"Resident":"Meera Sharma","Event":"Doorway activity",
         "Location":"East corridor","Priority":"Routine","Status":"Acknowledged",
         "Details":"Routine doorway event recorded. No emergency indicated."},
        {"Time":now-timedelta(hours=2),"Resident":"Joseph D'Souza","Event":"Medication task",
         "Location":"Room C-301","Priority":"Attention","Status":"Resolved",
         "Details":"Example medication task recorded by staff."},
    ]
if "sensor_log" not in st.session_state:
    st.session_state.sensor_log = pd.DataFrame([
        [datetime.now()-timedelta(minutes=3),"A-102","Motion","Movement detected","Normal"],
        [datetime.now()-timedelta(minutes=7),"A-108","Wearable","Heart rate sample: 82 bpm","Normal"],
        [datetime.now()-timedelta(minutes=12),"C-301","Door sensor","Door opened","Normal"],
        [datetime.now()-timedelta(minutes=18),"B-204","BP monitor","Reading received (demo)","Normal"],
    ], columns=["Timestamp","Zone","Device","Event / sample","State"])

def add_alert(resident, event, location, priority, details):
    st.session_state.alerts.insert(0, {
        "Time":datetime.now(),"Resident":resident,"Event":event,"Location":location,
        "Priority":priority,"Status":"Open","Details":details
    })

def resident_names():
    return [r["Name"] for r in st.session_state.residents]

# ------------------------------- Sidebar -------------------------------
with st.sidebar:
    st.markdown("# 💙 CARELINK")
    st.caption("Smart assisted-living management prototype")
    page = st.radio("NAVIGATION", [
        "Command centre","Resident profiles","Health monitoring","Medication management",
        "Safety & emergency alerts","Dementia-friendly care","IoT device management",
        "Care team & tasks","Reports & analytics","System architecture"
    ])
    st.divider()
    st.markdown("**Facility status**")
    st.success("Demo system online")
    st.caption("Last interface refresh: " + datetime.now().strftime("%d %b %Y, %H:%M:%S"))
    st.caption("All names, records and readings are fictional.")

st.title("💙 CARELINK")
st.caption("An intelligent IoT-based assisted-living and elderly healthcare ecosystem")
st.markdown('<div class="warning-note"><b>Prototype notice:</b> This is a university-project mock application using fictional data. It is not a medical device, does not provide diagnosis, and must not be used to make real care decisions. Do not enter real patient information.</div>', unsafe_allow_html=True)

# ---------------------------- Command centre ----------------------------
if page == "Command centre":
    st.subheader("Facility command centre")
    c1,c2,c3,c4,c5 = st.columns(5)
    c1.metric("Residents",len(st.session_state.residents))
    c2.metric("Devices online","18 / 20","Demo status")
    c3.metric("Open alerts",sum(a["Status"]=="Open" for a in st.session_state.alerts))
    c4.metric("Medication pending",int((st.session_state.meds["Status"]=="Pending").sum()))
    c5.metric("Care tasks due","6","Demo count")
    st.divider()
    left,right = st.columns([1.35,1])
    with left:
        st.markdown("### Alert queue")
        for a in st.session_state.alerts[:5]:
            icon = "🔴" if a["Priority"]=="Emergency" else ("🟠" if a["Priority"]=="Attention" else "🔵")
            st.markdown(f"**{icon} {a['Event']} — {a['Resident']}**  \n{a['Location']} · {a['Time'].strftime('%H:%M')} · {a['Status']}")
            st.caption(a["Details"])
        if not st.session_state.alerts:
            st.info("No alerts recorded.")
    with right:
        st.markdown("### Resident overview")
        df = pd.DataFrame(st.session_state.residents)[["Name","Room","Cognitive support","Status"]]
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.markdown("### Medication overview")
        st.dataframe(st.session_state.meds, use_container_width=True, hide_index=True)
    st.markdown("### Recent IoT events")
    st.dataframe(st.session_state.sensor_log.sort_values("Timestamp",ascending=False), use_container_width=True, hide_index=True)

# ---------------------------- Resident profiles ----------------------------
elif page == "Resident profiles":
    st.subheader("Resident directory and individual care profiles")
    names = resident_names()
    selected = st.selectbox("Select resident", names)
    r = next(x for x in st.session_state.residents if x["Name"]==selected)
    a,b,c = st.columns(3)
    a.metric("Resident ID",r["ID"])
    b.metric("Age",r["Age"])
    c.metric("Room",r["Room"])
    t1,t2,t3 = st.tabs(["Clinical profile","Personal preferences","Care plan"])
    with t1:
        st.write("**Care level:**",r["Care level"])
        st.write("**Cognitive support:**",r["Cognitive support"])
        st.write("**Current status:**",r["Status"])
        st.write("**Conditions:**",r["Conditions"])
        st.write("**Allergies:**",r["Allergies"])
        st.write("**Emergency contact:**",r["Emergency contact"])
    with t2:
        st.write("**Daily routine:**",r["Routine"])
        st.write("**Interests and preferences:**",r["Preferences"])
    with t3:
        st.write(r["Care notes"])
        st.info("In a real deployment, care plans must be created and reviewed by qualified staff with the resident and/or authorised representative.")
    st.divider()
    st.markdown("### Add a demo resident")
    with st.form("new_resident"):
        x1,x2,x3 = st.columns(3)
        new_name = x1.text_input("Full name")
        new_age = x2.number_input("Age",min_value=18,max_value=120,value=75)
        new_room = x3.text_input("Room number")
        care = st.selectbox("Care level",["Independent living","Assisted living","Higher support"])
        cognitive = st.selectbox("Cognitive support",["Independent","Routine support","Memory support","Dementia-friendly support"])
        routine = st.text_area("Routine and preferences")
        submitted = st.form_submit_button("Add demo profile")
        if submitted:
            if new_name.strip() and new_room.strip():
                new_id = f"CL-{len(st.session_state.residents)+1:03d}"
                st.session_state.residents.append({
                    "ID":new_id,"Name":new_name.strip(),"Age":int(new_age),"Room":new_room.strip(),
                    "Care level":care,"Cognitive support":cognitive,"Status":"New profile",
                    "Conditions":"Not entered","Allergies":"Not entered","Emergency contact":"Not entered",
                    "Routine":routine or "Not entered","Preferences":"Not entered","Care notes":"Not entered"
                })
                st.success(f"Added {new_name} as a fictional demo profile.")
                st.rerun()
            else:
                st.error("Please enter a name and room number.")

# ---------------------------- Health monitoring ----------------------------
elif page == "Health monitoring":
    st.subheader("Connected health monitoring")
    st.caption("Example readings only. Real devices require validated integrations and clinical review.")
    names = resident_names()
    selected = st.selectbox("Resident",names)
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Heart rate","78 bpm","Example")
    c2.metric("SpO₂","97 %","Example")
    c3.metric("Blood pressure","128/78 mmHg","Example")
    c4.metric("Glucose","—","No connected reading")
    st.markdown("### Record a sample reading")
    with st.form("health_sample"):
        kind = st.selectbox("Measurement",["Heart rate (bpm)","SpO₂ (%)","Systolic BP (mmHg)","Diastolic BP (mmHg)","Blood glucose (unit to be specified)","Temperature (°C)"])
        val = st.number_input("Value",value=80.0,step=1.0)
        measured = st.date_input("Measurement date",date.today())
        note = st.text_input("Context / source","Demo manual entry")
        submit = st.form_submit_button("Save sample reading")
        if submit:
            st.session_state.sensor_log.loc[len(st.session_state.sensor_log)] = [datetime.combine(measured,datetime.now().time()),"Resident profile",kind,f"{val:g} · {selected} · {note}","Demo"]
            st.success("Sample reading added to the demo event log.")
    st.markdown("### Monitoring design")
    st.write("- Store source device, timestamp, units, quality flags and resident association.")
    st.write("- Compare readings only with clinician-configured, resident-specific thresholds.")
    st.write("- Flag repeated or concerning readings for staff verification; do not diagnose.")
    st.write("- Show missing data and device disconnection clearly instead of treating missing values as normal.")

# ---------------------------- Medication management ----------------------------
elif page == "Medication management":
    st.subheader("Medication schedule and administration log")
    st.caption("Medication entries below are fictional placeholders, not treatment instructions.")
    st.dataframe(st.session_state.meds, use_container_width=True, hide_index=True)
    st.markdown("### Update a medication task")
    idx = st.selectbox("Select task",list(range(len(st.session_state.meds))),format_func=lambda i:f"{st.session_state.meds.iloc[i]['Resident']} · {st.session_state.meds.iloc[i]['Medication (demo)']} · {st.session_state.meds.iloc[i]['Scheduled time']}")
    status = st.selectbox("New status",["Pending","Given","Declined","Not available","Escalated"])
    staff = st.text_input("Staff initials / demo identifier")
    if st.button("Update medication log"):
        st.session_state.meds.loc[idx,"Status"] = status
        add_alert(st.session_state.meds.loc[idx,"Resident"],"Medication log updated","Medication station","Routine",f"Status: {status}; staff reference: {staff or 'Not entered'}.")
        st.success("Demo medication log updated.")
        st.rerun()
    st.markdown("### Add a scheduled item")
    with st.form("add_med"):
        resident = st.selectbox("Resident",resident_names(),key="med_res")
        med = st.text_input("Medication label (use fictional placeholder)")
        sched = st.time_input("Scheduled time",time(9,0))
        dose = st.text_input("Dose label (demo only)")
        if st.form_submit_button("Add schedule item"):
            if med.strip():
                st.session_state.meds.loc[len(st.session_state.meds)] = [resident,med.strip(),sched.strftime("%H:%M"),dose,"Pending"]
                st.success("Added fictional schedule item.")
                st.rerun()

# ---------------------------- Safety and alerts ----------------------------
elif page == "Safety & emergency alerts":
    st.subheader("Safety monitoring and alert management")
    st.markdown("### Create a simulated event")
    with st.form("simulate_alert"):
        resident = st.selectbox("Resident",resident_names())
        event = st.selectbox("Event type",["Possible fall – requires staff check","Unusual inactivity","Doorway / exit-zone event","SOS button pressed","Device disconnected","Environmental sensor warning","Other safety concern"])
        zone = st.text_input("Location / zone","Room / corridor (demo)")
        priority = st.selectbox("Priority",["Routine","Review","Attention","Emergency"])
        details = st.text_area("Event details","Simulated event for demonstration.")
        if st.form_submit_button("Generate demo alert"):
            add_alert(resident,event,zone,priority,details)
            st.success("Simulated alert added to the queue.")
            st.rerun()
    st.markdown("### Current alert queue")
    for i,a in enumerate(st.session_state.alerts):
        with st.expander(f"{'🔴' if a['Priority']=='Emergency' else '🟠' if a['Priority']=='Attention' else '🔵'} {a['Event']} · {a['Resident']} · {a['Status']}"):
            st.write(f"**Time:** {a['Time'].strftime('%d %b %Y, %H:%M:%S')}")
            st.write(f"**Location:** {a['Location']} | **Priority:** {a['Priority']}")
            st.write(a["Details"])
            if a["Status"]=="Open":
                if st.button("Acknowledge alert",key=f"ack{i}"):
                    st.session_state.alerts[i]["Status"]="Acknowledged"
                    st.rerun()
            elif a["Status"]=="Acknowledged":
                if st.button("Mark resolved",key=f"res{i}"):
                    st.session_state.alerts[i]["Status"]="Resolved"
                    st.rerun()
    st.markdown("### Alert escalation concept")
    st.write("Sensor event → backend rules → staff notification → acknowledgement timer → escalation to designated on-call staff.")
    st.warning("Do not rely on this prototype for emergency response. A real system needs tested local alarms, backup power, connectivity resilience, staffing procedures and clinical governance.")

# ---------------------------- Dementia-friendly care ----------------------------
elif page == "Dementia-friendly care":
    st.subheader("Dementia-friendly care companion")
    st.markdown('<div class="care-note"><b>Design principle:</b> The environment and care team adapt to the resident. The resident should not have to learn a complex app or repeatedly prove what they remember.</div>',unsafe_allow_html=True)
    selected = st.selectbox("Choose resident",resident_names(),key="dementia_res")
    r = next(x for x in st.session_state.residents if x["Name"]==selected)
    st.markdown("### Resident-facing orientation display (preview)")
    with st.container(border=True):
        st.markdown(f"## Good day, {r['Name'].split()[0]}")
        st.markdown(f"### {date.today().strftime('%A, %d %B %Y')}")
        st.write("Your care team is here if you need help.")
        st.info("A familiar activity or gentle reminder can appear here, based on the person's preferences.")
        st.markdown(f"**Today's familiar routine**  \n{r['Routine']}")
        st.markdown(f"**Things they enjoy**  \n{r['Preferences']}")
        st.caption("In production, use large text, a small number of choices, familiar images and accessible audio. Avoid time pressure.")
    st.markdown("### Caregiver guidance")
    st.write(r["Care notes"])
    st.markdown("### Record a wellbeing observation")
    with st.form("wellbeing"):
        observation = st.selectbox("Observation type",["Mood / comfort","Sleep pattern","Meal participation","Activity participation","Mobility change","Possible distress","Other"])
        description = st.text_area("Objective observation","Describe what was observed, without judgement.")
        action = st.text_input("Caregiver action / follow-up")
        if st.form_submit_button("Save demo observation"):
            add_alert(selected,f"Wellbeing observation: {observation}",r["Room"],"Routine",f"{description} Follow-up: {action}")
            st.success("Observation saved in the demo event log.")
            st.rerun()
    st.markdown("### Dementia-friendly design checklist")
    for item in ["Consistent routines and familiar cues","Clear signs and accessible wayfinding","Consent-based location and movement monitoring","Quiet, non-startling notifications","Caregiver review of changes in behaviour","Personalised communication and activity preferences"]:
        st.checkbox(item,key="check_"+item)

# ---------------------------- Devices ----------------------------
elif page == "IoT device management":
    st.subheader("IoT device registry")
    devices = pd.DataFrame([
        ["DEV-001","ESP32 motion sensor","A-102","Online","Movement / occupancy"],
        ["DEV-002","Door contact sensor","East corridor","Online","Doorway event"],
        ["DEV-003","Wearable health device","Meera Sharma","Online (simulated)","Activity / heart rate"],
        ["DEV-004","BP monitor","Nursing station","Offline (simulated)","Blood pressure"],
        ["DEV-005","Environmental sensor","Dining area","Online","Temperature / humidity"],
        ["DEV-006","SOS button","B-204","Online","Manual assistance request"],
        ["DEV-007","Smart lighting relay","C-301","Online","Pathway lighting"],
    ],columns=["Device ID","Device","Assigned zone / resident","Connection","Data type"])
    st.dataframe(devices,use_container_width=True,hide_index=True)
    st.markdown("### Add a device record")
    with st.form("device"):
        device_id = st.text_input("Device ID")
        device_name = st.text_input("Device name")
        device_zone = st.text_input("Assigned zone")
        device_type = st.selectbox("Data type",["Motion","Doorway","Wearable","Vitals","Environmental","SOS","Lighting","Other"])
        if st.form_submit_button("Register demo device"):
            if device_id.strip() and device_name.strip():
                st.session_state.sensor_log.loc[len(st.session_state.sensor_log)] = [datetime.now(),device_zone or "Unassigned",device_name,"Device registered · "+device_type,"Demo"]
                st.success("Device registration event added to log.")
                st.rerun()
    st.markdown("### Latest sensor events")
    st.dataframe(st.session_state.sensor_log.sort_values("Timestamp",ascending=False),use_container_width=True,hide_index=True)

# ---------------------------- Staff and tasks ----------------------------
elif page == "Care team & tasks":
    st.subheader("Care team coordination")
    staff = pd.DataFrame([
        ["ST-01","Nurse A","Nurse","Day shift","On duty"],
        ["ST-02","Caregiver B","Caregiver","Day shift","On duty"],
        ["ST-03","Nurse C","Nurse","Night shift","Off duty"],
        ["ST-04","Caregiver D","Caregiver","Night shift","Off duty"],
    ],columns=["Staff ID","Display name","Role","Shift","Status"])
    st.dataframe(staff,use_container_width=True,hide_index=True)
    tasks = pd.DataFrame([
        ["Meera Sharma","Morning wellbeing check","08:00","Pending"],
        ["Arun Menon","Accompanied walk (if appropriate)","16:00","Pending"],
        ["Fatima Khan","Review sample vital alert","Now","In progress"],
        ["Joseph D'Souza","Evening routine support","18:00","Pending"],
    ],columns=["Resident","Task","Due","Status"])
    st.markdown("### Care tasks")
    st.dataframe(tasks,use_container_width=True,hide_index=True)
    st.info("A real deployment should assign tasks to named, authorised staff and keep a timestamped audit trail of acknowledgements and handovers.")

# ---------------------------- Reports ----------------------------
elif page == "Reports & analytics":
    st.subheader("Reports and operational analytics")
    st.caption("Charts use fictional demonstration data.")
    a,b = st.columns(2)
    with a:
        st.markdown("### Illustrative alert categories")
        chart = pd.DataFrame({"Category":["Safety","Medication","Vitals","Device"],"Count":[5,3,4,2]}).set_index("Category")
        st.bar_chart(chart)
    with b:
        st.markdown("### Illustrative device availability")
        st.bar_chart(pd.DataFrame({"Devices":[18,2]},index=["Online","Offline"]))
    st.markdown("### Resident event history")
    st.dataframe(pd.DataFrame(st.session_state.alerts),use_container_width=True,hide_index=True)
    csv = pd.DataFrame(st.session_state.alerts).to_csv(index=False).encode("utf-8")
    st.download_button("Download demo alert log (CSV)",csv,"carelink_demo_alerts.csv","text/csv")

# ---------------------------- Architecture ----------------------------
elif page == "System architecture":
    st.subheader("Proposed technical architecture")
    stages = [
        ("1. Data sources","Wearables, BP / glucose devices, ESP32 motion sensors, door sensors, environmental sensors, SOS buttons."),
        ("2. Edge / gateway layer","Local gateway collects sensor events, timestamps them, buffers events during internet outages and supports local safety rules."),
        ("3. Communication","MQTT over TLS for device messaging; HTTPS APIs for web clients and supported third-party integrations."),
        ("4. Backend services","Python FastAPI services for resident records, device registry, event processing, medication logs, alert rules and audit records."),
        ("5. Data storage","PostgreSQL for structured records; time-series storage or partitioned event tables for sensor history; encrypted object storage for documents."),
        ("6. Application","Streamlit prototype now; production web application can use React or another frontend with role-based access."),
        ("7. Notifications","Push / SMS / email provider plus on-site audible alerts and staff escalation workflows."),
    ]
    for title,desc in stages:
        with st.container(border=True):
            st.markdown(f"**{title}**")
            st.write(desc)
    st.markdown("### Suggested technology stack")
    st.table(pd.DataFrame([
        ["Prototype UI","Streamlit"],
        ["Production frontend","React / Next.js"],
        ["Backend API","Python + FastAPI"],
        ["Database","PostgreSQL"],
        ["IoT messaging","MQTT broker (e.g. Mosquitto)"],
        ["Edge hardware","ESP32 + suitable certified sensors"],
        ["Charts","Plotly / Streamlit charts"],
        ["Authentication","Managed identity provider or secure OAuth/OIDC implementation"],
        ["Deployment","Docker + managed cloud or university server"],
    ],columns=["Layer","Suggested option"]))
    st.markdown("### Production design requirements")
    st.write("- Role-based access, least privilege, multi-factor authentication for staff, and complete audit logging.")
    st.write("- Encryption in transit and at rest, backups, retention controls and incident response.")
    st.write("- Device identity, secure provisioning, signed updates and monitoring for device tampering.")
    st.write("- Local operation for critical safety functions during internet outages.")
    st.write("- Clinical validation, accessibility testing, consent procedures and legal/privacy review.")
    st.write("- Fitbit and other wearable integrations depend on current API access, user authorisation, device compatibility and provider terms.")

st.divider()
st.caption("CARELINK university concept prototype • Fictional sample data • Not for clinical or emergency use")
