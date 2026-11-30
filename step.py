f = "hnw_block.txt"
open(f, "w", encoding="utf-8").close()
c = '''/* ---------------------------- How It Works ---------------------------- */
type StepItem = { icon: React.ElementType; title: string; desc: string };

const PLAYER_STEPS: StepItem[] = [
  { icon: Search, title: 'Find your court.', desc: 'Search verified Padel, Futsal & Cricket courts across Karachi. Real-time availability, real prices.' },
  { icon: Users, title: 'Split the bill with a link.', desc: 'Send one payment link to your squad. See who is paid and who is still ghosting, before kickoff.' },
  { icon: QrCode, title: 'Show QR at the gate.', desc: 'One scannable QR at the gate skips the call-and-confirm drama. Walk in, play on.' },
];
const OWNER_STEPS: StepItem[] = [
  { icon: CalendarClock, title: 'Get WhatsApp pings for bookings.', desc: 'Every new booking lands as a clean WhatsApp message. No more missed calls at 2 AM.' },
  { icon: BellRing, title: 'Verify cash/online payments.', desc: 'Mark Easypaisa/JazzCash or cash as received. One screen, zero guesswork.' },
  { icon: Wallet, title: 'Track weekly payouts.', desc: 'See daily bookings and weekly payouts in a simple dashboard.' },
];

function HowItWorks() {
  return (
    <section id="how-it-works" className="relative mx-auto max-w-7xl px-6 py-20">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: true, margin: "-80px" }}
        transition={{ duration: 0.6 }}
        className="mb-12 text-center"
      >
        <h2 className="font-display text-4xl font-bold tracking-tight sm:text-5xl">
          How CourtSync works.
        </h2>'''
open(f, "a", encoding="utf-8").write(c + "\n")
print("OK chunk1", len(c), "bytes")