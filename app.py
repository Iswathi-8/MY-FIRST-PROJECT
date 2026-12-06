import streamlit as st

st.set_page_config(page_title="Trichy Infotech", page_icon="💻", layout="wide")

# ---------- Content (edit here, not in the layout code) ----------
COMPANY = "Trichy Infotech"
TAGLINE = "Get what you think."
INTRO = ("Software development and web design for businesses of every size, "
         "built in Trichy, delivered anywhere.")

SERVICES = [
    ("🌐", "Domain Registration", "Find and secure the right name for your business."),
    ("🪟", "Windows Hosting", "Reliable hosting for ASP.NET and Windows apps."),
    ("🐧", "Linux Hosting", "Fast, affordable hosting for PHP, Python and more."),
    ("📧", "E-mail Hosting", "Professional email on your own domain."),
    ("🔒", "SSL Certificate", "Encrypt your site and earn visitor trust."),
]

PRODUCTS = [
    ("Web Designing", "Website creation, designing, re-design"),
    ("POS Billing & Stock", "Retail shops, supermarkets, agencies"),
    ("Accounting Software", "Small-scale industries & companies"),
    ("HR, Attendance & Payroll", "Factories, labour associations, offices"),
    ("Marketing Software", "Bulk SMS & bulk email"),
    ("CRM / HRMS / ERP", "Complete software in a single package"),
    ("Education Software", "Schools, colleges, training institutes"),
]

# ---------- Styling ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
#MainMenu, footer, header {visibility: hidden;}
.block-container {padding-top: 0; max-width: 1150px;}

.hero {
  margin: 0 -4rem 2.5rem -4rem; padding: 5rem 4rem 4.5rem 4rem; color: white;
  background: radial-gradient(circle at 80% 20%, #1e5eff55, transparent 45%),
              linear-gradient(135deg, #0b1220, #101c3a);
}
.hero h1 {font-size: 3.4rem; font-weight: 800; margin: 0 0 .5rem 0; line-height: 1.1;}
.hero h1 span {color: #4da3ff;}
.hero p {font-size: 1.2rem; color: #c3cde0; max-width: 620px;}
.btn {display:inline-block; margin-top:1rem; padding:.8rem 1.6rem; border-radius:10px;
      background:#2f7bff; color:white !important; text-decoration:none; font-weight:600;}

.section-title {font-size: 1.9rem; font-weight: 800; margin: 2.5rem 0 .3rem 0;}
.section-sub {color:#6b7280; margin-bottom: 1.2rem;}

.card {border:1px solid #e5e7eb; border-radius:14px; padding:1.3rem; height:100%;
       background:white; transition: all .2s ease; min-height: 150px;}
.card:hover {transform: translateY(-4px); box-shadow: 0 10px 25px #0f172a1a; border-color:#2f7bff;}
.card .icon {font-size: 1.8rem;}
.card h4 {margin: .5rem 0 .3rem 0; color:#0f172a;}
.card p {margin:0; color:#64748b; font-size:.92rem;}

.footer {text-align:center; color:#94a3b8; padding:2rem 0 1rem 0; font-size:.9rem;}
</style>
""", unsafe_allow_html=True)

# ---------- Hero ----------
st.markdown(f"""
<div class="hero">
  <div style="font-weight:600;color:#4da3ff;letter-spacing:.1em;">{COMPANY.upper()}</div>
  <h1>{TAGLINE.split()[0]} <span>{' '.join(TAGLINE.split()[1:])}</span></h1>
  <p>{INTRO}</p>
  <a class="btn" href="#contact">Start a project</a>
</div>
""", unsafe_allow_html=True)

# ---------- Services ----------
st.markdown('<div class="section-title">Our Services</div>'
            '<div class="section-sub">Everything you need to get online.</div>',
            unsafe_allow_html=True)
cols = st.columns(len(SERVICES))
for col, (icon, name, desc) in zip(cols, SERVICES):
    col.markdown(f'<div class="card"><div class="icon">{icon}</div>'
                 f'<h4>{name}</h4><p>{desc}</p></div>', unsafe_allow_html=True)

# ---------- Products ----------
st.markdown('<div class="section-title">Our Products</div>'
            '<div class="section-sub">Software built around how your business actually works.</div>',
            unsafe_allow_html=True)
for i in range(0, len(PRODUCTS), 4):
    row = PRODUCTS[i:i + 4]
    cols = st.columns(4)
    for col, (name, desc) in zip(cols, row):
        col.markdown(f'<div class="card"><h4>{name}</h4><p>{desc}</p></div>',
                     unsafe_allow_html=True)
    st.write("")

# ---------- About ----------
st.markdown('<div class="section-title">About us</div>', unsafe_allow_html=True)
st.write("Trichy Infotech is an upcoming software company in India. We take on "
         "software development and web design projects for clients of all types, "
         "customising every solution to the client's own business logic.")

# ---------- Careers ----------
st.markdown('<div class="section-title">Careers</div>', unsafe_allow_html=True)
st.info("We welcome students and freshers. Send your resume and GitHub link to the contact form below.")

# ---------- Contact ----------
st.markdown('<div id="contact"></div><div class="section-title">Contact</div>',
            unsafe_allow_html=True)
with st.form("contact"):
    c1, c2 = st.columns(2)
    name = c1.text_input("Your name")
    email = c2.text_input("Email")
    msg = st.text_area("How can we help?")
    sent = st.form_submit_button("Send message")
if sent:
    if name and email and msg:
        # Demo only: wire this to Formspree, Google Sheets or SMTP for real delivery.
        st.success(f"Thanks {name}, we'll get back to you soon.")
    else:
        st.warning("Please fill in all fields.")

st.markdown(f'<div class="footer">© 2026 {COMPANY}. All rights reserved.</div>',
            unsafe_allow_html=True)
