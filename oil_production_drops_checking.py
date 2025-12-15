#write a program that checks for Flag days where oil production drops below 60% of the well’s average production compared to the previous month
#without using pandas
#use appropriate units where need especially for the values in percentages
# up to 15 sample wells with monthly oil production data for demonstration
# Sample data creation for demonstration
wells_data = [
    {'well_id': 'Well_1', 'oil_production': [400, 350, 300]},
    {'well_id': 'Well_2', 'oil_production': [800, 750, 700]},
    {'well_id': 'Well_3', 'oil_production': [300, 250, 200]},
    {'well_id': 'Well_4', 'oil_production': [500, 450, 400]},
]
def check_oil_production_drops(wells):
    flagged_wells = []
    for well in wells:
        oil_production = well['oil_production']
        if len(oil_production) < 2:
            continue  # Not enough data to compare
        
        previous_month_production = oil_production[-2]
        current_month_production = oil_production[-1]
        
        if previous_month_production > 0:
            drop_percentage = ((previous_month_production - current_month_production) / previous_month_production) * 100
        else:
            drop_percentage = 0
        
        well['drop_percentage'] = drop_percentage
        
        if drop_percentage > 40:  # More than 40% drop means current production is less than 60% of previous
            well['flagged'] = True
            flagged_wells.append(well)
        else:
            well['flagged'] = False
            
    return flagged_wells
flagged_wells = check_oil_production_drops(wells_data)
print("Flagged Wells with Oil Production Drop > 40%:")
for well in flagged_wells:
    print(f"Well ID: {well['well_id']}, Drop Percentage: {well['drop_percentage']:.2f}%, Flagged: {well['flagged']}")# Output the results
    