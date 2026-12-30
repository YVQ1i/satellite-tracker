# =====================================================================
#   متتبّع الأقمار الصناعية  -  Satellite Tracker (Streamlit GUI)
#
#   جامعة الشرق الأوسط - Middle East University (MEU)
#   Course: Introduction to Programming for Business Intelligence
#   الدكتور: د. خالد الضرابعة
#   Main idea: Yousef Thamer (202610608)
#   Assistants & contributors: Jana Al-Raggad (202511819), Nataly Massadeh (202610107),
#                              Fayez Batarseh (202520031)
#
#   الكود مبني فقط على مواضيع الكتيّب:
#   Variables, Data Types, Operators, if/elif/else, for/while loops,
#   Strings, Lists, Tuples, Dictionaries, Sets, Functions, Recursion,
#   Exception Handling, Streamlit GUI
#
#   التشغيل:   streamlit run app.py
#
#   نسخة 3D: نفس حسابات الكتيّب، والكرة الأرضية الثلاثية الأبعاد
#   (القمر والشمس ونماذج NASA) بتنعرض داخل Streamlit.
#   الجزء رقم 7 تحت (عرض الكرة) بيستخدم أشياء مش من الكتيّب:
#   base64 و json و streamlit.components - وكل الباقي من الكتيّب.
#
#   ملاحظة: هذه محاكاة تعليمية بمدار دائري مبسّط. الارتفاعات والميلان
#   قريبة من الحقيقية، لكن مواقع البداية افتراضية (ليست بيانات حيّة).
# =====================================================================

import streamlit as st

# ---- خارج الكتيّب: بس لعرض الكرة الأرضية الثلاثية الأبعاد ----
import base64
import json
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # find assets/ wherever the app is started from (PC or Streamlit Cloud)
import streamlit.components.v1 as components

# ---- زر Run الأخضر بـ PyCharm: إذا انشغل الملف كـ Python عادي، بيشغّل حاله بـ Streamlit ----
def _started_with_streamlit():
    try:
        from streamlit import runtime
        return runtime.exists()
    except Exception:
        return True

if __name__ == "__main__" and not _started_with_streamlit():
    import socket, sys, threading, time, webbrowser
    from streamlit.web import cli as stcli

    def _open_browser_when_ready():
        for _ in range(240):                                    # up to 2 minutes
            try:
                socket.create_connection(("localhost", 8501), 1).close()
                webbrowser.open("http://localhost:8501")
                return
            except OSError:
                time.sleep(0.5)

    threading.Thread(target=_open_browser_when_ready, daemon=True).start()
    sys.argv = ["streamlit", "run", os.path.abspath(__file__),
                "--server.port", "8501", "--server.headless", "true"]   # headless: no e-mail question
    sys.exit(stcli.main())

# الصفحة بعرض الشاشة كلها (لازم يكون أول أمر Streamlit)
st.set_page_config(page_title="متتبّع الأقمار الصناعية", page_icon="🛰️", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Kufi+Arabic:wght@400;600;700&display=swap');
.stApp { direction: rtl; background: radial-gradient(ellipse at 50% 0%, #0f1a33 0%, #04060c 65%); color: #eef3ff; }
[data-testid="stHeader"] { background: transparent; }
.block-container { padding: 1rem 1.5rem; max-width: 100%; }
h1, h2, h3, p, li, label, .stMarkdown, [data-testid="stCaptionContainer"], [data-testid="stText"] {
  font-family: "Noto Kufi Arabic", sans-serif !important; text-align: right; }
h1 { font-weight: 700; }
h2 { color: #ffb020; border-bottom: 1px solid #26314d; padding-bottom: .3rem; }
[data-testid="stAlert"] { direction: rtl; text-align: right; }
[data-baseweb="slider"] { direction: ltr; }
.team { display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 10px; margin: 4px 0 14px;
        direction: ltr; text-align: left; }
.team div { background: #0d1322; border: 1px solid #26314d; border-left: 4px solid #4aa3ff; border-radius: 12px;
            padding: 10px 14px; font-family: "Segoe UI", system-ui, sans-serif; }
.team .main { border-left-color: #ffb020; background: linear-gradient(90deg, rgba(255,176,32,.16), #0d1322); }
.team small { display: block; color: #94a0bd; font-size: 12px; text-transform: none; }
.team b { color: #eef3ff; font-size: 16px; }
.team .main b { color: #ffb020; font-size: 18px; }
.team .id { color: #94a0bd; font-weight: 400; font-size: 13px; font-family: Consolas, monospace; }
.team .main .id { display: block; color: #ffcf7a; margin-top: 2px; }
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------------
# 1) الثوابت  (Lab 3: Variables & Data Types)
# ---------------------------------------------------------------------
PI = 3.141592653589793
EARTH_RADIUS = 6371.0             # نصف قطر الأرض (km)
MU = 398600.4418                  # ثابت جاذبية الأرض (km^3 / s^2)
EARTH_ROTATION = 360 / 1436.07    # دوران الأرض: درجة لكل دقيقة



# ---------------------------------------------------------------------
# 2) قاعدة بيانات الأقمار  (Lab 11: Dictionaries)
#    altitude    = الارتفاع عن سطح الأرض (km)
#    inclination = ميلان المدار عن خط الاستواء (درجة)
#    raan        = زاوية بداية المدار حول الأرض (درجة)
#    phase       = مكان القمر داخل مداره عند بداية المحاكاة (درجة)
#    model       = شكل القمر على الكرة الثلاثية الأبعاد
# ---------------------------------------------------------------------
SATELLITES = {
    "محطة الفضاء الدولية (ISS)": {
        "altitude": 420, "inclination": 51.6, "raan": 30, "phase": 0,
        "operator": "NASA", "type": "محطة فضائية مأهولة", "model": "iss"},
    "محطة تيانغونغ الصينية": {
        "altitude": 390, "inclination": 41.5, "raan": 120, "phase": 60,
        "operator": "CNSA", "type": "محطة فضائية مأهولة", "model": "tiangong"},
    "تلسكوب هابل الفضائي": {
        "altitude": 535, "inclination": 28.5, "raan": 200, "phase": 140,
        "operator": "NASA", "type": "تلسكوب فضائي", "model": "hubble"},
    "ستارلينك A": {
        "altitude": 550, "inclination": 53.0, "raan": 0, "phase": 0,
        "operator": "SpaceX", "type": "إنترنت فضائي", "model": "starlink"},
    "ستارلينك B": {
        "altitude": 550, "inclination": 53.0, "raan": 90, "phase": 45,
        "operator": "SpaceX", "type": "إنترنت فضائي", "model": "starlink"},
    "ستارلينك C": {
        "altitude": 550, "inclination": 53.0, "raan": 180, "phase": 90,
        "operator": "SpaceX", "type": "إنترنت فضائي", "model": "starlink"},
    "ستارلينك D": {
        "altitude": 550, "inclination": 53.0, "raan": 270, "phase": 135,
        "operator": "SpaceX", "type": "إنترنت فضائي", "model": "starlink"},
    "قمر الطقس NOAA-19": {
        "altitude": 870, "inclination": 99.2, "raan": 60, "phase": 200,
        "operator": "NOAA", "type": "أرصاد جوية", "model": "noaa"},
    "لاندسات 9": {
        "altitude": 705, "inclination": 98.2, "raan": 150, "phase": 300,
        "operator": "NASA", "type": "تصوير الأرض", "model": "landsat"},
    "سنتينل 6 (Sentinel-6)": {
        "altitude": 1336, "inclination": 66.0, "raan": 240, "phase": 20,
        "operator": "ESA", "type": "قياس مستوى البحار", "model": "sentinel"},
    "ون ويب (OneWeb)": {
        "altitude": 1200, "inclination": 87.9, "raan": 310, "phase": 250,
        "operator": "Eutelsat OneWeb", "type": "إنترنت فضائي", "model": "oneweb"},
    "قمر الملاحة GPS": {
        "altitude": 20200, "inclination": 55.0, "raan": 100, "phase": 0,
        "operator": "US Space Force", "type": "ملاحة", "model": "gps"},
    "عربسات (مدار ثابت)": {
        "altitude": 35786, "inclination": 0.0, "raan": 0, "phase": 30.5,
        "operator": "Arabsat", "type": "اتصالات - مدار ثابت", "model": "geo"},
}

# المدن كـ Tuples (Lab 10: Tuples)   الاسم -> (خط العرض, خط الطول)
CITIES = {
    "عمّان": (31.95, 35.93),
    "الرياض": (24.71, 46.68),
    "القاهرة": (30.04, 31.24),
    "دبي": (25.20, 55.27),
    "لندن": (51.51, -0.13),
    "نيويورك": (40.71, -74.01),
    "هيوستن (NASA)": (29.56, -95.09),
    "كيب كانافيرال (SpaceX)": (28.39, -80.60),
    "طوكيو": (35.68, 139.69),
    "سيدني": (-33.87, 151.21),
}

# اليابسة كمستطيلات تقريبية: (lat_min, lat_max, lon_min, lon_max)
# قائمة من التوبل (Lab 8 + Lab 10)
LAND_BOXES = [
    # North America
    (55, 71, -168, -141), (50, 70, -141, -95), (50, 63, -78, -56),
    (45, 52, -95, -60), (70, 80, -120, -65), (60, 83, -55, -20),
    (30, 50, -125, -70), (25, 31, -83, -80), (23, 32, -115, -97),
    (15, 23, -106, -87), (8, 16, -92, -77),
    # South America
    (0, 12, -80, -50), (-15, 0, -80, -35), (-25, -15, -70, -40),
    (-40, -25, -72, -50), (-55, -40, -75, -64),
    # Europe
    (36, 44, -10, 3), (50, 58, -6, 2), (43, 55, -2, 30),
    (55, 71, 5, 30), (38, 46, 8, 18), (45, 75, 30, 180),
    # Middle East
    (36, 42, 26, 45), (12, 30, 35, 58), (25, 40, 44, 63), (29, 37, 34, 44),
    # Africa
    (5, 37, -17, 33), (5, 15, 33, 51), (-5, 5, 8, 42), (-35, -5, 12, 40),
    (-25, -12, 43, 50),
    # Asia
    (25, 45, 60, 75), (8, 30, 68, 90), (20, 45, 75, 122), (10, 25, 92, 110),
    (1, 10, 100, 104), (34, 42, 125, 130), (31, 45, 130, 145),
    (5, 18, 120, 126), (-5, 5, 95, 106), (-4, 7, 109, 119),
    (-8, -6, 105, 115), (-10, -1, 131, 150),
    # Australia & New Zealand
    (-38, -11, 114, 153), (-43, -40, 145, 148), (-46, -35, 167, 178),
    # Antarctica
    (-90, -66, -180, 180),
]


# ---------------------------------------------------------------------
# 3) دوال رياضية مكتوبة يدوياً  (Lab 12: Functions + Recursion)
#    الكتيّب ما شرح مكتبة math، فبنينا sin و asin بأنفسنا
# ---------------------------------------------------------------------
def factorial(n):
    """المضروب باستخدام الاستدعاء الذاتي - نفس مثال Lab 12"""
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)


# نحسب المضروبات مرة وحدة ونخزنها في قائمة (أسرع)
FACTORIALS = []
for k in range(30):
    FACTORIALS.append(factorial(k))


def to_radians(degrees):
    return degrees * PI / 180


def absolute(x):
    # Ternary Operator (Lab 4)
    return x if x >= 0 else -x


def square_root(x):
    if x <= 0:
        return 0.0
    return x ** 0.5          # الجذر = الأس 0.5 (Arithmetic Operators)


def sin_deg(angle):
    """جيب الزاوية بسلسلة تايلور: x - x^3/3! + x^5/5! - ..."""
    a = angle % 360
    if a > 180:
        a = a - 360
    x = to_radians(a)
    total = 0.0
    for k in range(13):
        n = 2 * k + 1
        term = (x ** n) / FACTORIALS[n]
        if k % 2 == 0:
            total += term
        else:
            total -= term
    return total


def cos_deg(angle):
    return sin_deg(angle + 90)


def asin_deg(value):
    """عكس الجيب بطريقة التنصيف (Bisection) باستخدام لوب"""
    if value >= 1:
        return 90.0
    if value <= -1:
        return -90.0
    low, high = -90.0, 90.0          # Multiple Assignment (Lab 3)
    for step in range(40):
        middle = (low + high) / 2
        if sin_deg(middle) < value:
            low = middle
        else:
            high = middle
    return (low + high) / 2


def acos_deg(value):
    return 90 - asin_deg(value)


def normalize_longitude(lon):
    lon = lon % 360
    if lon > 180:
        lon = lon - 360
    return lon


def atan2_deg(y, x):
    """زاوية النقطة (x, y) من -180 إلى 180"""
    rho = square_root(x * x + y * y)
    if rho == 0:
        return 0.0
    angle = asin_deg(y / rho)
    if x < 0:
        angle = 180 - angle
    return normalize_longitude(angle)


# ---------------------------------------------------------------------
# 4) فيزياء المدار  (Functions + Return Statement)
# ---------------------------------------------------------------------
def orbital_radius(altitude):
    return EARTH_RADIUS + altitude


def orbital_period(altitude):
    """زمن الدورة بالدقائق - قانون كبلر الثالث: T = 2*pi*sqrt(a^3/mu)"""
    a = orbital_radius(altitude)
    return 2 * PI * square_root(a ** 3 / MU) / 60


def orbital_speed(altitude):
    """سرعة القمر (km/s): v = sqrt(mu / a)"""
    return square_root(MU / orbital_radius(altitude))


def orbit_class(altitude):
    if altitude < 2000:
        return "LEO - مدار أرضي منخفض"
    elif altitude < 35586:
        return "MEO - مدار أرضي متوسط"
    elif altitude <= 35986:
        return "GEO - مدار ثابت بالنسبة للأرض"
    else:
        return "HEO - مدار مرتفع"


def satellite_vector(sat, minute):
    """اتجاه القمر من مركز الأرض (x, y, z) بعد عدد من الدقائق"""
    period = orbital_period(sat["altitude"])
    u = sat["phase"] + 360 * minute / period          # حركة القمر بمداره
    node = sat["raan"] - EARTH_ROTATION * minute      # الأرض تدور تحته
    inc = sat["inclination"]

    su, cu = sin_deg(u), cos_deg(u)
    si, ci = sin_deg(inc), cos_deg(inc)
    sn, cn = sin_deg(node), cos_deg(node)

    x = cn * cu - sn * su * ci
    y = sn * cu + cn * su * ci
    z = su * si
    return (x, y, z)


def satellite_position(sat, minute):
    """يرجّع (خط العرض, خط الطول) للنقطة اللي تحت القمر"""
    x, y, z = satellite_vector(sat, minute)           # Tuple Unpacking
    lat = asin_deg(z)
    lon = atan2_deg(y, x)
    # نشيل الصفر السالب (-0.00) من العرض
    if absolute(lat) < 0.005:
        lat = 0.0
    if absolute(lon) < 0.005:
        lon = 0.0
    return lat, lon


def observer_vector(lat, lon):
    return (cos_deg(lat) * cos_deg(lon),
            cos_deg(lat) * sin_deg(lon),
            sin_deg(lat))


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def look_from_city(sat, minute, city_lat, city_lon):
    """زاوية ارتفاع القمر فوق أفق المدينة + المسافة بينهم"""
    s = satellite_vector(sat, minute)
    o = observer_vector(city_lat, city_lon)
    cos_theta = dot(s, o)
    r = orbital_radius(sat["altitude"])
    ratio = EARTH_RADIUS / r

    distance = square_root(EARTH_RADIUS ** 2 + r ** 2
                           - 2 * EARTH_RADIUS * r * cos_theta)
    sin_theta = square_root(1 - cos_theta ** 2)
    if sin_theta == 0:
        elevation = 90.0 if cos_theta > 0 else -90.0
    else:
        t = (cos_theta - ratio) / sin_theta
        elevation = asin_deg(t / square_root(1 + t * t))
    return elevation, distance


def above_horizon(sat, minute, city_lat, city_lon, min_elevation=10):
    """فحص سريع قبل حساب الزاوية بالضبط (Default Argument)"""
    s = satellite_vector(sat, minute)
    o = observer_vector(city_lat, city_lon)
    if dot(s, o) <= EARTH_RADIUS / orbital_radius(sat["altitude"]):
        return False, -90.0
    elevation, distance = look_from_city(sat, minute, city_lat, city_lon)
    return elevation >= min_elevation, elevation


def predict_passes(sat, start_minute, hours, city_lat, city_lon,
                   min_elevation=10):
    """يرجّع قائمة مرورات، كل مرور Tuple: (بداية, نهاية, أعلى زاوية)"""
    passes = []
    in_pass = False
    pass_start = 0
    best = -90.0
    end_minute = start_minute + hours * 60

    for minute in range(start_minute, end_minute + 1):
        visible, elevation = above_horizon(sat, minute, city_lat, city_lon,
                                           min_elevation)
        if visible:
            if not in_pass:
                in_pass = True
                pass_start = minute
                best = elevation
            elif elevation > best:
                best = elevation
        elif in_pass:
            passes.append((pass_start, minute - 1, best))
            in_pass = False

    if in_pass:
        passes.append((pass_start, end_minute, best))
    return passes


def nearest_city(lat, lon):
    """أقرب مدينة للنقطة اللي تحت القمر (Loop على Dictionary)"""
    point = observer_vector(lat, lon)
    best_name = ""
    best_distance = 99999999.0
    for name, (c_lat, c_lon) in CITIES.items():
        angle = acos_deg(dot(point, observer_vector(c_lat, c_lon)))
        distance = EARTH_RADIUS * to_radians(angle)
        if distance < best_distance:
            best_distance = distance
            best_name = name
    return best_name, best_distance


def format_time(minute):
    """يحوّل الدقائق لصيغة يوم/ساعة/دقيقة (// و %)"""
    day = minute // 1440 + 1
    hour = (minute % 1440) // 60
    mins = minute % 60
    return f"Day {day} - {hour:02d}:{mins:02d}"


def describe_position(lat, lon):
    """وصف نصي لموقع القمر (Strings + Conditions)"""
    ns = "شمال" if lat >= 0 else "جنوب"
    ew = "شرق" if lon >= 0 else "غرب"
    text = f"{absolute(lat):.2f}° {ns}  ،  {absolute(lon):.2f}° {ew}"
    return text


# ---------------------------------------------------------------------
# 5) يابسة ولا بحر؟  (Lists + Tuples + Loops)
# ---------------------------------------------------------------------
def is_land(lat, lon):
    for lat_min, lat_max, lon_min, lon_max in LAND_BOXES:
        if lat_min <= lat <= lat_max and lon_min <= lon <= lon_max:
            return True
    return False


# ---------------------------------------------------------------------
# 7) الكرة الأرضية الثلاثية الأبعاد  (خارج الكتيّب)
#    بايثون بيجهّز قائمة الأقمار، وبيحطها مع الصور ونماذج NASA
#    داخل صفحة three.js وبيعرضها بـ components.html
# ---------------------------------------------------------------------
TEXTURES = ["earth-day.jpg", "earth-night.jpg", "earth-bump.jpg",
            "earth-water.jpg", "clouds.jpg", "moon.jpg", "sky.jpg"]
MODELS = ["iss.json", "hubble.json", "landsat.json", "noaa.json", "sentinel6.json", "ssl1300.json"]


@st.cache_data
def load_assets():
    """يقرأ قالب الصفحة والصور والنماذج مرة وحدة بس (cache)"""
    with open("assets/globe.html", encoding="utf-8") as f:
        template = f.read()
    with open("assets/land.json", encoding="utf-8") as f:
        land = f.read()
    textures = {}
    for name in TEXTURES:
        with open("assets/textures/" + name, "rb") as f:
            textures[name] = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()
    models = {}
    for name in MODELS:
        with open("assets/models/" + name, encoding="utf-8") as f:
            models[name] = f.read()
    return template, land, textures, models


@st.cache_data
def build_globe_page(sat_list_json):
    template, land, textures, models = load_assets()
    page = template.replace("__SATS__", sat_list_json)
    page = page.replace("__LAND__", land)
    page = page.replace("__TEX__", json.dumps(textures))
    page = page.replace("__MODELS__", json.dumps(models))
    return page


def show_globe(selected_names):
    sat_list = []
    for name in selected_names:                 # نفس الأقمار المختارة من بايثون
        info = catalog[name]
        sat_list.append({"name": name, "altitude": info["altitude"],
                         "inclination": info["inclination"], "raan": info["raan"],
                         "phase": info["phase"], "operator": info["operator"],
                         "type": info["type"], "model": info["model"]})
    try:
        page = build_globe_page(json.dumps(sat_list))
        components.html(page, height=900)
        st.caption("اسحب لتدوير الأرض • اضغط على أي قمر • 🔍 للتقريب • 🌙 و ☀️ للقمر والشمس")
    except FileNotFoundError as e:
        st.error("ملف ناقص من مجلد assets: " + str(e.filename))


# ---------------------------------------------------------------------
# 6) واجهة المستخدم  (Lab 14: Streamlit GUI)
# ---------------------------------------------------------------------
st.markdown("""
<div class="team" dir="ltr">
  <div class="main"><small>Main Idea</small><b>Yousef Thamer</b><span class="id">202610608</span></div>
  <div><small>Assistants &amp; Contributors</small><b>Jana Al-Raggad <span class="id">202511819</span><br>Nataly Massadeh <span class="id">202610107</span><br>Fayez Batarseh <span class="id">202520031</span></b></div>
  <div><small>Instructor</small><b>Dr. Khaled Al-Darabaa</b></div>
  <div><small>Course</small><b>Introduction to Programming for Business Intelligence</b></div>
  <div><small>University</small><b>Middle East University (MEU)</b></div>
</div>
""", unsafe_allow_html=True)

st.title("🛰️ متتبّع الأقمار الصناعية")
st.write("محاكاة لحركة أقمار NASA و SpaceX Starlink وغيرها حول الأرض")
st.info("محاكاة تعليمية بمدار دائري مبسّط - مواقع البداية افتراضية وليست بيانات حيّة")

# ---- نسخة من قاعدة البيانات (Dictionaries) ----
catalog = {}
for name, info in SATELLITES.items():
    catalog[name] = info

# ---- ب) الفلترة حسب الجهة المشغّلة  (Sets - Lab 11/12) ----
st.header("1) اختيار الأقمار")
all_operators = set()
for info in catalog.values():
    all_operators.add(info["operator"])

operator_list = list(all_operators)
operator_list.sort()
chosen_operators = st.multiselect("الجهات المشغّلة:", operator_list,
                                  default=operator_list)

hidden_operators = all_operators - set(chosen_operators)   # Set Difference
if len(hidden_operators) > 0:
    st.text("مخفية: " + ", ".join(hidden_operators))

filtered = []
for name, info in catalog.items():
    if info["operator"] in chosen_operators:
        filtered.append(name)


def show_dashboard(selected_names):
    st.header("2) الكرة الأرضية 🌍")
    show_globe(selected_names)

    main_name = st.selectbox("القمر الرئيسي للتتبّع:", selected_names)
    sat = catalog[main_name]

    minute = st.slider("⏱️ الزمن منذ بداية المحاكاة (دقيقة):",
                       min_value=0, max_value=2880, value=0, step=1)
    st.text("الوقت الحالي في المحاكاة: " + format_time(minute))

    # ---- ج) معلومات القمر ----
    st.header("3) معلومات " + main_name)
    period = orbital_period(sat["altitude"])
    speed = orbital_speed(sat["altitude"])
    lat, lon = satellite_position(sat, minute)

    st.write("**الجهة:**", sat["operator"], " | **النوع:**", sat["type"])
    st.write("**نوع المدار:**", orbit_class(sat["altitude"]))
    st.write(f"**الارتفاع:** {sat['altitude']:,} km  |  "
             f"**الميلان:** {sat['inclination']}°")
    st.write(f"**زمن الدورة:** {period:.1f} دقيقة  |  "
             f"**دورات باليوم:** {1440 / period:.2f}")
    st.write(f"**السرعة:** {speed:.2f} km/s  =  {speed * 3600:,.0f} km/h")
    st.success("📍 الموقع الآن: " + describe_position(lat, lon))

    place = "فوق اليابسة" if is_land(lat, lon) else "فوق المحيط"
    city, city_distance = nearest_city(lat, lon)
    st.text(f"{place} - أقرب مدينة من قائمتنا: {city} "
            f"(حوالي {city_distance:,.0f} km)")

    # ---- هـ) الرؤية من مدينتك ----
    st.header("4) هل القمر فوق مدينتك؟ 👀")
    location_mode = st.radio("الموقع:", ["اختيار مدينة", "إحداثيات مخصصة"])
    if location_mode == "اختيار مدينة":
        city_names = list(CITIES.keys())
        my_city = st.selectbox("المدينة:", city_names)
        my_lat, my_lon = CITIES[my_city]
    else:
        my_lat = st.number_input("خط العرض:", min_value=-90.0, max_value=90.0,
                                 value=31.95, format="%.2f")
        my_lon = st.number_input("خط الطول:", min_value=-180.0,
                                 max_value=180.0, value=35.93, format="%.2f")

    min_elev = st.slider("أقل زاوية فوق الأفق (درجة):", min_value=0,
                         max_value=45, value=10)

    elevation, distance = look_from_city(sat, minute, my_lat, my_lon)
    if elevation >= min_elev:
        st.success(f"✅ القمر ظاهر الآن! الزاوية {elevation:.1f}° "
                   f"والمسافة {distance:,.0f} km")
    elif elevation >= 0:
        st.warning(f"القمر فوق الأفق بس منخفض ({elevation:.1f}°)")
    else:
        st.error(f"القمر تحت الأفق الآن ({elevation:.1f}°) - "
                 f"المسافة {distance:,.0f} km")

    hours = st.slider("توقّع المرورات خلال كم ساعة؟", min_value=1,
                      max_value=24, value=12)
    if st.button("🔭 توقّع المرورات"):
        passes = predict_passes(sat, minute, hours, my_lat, my_lon, min_elev)
        if len(passes) == 0:
            st.warning("ما في مرورات فوق موقعك خلال هالفترة")
        else:
            st.success(f"لقينا {len(passes)} مرور")
            rows = []
            number = 1
            for start, end, best in passes:
                rows.append({
                    "#": number,
                    "البداية": format_time(start),
                    "النهاية": format_time(end),
                    "المدة (دقيقة)": end - start + 1,
                    "أعلى زاوية": f"{best:.1f}°",
                })
                number += 1
            st.write(rows)

    # ---- و) إحصائيات ----
    st.header("5) إحصائيات الأقمار المختارة 📊")
    count_by_operator = {}
    classes = set()
    fastest_name = ""
    fastest_speed = 0.0
    for name in selected_names:
        info = catalog[name]
        op = info["operator"]
        count_by_operator[op] = count_by_operator.get(op, 0) + 1
        classes.add(orbit_class(info["altitude"]).split(" - ")[0])
        v = orbital_speed(info["altitude"])
        if v > fastest_speed:
            fastest_speed = v
            fastest_name = name

    st.write("عدد الأقمار لكل جهة:", count_by_operator)
    class_list = list(classes)
    class_list.sort()
    st.write("أنواع المدارات الموجودة:", ", ".join(class_list))
    st.write(f"أسرع قمر: **{fastest_name}** بسرعة {fastest_speed:.2f} km/s")

    if st.checkbox("اعرض جدول كل الأقمار"):
        table = []
        for name in selected_names:
            info = catalog[name]
            s_lat, s_lon = satellite_position(info, minute)
            table.append({
                "القمر": name,
                "الجهة": info["operator"],
                "الارتفاع (km)": info["altitude"],
                "الدورة (دقيقة)": f"{orbital_period(info['altitude']):.1f}",
                "خط العرض": f"{s_lat:.2f}",
                "خط الطول": f"{s_lon:.2f}",
            })
        st.write(table)


if len(filtered) == 0:
    st.warning("اختار جهة وحدة على الأقل عشان تظهر الأقمار")
else:
    show_dashboard(filtered)

st.caption("Middle East University · Introduction to Programming for Business Intelligence · Dr. Khaled Al-Darabaa · "
           "Main idea: Yousef Thamer (202610608) · Assistants & contributors: Jana Al-Raggad (202511819), "
           "Nataly Massadeh (202610107), Fayez Batarseh (202520031)")
