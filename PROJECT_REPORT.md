# CourtKarao — Comprehensive Project Report & Real Dashboard Architecture

## Executive Summary

**CourtKarao** is a premier sports court booking and tournament management SaaS platform designed specifically for Karachi, Pakistan. Built with a deep dark mode design system and Electric Lime (`#CCFF00`) accents, the platform delivers a high-performance experience for both sports enthusiasts (Players) and venue operators (Owners). 

This report details the architectural design, real-time data routing, payment verification loops, and interactive workflows powering the live **Player Dashboard** and **Owner Dashboard**.

---

## 1. Authentication & Session State Architecture

The platform enforces strict session security and data isolation:
- **Real Authenticated Users**: Sign in via Supabase Auth (Email/Password or Google OAuth). Real users initialize into a **clean, professional empty state** (zero pre-populated mock bookings, zero mock revenue, and blank ledgers) ensuring complete data privacy and enterprise-grade reliability.
- **Guest Mode**: Accessed exclusively via the "Explore as Guest" portal. This mode provides pre-populated demonstration data so prospective users can explore features without modifying production tables.

---

## 2. Player Dashboard Architecture & Workflows

The Player Dashboard is structured around an intuitive sidebar layout (`Browse Courts`, `My Wallet & Passes`, `Tournaments`, and `Settings`), offering seamless navigation across core features:

### A. Location-Based Venue Discovery & Amenity Filters
- **Area-Based Proximity**: Players can filter venues by Karachi neighborhoods (*Clifton, DHA Phase 6, Gulshan-e-Iqbal, PECHS, North Nazimabad*). The system queries published venues matching the selected radius.
- **Amenity Toggle Buttons**: Players can instantly filter courts by featured amenities (*Washrooms, Cafeteria, Floodlights, Parking, Air-conditioned Lating*).

### B. Secure Booking & Payment Verification Loop
1. **Slot Selection & 20% Advance Calculation**:
   - Players select a court, date, and time slot.
   - The platform calculates a **20% advance payment** (routed securely to the Super Admin account) and an **80% remaining owner payout**, charging **zero platform fees** to players.
2. **Payment Proof Upload**:
   - After transferring funds via **JazzCash**, **EasyPaisa**, or **Bank Account**, the player uploads their payment transfer screenshot/receipt directly on their booking card.
3. **QR Pass Unlocking**:
   - Bookings enter a `pending_verification` state. Once the venue owner inspects the payment proof and confirms receipt, the booking status transitions to `confirmed`, instantly unlocking the interactive **QR Code Pass** required for gate entry.

### C. Tournament Discovery & Team Registration
- Players can navigate to the **Tournaments** tab to browse active sports tournaments across Karachi.
- With one click, players can join a tournament by registering their custom team name, which is recorded in the persistent `tournament_participants` table.

---

## 3. Owner Dashboard Architecture & Workflows

The Owner Dashboard acts as an operational command center for venue management, revenue tracking, and tournament coordination:

### A. Real-Time Booking & Verification Queue
- **Live Verification**: New bookings appear instantly in the owner's verification queue.
- **Receipt Inspection**: Owners can click "View Payment Proof" to review the player's bank transfer screenshot.
- **Confirmation**: Clicking **"Verify Payment & Confirm"** updates the booking status, releases the payout ledger, and dispatches real-time confirmation alerts to the player.

### B. Venue & Multi-Court Settings
- **Multi-Court Management**: Owners can configure multiple courts per venue (*Court 1, Court 2, etc.*), assigning sport categories (Padel, Cricket, Badminton, Pickleball, Futsal) and hourly pricing.
- **Photo Gallery Uploads**: Owners can upload unlimited venue and court photographs to showcase their facilities to nearby players.

### C. Manual Tournament Brackets & Match Management
- **Tournament Creator**: Owners can initialize custom tournaments via a modal dialog specifying tournament name, sport, team count, entry fee, and prize pool.
- **Participant Tracking & Brackets**: Owners can view registered teams in real time and manage knockout bracket rounds by updating match winners directly through the interface.

---

## 4. Summary Table of Core Workflows

| Module | Player Workflow | Owner Workflow | Backend / Database Table |
| :--- | :--- | :--- | :--- |
| **Authentication** | Sign in via Email/Password or Google OAuth (Clean state) | Secure owner authentication & role verification | `users` |
| **Venue Discovery** | Filter by Karachi area (DHA, Clifton) & amenities | Publish venue, courts (Court 1, 2), & hourly rates | `venues`, `courts` |
| **Booking & Payment** | Pay 20% advance via JazzCash/Bank & upload screenshot | Review payment proof in verification queue & confirm | `bookings`, `walletTransactions` |
| **QR Passes** | Receive instant QR code pass upon owner verification | Scan player QR pass at venue entrance | `bookings` (status & qrCodeToken) |
| **Tournaments** | Browse Karachi tournaments & register team name | Create custom tournament & manage bracket winners | `tournaments`, `tournament_participants` |
