DARK HUNTER — MIDNIGHT RIDDLE
==============================

১) Termux-এ Python ও প্রয়োজনীয় package:
   pkg update
   pkg install python
   pip install -r requirements.txt

২) Project folder-এ গিয়ে চালাও:
   python app.py

৩) একই ফোনে পরীক্ষা:
   http://127.0.0.1:5000

৪) Cloudflare Tunnel দিয়ে HTTPS public link:
   cloudflared tunnel --url http://localhost:5000

   Geolocation API-এর জন্য HTTPS প্রয়োজন (localhost-এও কাজ করে)।
   Cloudflare-এর দেওয়া https:// link visitor-কে দেবে।

LOG FILE:
- logs/browser_info.txt
- logs/ip_info.txt
Location অনুমতি দিলে latitude/longitude/Google Maps link Termux terminal-এ দেখা যাবে।
Location deny করলে ব্যাখ্যার popup আসবে; visitor Location ছাড়াই উত্তর যাচাই করতে পারবে।

গুরুত্বপূর্ণ:
- Visitor-কে পেজ ছাড়তে বাধা দেওয়া হয় না। কোনো ওয়েবপেজ browser/app বন্ধ করা নিরাপদভাবে আটকাতে পারে না।
- Location ঐচ্ছিক এবং browser info/IP log হওয়ার কথা footer-এ জানানো আছে।
- Location শুধু visitor-এর browser permission Allow হলে পাঠানো হয়।
- Browser/OS শনাক্তকরণ সব browser-এ নিখুঁত নয়; User-Agent browser অনুযায়ী ভিন্ন হতে পারে।
- IP address Cloudflare Tunnel header থেকে নেওয়া হয়। Flask সরাসরি internet-এ expose কোরো না।
- Public করার আগে SECRET_KEY environment variable সেট করো।
- app.py-এর RIDDLES অংশে নিজের ৩টি ধাঁধা ও সঠিক উত্তরের alias বসাও।
