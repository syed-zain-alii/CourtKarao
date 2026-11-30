# CourtKarao — Real Data Routing & Workflow Architecture

This document outlines the end-to-end data flow, routing mechanisms, and transactional verification loops across the **CourtKarao** platform for real authenticated users (Venue Owners and Players).

---

## 1. Authentication & Session Routing Layer
- **Entry Points**: `/login` (supporting email/password, Google OAuth, and "Explore as Guest").
- **Strict Session Isolation**:
  - **Real Users (OAuth / Password)**: Authenticated via Supabase & Manus session cookies. Upon login, the app loads an **empty, pristine ledger** (0 bookings, 0 revenue, empty tournaments, and no mock courts) until the user or partner owners create real data.
  - **Guest Mode**: Triggered strictly via the "Explore as Guest" button. Injects pre-populated demo data so prospective users can preview app functionality without affecting production databases.

---

## 2. Venue & Court Onboarding Workflow (Owner Side)
1. **Venue Setup (`OwnerApp` → Settings Tab)**:
   - Owners enter their venue name, Karachi location (e.g., DHA Phase 6, Clifton, Gulshan), and upload multiple court photos.
   - Owners configure individual courts (**Court 1, Court 2, etc.**), assigning sport types (Padel, Cricket, Badminton, Pickleball, Futsal) and hourly rates.
2. **Database Persistence**: Saved directly to the `venues` and `courts` MySQL tables via tRPC mutations.
3. **Player Discovery (`PlayerApp` → Browse Courts)**:
   - Real-time queries fetch published courts from the database.
   - **Location Proximity (5km Radius)**: Courts are filtered and sorted relative to the player's selected Karachi neighborhood or GPS coordinates.
   - **Amenity Filters**: Players can toggle amenity buttons (*Washrooms, Cafeteria, Floodlights, Parking*) to instantly filter matching partner venues.

---

## 3. Booking & Payment Verification Workflow (The Core Routing Loop)
The transaction routing handles the revenue split between the Super Admin and Venue Owners without charging players platform fees:

1. **Slot Selection & Checkout (`PlayerApp`)**:
   - Player selects a court, date, and time slot.
   - Chooses a payment gateway (**JazzCash**, **EasyPaisa**, **Bank Account**, or **Cash**).
   - **20% Advance Split**: The system automatically calculates a **20% advance payment** (routed to the Super Admin account) and an **80% remaining owner payout**.
2. **Booking Submission (`pending_verification` state)**:
   - A unique secure QR Code token (`CK-XXXX-YYYY`) is generated.
   - The booking record is created in the database with status `pending_verification`.
   - An in-app notification is dispatched to both the player and the venue owner.
3. **Payment Proof Upload**:
   - The player transfers funds via JazzCash/EasyPaisa/Bank, takes a screenshot of the payment receipt, and uploads it via the "Upload Payment Proof" button on their active booking card.
4. **Owner Verification & QR Pass Unlocking (`OwnerApp`)**:
   - The venue owner sees the booking in their dashboard verification queue along with the player's uploaded payment proof screenshot link.
   - Once the owner verifies the transfer in their bank/easypaisa app, they click **"Verify Payment & Confirm"**.
   - The booking status updates to `confirmed`, instantly unlocking the interactive QR Code Pass for the player to scan at the venue gate.

---

## 4. Tournament Management & Brackets Workflow
1. **Creation (`OwnerApp` → Tournaments Tab)**:
   - Venue owners click **"Create Tournament Bracket"**, filling out a popup form with custom team names, sport category, entry fee, and prize pool.
   - Stored in the persistent `tournaments` database table.
2. **Real-Time Discovery (`PlayerApp` → Tournaments Tab)**:
   - Active tournaments appear instantly on the Player Dashboard.
   - Players can browse tournaments and join with one click by submitting their team name.
3. **Score Tracking & AI Validation**:
   - Owners update match scores round-by-round. An integrated AI validator checks scores for logical consistency before updating the dynamic bracket standings.
