# GmMars Video QA Gate System

> **Purpose:** A compression filter for signal. Removes ambiguity, forces specificity, forces a decision.  
> **Rule:** Every video runs through all three gates **before** the publish button is touched. Not after. Not during editing.

---

## 🚪 The Three Gates

### Gate 1 — Right Shop Owner
**Pass Condition:** Viewer instantly self-identifies (not just named, but *recognized*) within the first 10 seconds.  
**Fail Action:** Rewrite opening with a real-world scenario, not just a label.

- [ ] Niche named in first 10 seconds?
- [ ] Scenario specific enough that they feel "called out"?
- [ ] Would the right person pause for 2 seconds?

> ❌ **Fail Example:** "Plumbers are losing money from missed calls."  
> ✅ **Pass Example:** "Plumbers—if you miss just 3 calls a day, that's about $1,000 gone daily. Most of those jobs never call back."

---

### Gate 2 — Feel the Cost
**Pass Condition:** Loss is specific, believable, and tied to a real mechanism (missed call → missed job → avg ticket).  
**Fail Action:** Replace vague pain with either:
- A real number from your niche, OR
- A micro-story (1 missed call → lost $X job)

- [ ] Is there a dollar amount, named scenario, or cited data point?
- [ ] Does the math feel real vs. "marketing math"?
- [ ] Is the cost tied to a concrete mechanism?

> ❌ **Fail Example:** "Missed calls hurt your business."  
> ✅ **Pass Example:** "4 to 6 calls a day at $350 average is $91,000 walking out the door."

---

### Gate 3 — One Step Closer
**Pass Condition:** Exactly ONE action, triggered at the moment pain peaks.  
**Fail Action:** Remove all extra CTAs and align timing with emotional spike.

- [ ] Single low-friction CTA?
- [ ] CTA tied directly to the pain in the video?
- [ ] CTA timed with emotional peak (not too early, not too late)?

> ❌ **Fail Example:** "Follow for more, comment below, check the link in bio, and DM me."  
> ✅ **Pass Example:** "Comment MISSED CALL and I'll send you the recovery script."

---

## 📋 Pre-Publish Checklist

```
[ ] Niche named AND felt in first 10 seconds
[ ] Cost is concrete — dollar, scenario, or data (believable, not generic)
[ ] Single CTA — tied directly to the pain, timed at emotional peak
[ ] Invisible Check: Would this make the right person pause for 2 seconds?
```

**All four checked** → POST  
**Any one unchecked** → FIX FIRST, THEN POST

---

## 🔍 Pattern Diagnosis

| Pattern | Indicator | Fix |
|---------|-----------|-----|
| Hook Failure | CTR <4% + First 30-sec retention <70% | Rewrite opening with stronger niche recognition |
| Content Drop-off | CTR ok, retention drops after 1 min | Add concrete cost earlier, tighten story |
| Offer Failure | Retention ok, clicks/leads near zero | CTA not tied to pain, or multiple CTAs causing friction |
| Distribution Stall | All metrics ok, views never scaled | Algorithm signal weak—boost engagement loop |

---

## 🛠 Hidden Risks & Anti-Gaming Rules

### Risk 1: "Niche Named" ≠ "Niche Felt"
Saying "plumbers" isn't enough if the scenario isn't specific.  
**Anti-Game Rule:** Must include a real-world situation they recognize immediately.

### Risk 2: "Concrete Cost" Can Still Feel Fake
If numbers feel generic, trust drops.  
**Anti-Game Rule:** Use real client data or micro-stories, not round marketing numbers.

### Risk 3: "Single CTA" Timing Mismatch
Too early = ignored. Too late = drop-off.  
**Anti-Game Rule:** Place CTA immediately after the pain peak, not at the very end.

### Risk 4: Optimizing for the Checklist, Not Behavior
Passing the gate ≠ converting.  
**Anti-Game Rule:** Always ask: "Would this make the right person pause for 2 seconds?"

---

## 🎯 What You Actually Built

This isn't a checklist. It's a **compression filter for signal**:

1. **Removes ambiguity** → No vague niches, no fuzzy costs
2. **Forces specificity** → Real numbers, real scenarios, real actions
3. **Forces a decision** → One CTA, one path, no friction

**Result:** A proof asset that generates demos, not just content that gets views.

---

## 📊 Integration Notes

### For MarsRAG Pipeline
- Add gate validation as pre-publish step
- Score each gate 0-10, require minimum 8/10 on all three
- Log failed gates with specific fix actions

### For Automation Bot
```python
def validate_video(video_metadata):
    gates = {
        'right_owner': check_niche_recognition(video_metadata['opening_10s']),
        'feel_cost': check_concrete_cost(video_metadata['cost_statement']),
        'one_step_closer': check_single_cta(video_metadata['cta'])
    }
    
    invisible_check = check_pause_factor(video_metadata['full_script'])
    
    if all(gates.values()) and invisible_check:
        return "APPROVED_FOR_POST"
    else:
        return generate_fix_recommendations(gates, invisible_check)
```

---

## 📈 Programmable Scoring System (0–9 Scale)

Turn the gate into a score for automated pre-publish critique.

### Dimension 1: Right Owner (0–3)
| Score | Criteria |
|-------|----------|
| 0 | No niche reference |
| 1 | Niche label only ("plumbers") |
| 2 | Label + scenario ("plumber missing calls between jobs") |
| 3 | Label + scenario + environment detail ("in the truck, between jobs") |

### Dimension 2: Felt Cost (0–3)
| Score | Criteria |
|-------|----------|
| 0 | Vague pain |
| 1 | Any number, but generic |
| 2 | Number clearly tied to a mechanism (calls × avg ticket) |
| 3 | Number plus micro-story ("yesterday, three calls went to voicemail…") |

### Dimension 3: One Step Closer (0–3)
| Score | Criteria |
|-------|----------|
| 0 | No clear CTA |
| 1 | Multiple CTAs or off-pain |
| 2 | Single CTA, tied to pain, placed near the pain peak |
| 3 | Single CTA that feels like the natural next move (no friction, no confusion) |

### Scoring Rules
- **Total Score:** 0–9
- **7–9 = Proof Asset** → Publish immediately
- **5–6 = Strong Content** → Revise once, then publish
- **0–4 = Scrap or Repurpose** → Major rewrite needed

---

## 📉 Drop-Off Analysis Guide

Use watch-time graphs (TikTok, YT Shorts, IG) to mark:
1. The timestamp where retention sharply bends down
2. The timestamp where your CTA fires

### Drop-Off Patterns
| Drop Location | Diagnosis | Fix |
|---------------|-----------|-----|
| **Before CTA** | Hook or cost story not gripping enough | Strengthen opening, make cost more visceral |
| **At CTA** | Ask feels off, too abrupt, or misaligned | Move CTA earlier, align with emotional peak |
| **After CTA** | Natural exit (acceptable) | Ensure CTA is clear and low-friction |

**Key Insight:** Many viewers are gone before the final seconds, so a CTA only at the very end is structurally disadvantaged.

---

## 💰 Real Cost vs Marketing Math

### ✅ Real Cost Examples
- Pull from actual ticket sizes, call logs, or CRM data
- Tie numbers to a clear mechanism: "3 missed calls × $350 per job"
- Sound like something a shop owner could have said themselves
- Create a mental image with a specific scene

### ❌ Marketing Math Patterns
- Perfectly rounded or exaggerated numbers with no implied source
- Stacked assumptions that feel engineered ("You're losing 7 figures right now")
- No mental image—just abstract "revenue" talk without a scene
- Can't answer "where did that number come from?" when rewatching cold

**Rule of Thumb:** If you rewatch cold and can't immediately answer "where did that number come from?" it's probably marketing math.

---

## 🧪 Test Questions for Continuous Improvement

1. Where in your current videos do people drop off before the CTA, even when all 3 gates pass?
2. Which of your cost examples feel real vs "marketing math" when you rewatch them cold?
3. Are you optimizing for passing the checklist, or for making one specific business owner feel called out?
4. What's the conversion rate difference between videos that barely pass vs. strongly pass the invisible "2-second pause" test?

**The Heuristic Test:** After all three boxes are checked, ask:
> "Could a random HVAC guy in Benton Harbor say 'that's literally my Tuesday' after watching this?"

- **If yes:** You're optimizing for a person
- **If no:** You're optimizing for passing the checklist

---

## 🤖 Automation Bot Logic

For each draft script or transcript:

1. **Extract:**
   - First 10 seconds → rate "Right Owner"
   - First explicit cost statement → rate "Felt Cost"
   - All CTAs → count, align to pain, rate "One Step Closer"

2. **Output:**
   - Score per dimension (0–3 each)
   - Total score (0–9)
   - Classification (Proof Asset / Strong Content / Scrap)
   - Rewritten opening line suggestion if Right Owner < 2
   - Concrete cost rewrite if Felt Cost < 2
   - Single-CTA rewrite if One Step Closer < 2

This becomes a pre-publish critic that never replaces your judgment but forces every video to argue for itself with numbers and specificity.

---

**Remember:** Content does not feed the loop. Proof does. The gate is the line between an asset that generates demos and an asset that just exists.

**You're building a system, not just content.**
