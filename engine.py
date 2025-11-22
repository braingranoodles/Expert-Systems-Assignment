from dataclasses import dataclass
from typing import List, Set, Dict, Any

@dataclass
class Rule:
    antecedents: List[str]
    consequent: str
    priority: int = 0
    name: str = ""

class ForwardChainingEngine:
    def __init__(self, rules: List[Rule]):
        self.rules = rules
        self.facts: Set[str] = set()
        self.trace: List[Dict[str, Any]] = []

    def assert_facts(self, initial: List[str]) -> None:
        """Store initial facts into the working memory."""
        self.facts.update(initial)

    def can_fire(self, rule: Rule) -> bool:
        # Return True if all antecedents are true and consequent not yet known.
        for a in rule.antecedents:
            if a not in self.facts:
                return False
        if rule.consequent in self.facts:
            return False

        return True
        

    def run(self) -> None:

        # while there are rules that can fire:
        #     select one rule (students decide tie-breaking)
        #     add its consequent to facts
        #     record in trace
        while True:
            fireableRules=[]

            # main forward chaining loop
            for r in self.rules:
                if self.can_fire(r): # FIRE!
                    fireableRules.append(r)

            if len(fireableRules)==0: # stop if theres no rules to fire
                break

            selected=fireableRules[0] # pick the first rule if theres a tie breaker

            self.facts.add(selected.consequent)

            self.trace.append({ # record trace
                "rule": selected.name,
                "added_fact": selected.consequent,
                "antecedents": selected.antecedents
            })




    def conclusions(self) -> Dict[str, List[str]]:
        """TODO: Return separated results (recommendations, specs, other facts)."""
        recommendations=[]
        specs=[]
        others=[]

        for fact in self.facts: 
            if fact.startswith("recommend:"):
                recommendations.append(fact)
            elif fact.startswith("spec:"):
                specs.append(fact)
            else: # append others
                others.append(fact)


        return {
            "recommendations": recommendations,
            "specs": specs,
            "others": others
        }



