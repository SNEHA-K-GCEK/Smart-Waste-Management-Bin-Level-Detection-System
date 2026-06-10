def get_status(fill):
    """Reuses your standard project status rules to categorize fill percentage ranges."""
    if fill < 30:
        return "EMPTY"
    elif fill < 60:
        return "LOW"
    elif fill < 80:
        return "MEDIUM"
    elif fill < 95:
        return "HIGH"
    else:
        return "FULL"


print("--- Smart City Fleet Management Console ---")

# 1. Map dynamic key-value dataset structures as shown in your phase workbook guide
bins = {
    "Bin-A": 20,  # 20% Filled
    "Bin-B": 70,  # 70% Filled
    "Bin-C": 95  # 95% Filled
}

# 2. Loop through every individual key-value item inside our bins tracker dictionary
for bin_id, fill_percentage in bins.items():
    # Pass the percentage variable into our status categorizer engine
    status = get_status(fill_percentage)

    # Print out clean, aligned rows matching your required workbook schema outputs
    print(f"{bin_id} : {status}")

print("-------------------------------------------")