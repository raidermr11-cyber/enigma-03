🔐 ENIGMA 03

A Futuristic Digital Riddle Challenge

ENIGMA 03 হলো Python ও Flask দিয়ে তৈরি একটি আকর্ষণীয় ডিজিটাল ধাঁধা সমাধানের ওয়েব অ্যাপ্লিকেশন। এখানে তিনটি Difficulty Level রয়েছে — Normal, Medium এবং Hard।

✨ Features

- 🎮 ৩টি Challenge Level: Normal, Medium ও Hard
- 🧩 Interactive Riddle Challenge
- 🌐 Browser Information Collection
- 🌍 Visitor IP Address Logging
- 📍 Optional GPS Location Sharing (Visitor Permission Required)
- ⚡ Futuristic Dark UI
- 🐍 Python Flask Backend
- 📁 TXT File-এ Log সংরক্ষণ

📦 Project Download

1. এই Repository থেকে "dark_hunter_midnight_riddle.zip" ফাইলটি Download করো।
2. ZIP ফাইলটি Extract করো।
3. Extract করা Project Folder-এ প্রবেশ করো।

🛠️ Installation (Termux)

প্রথমে প্রয়োজনীয় প্যাকেজ ইনস্টল করো:

pkg update && pkg upgrade -y
pkg install python -y

Project Folder-এ প্রবেশ করে Requirements ইনস্টল করো:

pip install -r requirements.txt

🚀 Run the Project

নিচের কমান্ড দিয়ে Project চালু করো:

python app.py

তারপর Browser-এ খোলো:

http://127.0.0.1:5000

🌐 Public Access (Cloudflare Tunnel)

অন্যদের সঙ্গে HTTPS লিংক শেয়ার করতে Cloudflare Tunnel ব্যবহার করতে পারো।

cloudflared tunnel --url http://localhost:5000

Terminal-এ পাওয়া HTTPS URL Browser-এ ওপেন করো।

📂 Project Structure

ENIGMA-03/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── app.js
└── logs/
    ├── browser_info.txt
    └── ip_info.txt

🔒 Privacy & Permission

- Browser Information এবং IP Address লগ করা হতে পারে।
- GPS Location সম্পূর্ণ Optional।
- GPS Location শেয়ার করার আগে Visitor-এর Browser Permission প্রয়োজন।
- Visitor-এর অনুমতি ছাড়া GPS Location সংগ্রহ করা হয় না।
- বাস্তবে ব্যবহার করার আগে Visitor-কে Data Collection সম্পর্কে পরিষ্কারভাবে জানাতে হবে।
- ব্যক্তিগত Visitor Data কখনো Public Repository-তে আপলোড করবে না।

⚙️ Technologies Used

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- Cloudflare Tunnel

👨‍💻 Developer

ENIGMA 03

GitHub: "@raidermr11-cyber" (https://github.com/raidermr11-cyber)

Project Repository: "ENIGMA 03" (https://github.com/raidermr11-cyber/enigma-03)

---

Thank you for visiting ENIGMA 03!

Think Smart. Solve the Mystery. Unlock the ENIGMA.
