# 🌱 Res Q Bite — Food Waste Rescue & Redistribution Platform

> **“Rescue Food. Reduce Waste. Share Goodness.”**  
> *A modern, startup-grade circular food platform connecting restaurants, bakeries, supermarkets, NGOs, volunteers, and people in need.*

---

## 🌟 Executive Overview
Res Q Bite is a full-featured web application designed for zero-waste food rescue and community redistribution. It enables food businesses to list edible surplus meals, allows verified charitable trusts and food banks to claim batches in real-time, and dispatches volunteer couriers with thermal GPS tracking.

---

## 🎯 Key Features & Modules

### 1. 🍽 Find Food Marketplace (`#/find-food`)
* **Real-Time Surplus Listings**: Cooked meals, artisanal bread, organic vegetables, dairy packs, and catered box meals.
* **Smart Search & Filters**: Search by food name, donor, distance radius slider (2–25 km), category, dietary specifications (Vegetarian, Vegan, Non-Vegetarian), and sort by nearest/expiring soonest.
* **Dual View Switcher**: Interactive Grid Cards or Live Leaflet GPS Map view in Coimbatore.
* **Instant Claim Workflow**: One-tap reservation modal with digital receipt and automatic pickup dispatch.

### 2. ➕ Multi-Step Donation Wizard (`#/donate`)
* **4-Step Guided Wizard**:
  * *Step 1*: Food title, category, dietary classification, allergens, description, photo preset selection.
  * *Step 2*: Quantity (meals/kg/boxes), packaging type, storage temperature conditions.
  * *Step 3*: Pickup address, city, contact person, phone number, special kitchen entrance notes.
  * *Step 4*: Verification review and Good Samaritan **Food Safety Pledge** confirmation.
* **Live Dynamic Preview Card**: Real-time rendering of how the donation card will appear in the marketplace as you type.
* **Post-Submission Screen**: Unique Reference ID (`RQB-2026-XXXX`), status badge, and immediate link to tracking dispatch.

### 3. 🚴 Real-Time Courier GPS Tracking (`#/track/:id`)
* **7-Stage Visual Timeline**: *Donation Listed ➔ Claimed by NGO ➔ Volunteer Assigned ➔ Pickup Started ➔ Food Collected & Verified ➔ In Transit ➔ Delivered & Distributed*.
* **Interactive Presentation Demo Button**: *"Advance Step"* button allowing presentation examiners to simulate an entire courier delivery cycle live in seconds.
* **Verification OTP & Security**: Digital security PIN to guarantee authenticated handover.
* **Interactive Leaflet Route Map**: Visual path between donor kitchen, courier bike, and NGO distribution center.

### 4. 📊 Multi-Role User Dashboards (`#/dashboard`)
* **1-Click Persona Switcher Bar**: Switch instantly between **Food Donor (Restaurant)**, **NGO / Food Bank**, **Volunteer Courier**, and **Administrator**.
* **Donor Dashboard**: Active donations, total kg diverted from landfill, meals shared, CO₂e offset certificates, pickup dispatches, message inbox.
* **NGO Dashboard**: Available surplus feed, claimed food receipts, daily dining capacity tracker, verification badge status.
* **Volunteer Dashboard**: Available nearby pickup opportunities, active delivery route tracker with interactive advance simulation, logged volunteer hours, rating badges.

### 5. ⚡ Platform Admin Control Center (`#/admin`)
* **Interactive Chart.js Analytics**: Monthly food rescue trends (line chart), category distribution (doughnut chart).
* **Verification Queue**: Audit registration certificates (12A/80G) and approve non-profit organizations.
* **Donation Moderation & Audit Stream**: Real-time inspection of active batches.
* **Seed Data Reset**: 1-click restore to factory demo data.

### 6. 🌍 Environmental & Social Impact Dashboard (`#/impact`)
* **Interactive ESG Impact Calculator**: Slider to calculate meals created, kg CO₂e avoided, liters of water saved, and equivalent car miles offset.
* **UN Sustainable Development Goals (SDG)** alignment badges: SDG 2 (Zero Hunger), SDG 12 (Responsible Consumption), SDG 13 (Climate Action), SDG 17 (Partnerships).

### 7. 🛡 Food Safety, Standards & Compliance (`#/food-safety`)
* **2-Hour / 4-Hour Temperature Rule**: Critical temperature danger zone management (5°C to 60°C).
* **Suitable vs. Prohibited Foods Comparison**: Clear guidance on safe donations vs. rejected plate waste.
* **Good Samaritan Legal Framework**: Compliant with standard donation laws (FSSAI guidelines in India).

### 8. 🤝 Partner Organizations & Volunteers (`#/organizations`, `#/volunteers`)
* Comprehensive profiles for verified community food banks, orphanages, and senior citizen shelters.
* Complete volunteer registration form with vehicle types (Two-Wheeler, Eco Cargo EV, Car, Bicycle), availability slots, and emergency contacts.

### 9. 💬 In-App Messaging & Notifications (`#/messages`, Notification Tray)
* Simulated chat threads between Donors, NGOs, and Volunteer Couriers.
* Real-time toast notifications and interactive notification drawer with unread counters.

---

## 🚀 Quickstart & How to Run

### Run Local Python Server
In the terminal, run:
```bash
cd C:\Users\admin\.gemini\antigravity\scratch\res-q-bite
python server.py
```
Open **[http://localhost:8000](http://localhost:8000)** in any modern web browser.

---

## 🎬 Recommended 3-Minute Presentation Demo Flow
1. **Home Page**: Highlight the hero headline *"Good Food Deserves Another Chance."*, live impact counters (12,480+ meals, 4,250 kg saved), and the 4-step workflow.
2. **Find Food**: Filter by *Vegetarian* & distance slider. Toggle between **Grid View** and **Map View** to show Coimbatore markers.
3. **Claim Food**: Click *"Claim Food"* on any batch. Review the modal details and confirm the claim.
4. **Live Tracking**: Show the 7-step timeline and click *"Advance Step"* to demonstrate real-time delivery progression to the shelter.
5. **Donate Food**: Walk through the 4-step donation form, observe the live preview card on the right, and submit.
6. **Multi-Role Dashboards & Admin Center**: Use the top persona switcher to show the Donor, NGO, Volunteer, and Administrator analytics views.
7. **Impact Calculator**: Adjust the slider on the Impact page to compute real-time environmental equivalents.
