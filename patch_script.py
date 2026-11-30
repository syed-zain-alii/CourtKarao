p="app/(marketing)/page.tsx"
s=open(p,encoding="utf-8").read()
reps=[
("  CalendarClock,\n  Check,","  BellRing,\n  CalendarClock,\n  Check,"),
("  MessageCircle,\n  ShieldCheck,","  MessageCircle,\n  QrCode,\n  Search,\n  ShieldCheck,"),
("  Users,\n  Zap,","  Users,\n  Wallet,\n  Zap,"),
("import { Slider } from '@/components/ui/slider';","import { Slider } from '@/components/ui/slider';\nimport { Accordion, AccordionItem, AccordionTrigger, AccordionContent } from '@/components/ui/accordion';"),
("      <Hero />\n      <Bento />","      <Hero />\n      <HowItWorks />\n      <Bento />"),
("      <OwnerROI />\n      <Footer />","      <OwnerROI />\n      <FAQ />\n      <Footer />"),
]
for i,(o,nw) in enumerate(reps,1):
    c=s.count(o)
    assert c==1,(i,o,c)
    s=s.replace(o,nw,1)
open(p,"w",encoding="utf-8").write(s)
print("OK 6 micro")