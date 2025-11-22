from kb_loader import load_rules
from engine import ForwardChainingEngine

KB_PATH = "kb/laptop_rules.json"

def collect_initial_facts():
    facts = []
    # TODO: Ask more questions to collect facts for reasoning
    if input("Is portability important? (y/n): ").lower().startswith("y"):
        facts.append("portable")
    if input("Do you need long battery life? (y/n): ").lower().startswith("y"):
        facts.append("long_battery")
    if input("Is your budget high? (y/n): ").lower().startswith("y"):
        facts.append("budget_high")
    else:
        facts.append("budget_low")
    if input("Do you value convenient features? (y/n): ").lower().startswith("y"):
        facts.append("convenient_features")
    if input("Do you value touchscreen? (y/n): ").lower().startswith("y"):
        facts.append("touchscreen")
    if input("Do you value gaming? (y/n): ").lower().startswith("y"):
        facts.append("good_for_gaming")
    if input("Do you typically use higher intensity programs(Microsoft Word, Powerpoint, etc)? (y/n): ").lower().startswith("y"):
        facts.append("high_intensity")
    else: 
        facts.append("low_intensity")
    if input("Do you value a lightweight system? (y/n): ").lower().startswith("y"):
        facts.append("light")    
    if input("Do you value drawing? (y/n): ").lower().startswith("y"):
        facts.append("drawing_capabilities")
    return facts

def main():
    # TODO: Load rules, create engine, assert facts, and run inference

    rules=load_rules(KB_PATH) 

    initial_facts=collect_initial_facts()

    engine=ForwardChainingEngine(rules)

    engine.assert_facts(initial_facts)
    
    engine.run()
    
    results=engine.conclusions()

    print("Recommenations")
    for r in results["recommendations"]:
        print(" -", r)

if __name__ == "__main__":
    main()
