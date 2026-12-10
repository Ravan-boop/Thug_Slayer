# 🛡️ THUG SLAYER — Dada-Dadi ka Scam Guard

**Team CodingWolf · CodeVerse 2.0 (Top 100)**

A digital bodyguard prototype that helps senior citizens in India check suspicious
messages for common scams and alert their family.

🔗 **Live demo:** https://share.stlite.net/#https://github.com/Ravan-boop/Thug_Slayer/blob/main/code.py

## 🚨 Problem
Senior citizens lose savings to fake hospital emergencies, OTP and KYC requests,
"digital arrest" calls and lottery scams. Panic leaves no time to verify.

## 💡 Solution
Paste a suspicious SMS/WhatsApp message and get:
- a 🔴 RED / 🟡 YELLOW / 🟢 GREEN verdict with a 0–100 risk score
- the exact trigger phrases that were found
- advice in Hinglish, Hindi or English
- a 🔊 Hindi voice alert (browser text-to-speech)
- a one-click WhatsApp message to a family member

## ✨ Working features
- Rule-based scam scanner (regex + keywords, 10 scam patterns)
- Tri-colour result and risk score
- Hindi voice alert (Web Speech API, needs a device with a Hindi voice)
- Large-font mode for elders
- Family Alert: prepared WhatsApp message via wa.me link
- Scam Library (6 scam types), Scam Quiz, session Report
- Email/password sign-in in **demo mode** (accounts live only in the browser session)
- Pointer to the National Cyber Helpline **1930**

## 🧭 Roadmap (not built yet)
- Live call/SMS screening
- One-tap SOS with live location
- UPI fraud shield and WhatsApp scam-link guard
- ML classifier and deepfake-voice detection
- More Indian languages
- Real NCRP data (hotspot map and case counts are **sample data**)

## ⚙️ Tech stack
Python · Streamlit (stlite) · Pandas · Regex rule engine · Web Speech API

## ▶️ Run locally
pip install streamlit pandas
streamlit run streamlit_app.py

## ⚠️ Limitations
Rule-based, so it can miss new scam wording or flag harmless messages.
Hotspot map, case counts and live feed are demo data. If in doubt, call 1930
or report at cybercrime.gov.in.

## 🎯 Vision
Simple, vernacular cyber-safety tools for India's senior citizens.

## 👥 Team
- Rakshit Bhardwaj (Team Leader), B.Tech CSE, VIT Bhopal
- Dhruv Sen
