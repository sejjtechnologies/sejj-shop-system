# SejjShop System

SejjShop is a modular, scalable shop management system built with emotional clarity and technical rigor. Designed for mobile-first deployment and persistent cloud storage, it empowers users to manage products, images, and transactions with full agency and inspectability.

---

## 🚀 Features

- 🛒 Product browsing and secure checkout
- 🔐 Admin dashboard with credential-based access
- 📦 Swift delivery logic and mobile money integration
- 🖼️ Persistent image storage via Supabase
- 📱 Responsive UI/UX with gradient cards and rounded edges
- 🧠 Atomic backend logic with UUIDs and unique constraints
- 🧾 Mobile-first receipt view and installable APK setup

---

## 🛠 Technologies

- **Frontend**: React Native / Expo  
- **Backend**: Flask (Python)  
- **Database**: PostgreSQL with Supabase  
- **Storage**: Supabase bucket integration  
- **Deployment**: GitHub + Render (optional)

---

## 📦 Installation

```bash
git clone https://github.com/sejjtechnologies/sejj-shop-system.git
cd sejj-shop-system
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
flask run