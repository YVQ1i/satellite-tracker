# 🛰️ متتبّع الأقمار الصناعية 3D

## How to run (PyCharm)
1. Unzip the folder, then in PyCharm: **File > Open** and choose the `satellite_tracker_3d` folder.
2. If PyCharm shows a yellow bar saying requirements are not installed, click **Install requirements**.
   (Or in PyCharm's Terminal: `pip install streamlit`.)
3. Open `app.py` and press the green **Run ▶** button. The app opens in the browser by itself.

An internet connection is needed, because the 3D library (three.js) loads from the internet.

## التشغيل (PyCharm)
1. فك الملف المضغوط، وبـ PyCharm: **File > Open** واختار فولدر `satellite_tracker_3d`.
2. إذا طلع شريط أصفر بيحكي إنه المكتبات مش منزّلة، اضغط **Install requirements** (أو بالـ Terminal: `pip install streamlit`).
3. افتح `app.py` واضغط زر **Run ▶** الأخضر، والبرنامج بيفتح بالمتصفح لحاله.

لازم يكون في إنترنت، لأنه مكتبة three.js بتتحمّل من الإنترنت.

## الملفات
- `app.py`: كود البايثون. الحسابات والواجهة من الكتيّب، والجزء رقم 7 بيعرض الكرة الثلاثية الأبعاد.
- `assets/globe.html`: صفحة الكرة الأرضية (three.js)، وبايثون بيعبّي فيها الأقمار.
- `assets/textures/`: صور الأرض بدقة 8K والتضاريس وأضواء المدن والغيوم والقمر (NASA)، وخريطة درب التبانة (ESA/Gaia/DPAC).
- `assets/models/`: نماذج NASA لـ ISS وهابل وLandsat وNOAA.

خلّي مجلد `assets` جنب `app.py` بنفس المكان.
