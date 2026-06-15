import json

with open("../input/transaction.json") as f:
    transaction = json.load(f)

print("Transaction Loaded:")
print(transaction)

print("\nClassification Complete")

if transaction["supply_type"] == "Inter-State":
    print("Rule Matched: GST Type = IGST")

if transaction["product_category"] == "Cloud Services":
    print("Rule Matched: Apply Cloud Service Rules")