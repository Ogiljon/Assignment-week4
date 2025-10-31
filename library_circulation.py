def calculate_borrowing_volume(material_type, items_borrowed, membership_tier):
    if material_type == 'book':
        if membership_tier == 'basic':
            rate = 3
        elif membership_tier == 'standard':
            rate =5
        else:
            rate = 8
    elif material_type == 'media':
        if membership_tier == 'basic':
            rate = 2
        elif membership_tier == 'standard':
            rate = 4
        else:
            rate = 6
    else:
        if membership_tier == "basic":
            rate = 1
        elif membership_tier == "standard":
            rate = 2
        else:
            rate = 3
    
    total = items_borrowed * rate
    return total

def calculate_usage_frequency(library_years, baseline_checkouts, actual_checkouts):
    expected_checkouts = 1000 + (library_years * 100)
    checkout_capacity = expected_checkouts - baseline_checkouts
    frequency_percent = (actual_checkouts - baseline_checkouts) / checkout_capacity * 100
    return frequency_percent

def determine_patron_category(frequency_percent):
    if frequency_percent < 50:
        return 'Occasional user'
    elif frequency_percent < 60:
        return 'Regular User'
    elif frequency_percent < 70:
        return 'Frequent User'
    elif frequency_percent < 85:
        return 'Power User'
    else:
        return 'Super User'

def calculate_late_fees(volume, items, category_reduction):
    base = (volume * 0.05) + (items * 2)
    if category_reduction == 'Occasional':
        rate = 0.5
    elif category_reduction == 'Regular':
        rate = 1.0
    elif category_reduction  == 'Frequent':
        rate = 1.2
    elif category_reduction == 'Power':
        rate = 1.5
    else:
        rate = 1.8
    fee = base * rate 
    return round(fee, 1)

def needs_renewal_reminder(borrowing_weeks, total_items, avg_frequency):
    if borrowing_weeks >= 6 and avg_frequency < 50:
        return True
    elif total_items < 100 and avg_frequency < 60:
        return True
    elif borrowing_weeks >= 4 and avg_frequency < 40:
        return True
    else: 
        return False

def generate_circulation_report(patron_name, material_type, items, membership_tier, library_years, baseline_checkouts, actual_checkouts, borrowing_weeks):
    volume = calculate_borrowing_volume(material_type, items, membership_tier)
    freq = calculate_usage_frequency(library_years, baseline_checkouts, actual_checkouts)
    category = determine_patron_category(freq)
    fee = calculate_late_fees(volume, items, category)
    reminder = needs_renewal_reminder(borrowing_weeks, items, freq)
    
    print("========================================")
    print(f"Circulation Report for: {patron_name}")
    print("----------------------------------------")
    print(f"Material Type: {material_type}")
    print(f"Items Borrowed: {items}")
    print(f"Membership Tier: {membership_tier}")
    print(f"Borrowing Volume: {volume}")
    print("Usage Analysis:")
    print(f"  Experience: {library_years} years, Baseline: {baseline_checkouts}, Actual Checkouts: {actual_checkouts}")
    print(f"  Frequency: {freq:.1f}%")
    print(f"  Patron Category: {category}")
    print(f"Late Fees: ${fee:.1f}")
    print(f"Borrowing Weeks: {borrowing_weeks}")
    print(f"Renewal Reminder Needed: {'Yes' if reminder else 'No'}")
    print()

print("LIBRARY CIRCULATION SYSTEM")
generate_circulation_report("Ashton", "books", 45, "premium", 3, 800, 1150, 3)
generate_circulation_report("Bailey", "media", 60, "standard", 5, 900, 1300, 5)
generate_circulation_report("Casey", "journals", 30, "basic", 8, 850, 950, 7)

