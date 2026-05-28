#!/usr/bin/env python3
"""
GmMars Video QA Gate - Programmable Scoring System

Evaluates video transcripts against three core dimensions:
1. Right Owner (0-3): Niche recognition within first 10 seconds
2. Felt Cost (0-3): Concrete, believable cost mechanism
3. One Step Closer (0-3): Single, well-timed CTA

Total Score: 0-9
- 7-9: Proof asset (publish)
- 5-6: Strong content (revise once)
- 0-4: Scrap or repurpose
"""

import re
import sys
from typing import Dict, List, Tuple, Optional


class VideoQAGate:
    def __init__(self):
        # Common service business niches
        self.niches = [
            'plumber', 'plumbing', 'hvac', 'heating', 'cooling', 'air conditioning',
            'electrician', 'electrical', 'auto shop', 'mechanic', 'garage',
            'contractor', 'construction', 'roofer', 'roofing', 'landscaper',
            'landscaping', 'pest control', 'exterminator', 'cleaning service',
            'handyman', 'painter', 'flooring', 'carpenter', 'locksmith',
            'tree service', 'pool service', 'appliance repair', 'window cleaner'
        ]
        
        # Cost indicators
        self.cost_keywords = [
            'losing', 'lost', 'cost', 'costs', 'waste', 'wasted', 'missed',
            'revenue', 'profit', 'margin', 'ticket', 'job', 'call', 'lead',
            '$', 'dollar', 'dollars', 'thousand', 'hundred', 'million',
            'percent', '%', 'per day', 'per week', 'per month', 'per year'
        ]
        
        # CTA indicators
        self.cta_keywords = [
            'comment', 'dm', 'message', 'click', 'link', 'bio', 'subscribe',
            'follow', 'call', 'book', 'schedule', 'visit', 'download',
            'sign up', 'register', 'join', 'get', 'start', 'try', 'learn more'
        ]

    def estimate_words_per_second(self, text: str) -> float:
        """Estimate words per second for timing calculations."""
        # Average speaking rate is ~150 words per minute = 2.5 words/second
        return 2.5

    def get_first_10_seconds_words(self, text: str) -> str:
        """Extract approximate first 10 seconds of spoken content."""
        words = text.split()
        word_count = int(10 * self.estimate_words_per_second())
        return ' '.join(words[:word_count])

    def score_right_owner(self, transcript: str) -> Tuple[int, str, List[str]]:
        """
        Score Right Owner dimension (0-3).
        
        0 = No niche reference
        1 = Niche label only
        2 = Label + scenario
        3 = Label + scenario + environment detail
        """
        first_10s = self.get_first_10_seconds_words(transcript).lower()
        found_niches = []
        
        # Check for niche mentions
        for niche in self.niches:
            if niche in first_10s:
                found_niches.append(niche)
        
        if not found_niches:
            return 0, "No niche reference found in first 10 seconds", []
        
        # Check for scenario (action/problem context)
        scenario_indicators = [
            'missing', 'missed', 'losing', 'lost', 'problem', 'issue',
            'struggle', 'hard', 'difficult', 'can\'t', 'unable', 'between jobs',
            'on the road', 'in the truck', 'at the site', 'busy', 'overwhelmed'
        ]
        
        has_scenario = any(indicator in first_10s for indicator in scenario_indicators)
        
        # Check for environment details
        environment_indicators = [
            'truck', 'van', 'site', 'job site', 'road', 'shop', 'office',
            'between calls', 'between jobs', 'while driving', 'on site',
            'in the field', 'at work', 'during rush', 'peak hours'
        ]
        
        has_environment = any(indicator in first_10s for indicator in environment_indicators)
        
        if has_environment and has_scenario:
            score = 3
            reason = f"Strong: Niche ({', '.join(found_niches)}) + scenario + environment detail"
        elif has_scenario:
            score = 2
            reason = f"Good: Niche ({', '.join(found_niches)}) + scenario"
        else:
            score = 1
            reason = f"Weak: Only niche label ({', '.join(found_niches)}) without scenario"
        
        return score, reason, found_niches

    def score_felt_cost(self, transcript: str) -> Tuple[int, str, Optional[str]]:
        """
        Score Felt Cost dimension (0-3).
        
        0 = Vague pain
        1 = Any number, but generic
        2 = Number tied to mechanism
        3 = Number + micro-story
        """
        text_lower = transcript.lower()
        
        # Find cost-related sentences
        cost_sentences = []
        sentences = re.split(r'[.!?]', transcript)
        
        for sentence in sentences:
            sentence_lower = sentence.lower()
            has_cost_keyword = any(keyword in sentence_lower for keyword in self.cost_keywords)
            has_number = bool(re.search(r'\d+', sentence))
            
            if has_cost_keyword and has_number:
                cost_sentences.append(sentence.strip())
        
        if not cost_sentences:
            # Check for vague cost mentions without numbers
            for sentence in sentences:
                if any(k in sentence.lower() for k in self.cost_keywords):
                    return 0, "Vague pain mentioned but no concrete numbers", None
            
            return 0, "No cost or pain statement found", None
        
        # Analyze the best cost statement
        best_statement = cost_sentences[0]
        
        # Check for mechanism (multiplication, causation, specific process)
        mechanism_indicators = [
            'x', 'times', 'multiplied by', 'per', 'each', 'every',
            'leads to', 'results in', 'means', 'equals', 'that\'s',
            'because', 'so', 'therefore', 'if', 'when'
        ]
        
        has_mechanism = any(ind in best_statement.lower() for ind in mechanism_indicators)
        
        # Check for micro-story elements
        story_indicators = [
            'yesterday', 'last week', 'recently', 'one time', 'a customer',
            'a client', 'we saw', 'i talked to', 'example', 'like when',
            'imagine', 'picture this', 'let me tell you'
        ]
        
        has_story = any(ind in best_statement.lower() for ind in story_indicators)
        
        if has_story and has_mechanism:
            score = 3
            reason = "Excellent: Number + mechanism + micro-story"
        elif has_mechanism:
            score = 2
            reason = "Good: Number clearly tied to mechanism"
        else:
            score = 1
            reason = "Weak: Generic number without clear mechanism or story"
        
        return score, reason, best_statement.strip()

    def score_one_step_closer(self, transcript: str) -> Tuple[int, str, List[str]]:
        """
        Score One Step Closer dimension (0-3).
        
        0 = No clear CTA
        1 = Multiple CTAs or off-pain
        2 = Single CTA, tied to pain, placed near pain peak
        3 = Single CTA that feels like natural next move
        """
        text_lower = transcript.lower()
        
        # Find all CTA mentions
        cta_matches = []
        sentences = re.split(r'[.!?]', transcript)
        
        for i, sentence in enumerate(sentences):
            sentence_lower = sentence.lower()
            for cta in self.cta_keywords:
                if cta in sentence_lower:
                    cta_matches.append((i, sentence.strip(), cta))
                    break
        
        if not cta_matches:
            return 0, "No clear call-to-action found", []
        
        # Count unique CTA types
        cta_types = set(match[2] for match in cta_matches)
        num_ctas = len(cta_types)
        
        if num_ctas > 1:
            return 1, f"Multiple CTAs detected ({', '.join(cta_types)}). Should be one.", [m[1] for m in cta_matches]
        
        # Check if CTA is tied to pain
        cta_sentence = cta_matches[0][1]
        pain_indicators = [
            'missed', 'lost', 'problem', 'issue', 'struggle', 'fix', 'solve',
            'stop', 'prevent', 'avoid', 'recover', 'get back', 'don\'t let'
        ]
        
        # Check surrounding context for pain references
        context_start = max(0, cta_matches[0][0] - 2)
        context_end = min(len(sentences), cta_matches[0][0] + 2)
        context = ' '.join(sentences[context_start:context_end]).lower()
        
        has_pain_context = any(ind in context for ind in pain_indicators)
        
        # Check positioning (ideally not at very end)
        total_sentences = len(sentences)
        cta_position = cta_matches[0][0]
        position_ratio = cta_position / total_sentences if total_sentences > 0 else 0
        
        if has_pain_context and 0.6 <= position_ratio <= 0.9:
            score = 3
            reason = "Excellent: Single CTA tied to pain at optimal moment"
        elif has_pain_context:
            score = 2
            reason = "Good: Single CTA tied to pain"
        else:
            score = 1
            reason = "Weak: Single CTA but not clearly tied to pain or poorly positioned"
        
        return score, reason, [m[1] for m in cta_matches]

    def generate_rewrite_suggestions(self, transcript: str, scores: Dict) -> Dict[str, str]:
        """Generate specific rewrite suggestions for low-scoring dimensions."""
        suggestions = {}
        
        if scores['right_owner']['score'] < 2:
            suggestions['opening'] = (
                "Rewrite opening to include: "
                "1) Specific niche name, "
                "2) A real scenario they face, "
                "3) Environment detail (e.g., 'in your truck between jobs'). "
                "Example: 'Plumbers—if you're missing calls while under a sink or driving between jobs...'"
            )
        
        if scores['felt_cost']['score'] < 2:
            suggestions['cost'] = (
                "Replace vague cost with: "
                "1) A specific number from your niche, "
                "2) Clear mechanism showing how the loss happens, "
                "3) Optional micro-story. "
                "Example: '3 missed calls yesterday at $350 per job = $1,050 gone. Most never call back.'"
            )
        
        if scores['one_step_closer']['score'] < 2:
            suggestions['cta'] = (
                "Strip down to ONE CTA that directly addresses the pain. "
                "Remove all extra asks. Position it right after the pain peaks. "
                "Example: Instead of 'Follow, like, and comment', use only 'Comment MISSED CALL and I'll send you our recovery script.'"
            )
        
        return suggestions

    def evaluate(self, transcript: str) -> Dict:
        """Run full evaluation on transcript."""
        # Calculate scores
        ro_score, ro_reason, ro_niches = self.score_right_owner(transcript)
        fc_score, fc_reason, fc_statement = self.score_felt_cost(transcript)
        osc_score, osc_reason, osc_ctas = self.score_one_step_closer(transcript)
        
        total = ro_score + fc_score + osc_score
        
        # Classification
        if total >= 7:
            classification = "PROOF ASSET → Publish"
        elif total >= 5:
            classification = "STRONG CONTENT → Revise once"
        else:
            classification = "SCRAP OR REPURPOSE"
        
        # Build results
        results = {
            'total_score': total,
            'classification': classification,
            'dimensions': {
                'right_owner': {
                    'score': ro_score,
                    'max_score': 3,
                    'reason': ro_reason,
                    'niches_found': ro_niches
                },
                'felt_cost': {
                    'score': fc_score,
                    'max_score': 3,
                    'reason': fc_reason,
                    'cost_statement': fc_statement
                },
                'one_step_closer': {
                    'score': osc_score,
                    'max_score': 3,
                    'reason': osc_reason,
                    'ctas_found': osc_ctas
                }
            }
        }
        
        # Add rewrite suggestions if needed
        if ro_score < 2 or fc_score < 2 or osc_score < 2:
            results['rewrite_suggestions'] = self.generate_rewrite_suggestions(transcript, results['dimensions'])
        
        return results

    def format_report(self, results: Dict) -> str:
        """Format results as readable report."""
        lines = [
            "=" * 60,
            "GmMars VIDEO QA GATE - EVALUATION REPORT",
            "=" * 60,
            "",
            f"TOTAL SCORE: {results['total_score']}/9",
            f"CLASSIFICATION: {results['classification']}",
            "",
            "-" * 60,
            "DIMENSION BREAKDOWN",
            "-" * 60,
            ""
        ]
        
        dims = results['dimensions']
        
        # Right Owner
        ro = dims['right_owner']
        lines.append(f"1. RIGHT OWNER: {ro['score']}/{ro['max_score']}")
        lines.append(f"   {ro['reason']}")
        if ro['niches_found']:
            lines.append(f"   Niches found: {', '.join(ro['niches_found'])}")
        lines.append("")
        
        # Felt Cost
        fc = dims['felt_cost']
        lines.append(f"2. FELT COST: {fc['score']}/{fc['max_score']}")
        lines.append(f"   {fc['reason']}")
        if fc['cost_statement']:
            lines.append(f"   Cost statement: \"{fc['cost_statement']}\"")
        lines.append("")
        
        # One Step Closer
        osc = dims['one_step_closer']
        lines.append(f"3. ONE STEP CLOSER: {osc['score']}/{osc['max_score']}")
        lines.append(f"   {osc['reason']}")
        if osc['ctas_found']:
            lines.append(f"   CTAs found:")
            for cta in osc['ctas_found']:
                lines.append(f"     - {cta}")
        lines.append("")
        
        # Rewrite suggestions
        if 'rewrite_suggestions' in results:
            lines.append("-" * 60)
            lines.append("REWRITE SUGGESTIONS")
            lines.append("-" * 60)
            for key, suggestion in results['rewrite_suggestions'].items():
                lines.append(f"\n{key.upper().replace('_', ' ')}:")
                lines.append(suggestion)
            lines.append("")
        
        lines.append("=" * 60)
        
        return '\n'.join(lines)


def main():
    """Main entry point for CLI usage."""
    if len(sys.argv) < 2:
        print("Usage: python video_qa_gate.py <transcript_file>")
        print("       Or pipe transcript: cat script.txt | python video_qa_gate.py")
        sys.exit(1)
    
    # Read transcript
    if sys.argv[1] == '-':
        transcript = sys.stdin.read()
    else:
        try:
            with open(sys.argv[1], 'r') as f:
                transcript = f.read()
        except FileNotFoundError:
            print(f"Error: File '{sys.argv[1]}' not found")
            sys.exit(1)
    
    # Evaluate
    gate = VideoQAGate()
    results = gate.evaluate(transcript)
    report = gate.format_report(results)
    
    print(report)


if __name__ == '__main__':
    main()
