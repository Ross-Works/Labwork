# Store list as ["book", "book", "pen", "pen", "pen", "pencil", "marker", "notebook"]
# Save unique items sold in stationary shop in a set as unq_items_set and display the result

items = ["book", "book", "pen", "pen", "pen", "pencil", "marker", "notebook"]
unq_items_set = set(items)
print(unq_items_set)

# Find and display total number of unique items sold in stationary shop
total_no = len(unq_items_set)
print(total_no)

# Add sticky_notes to unq_items_set set and display updated set
unq_items_set.add("sticky_notes")
print(unq_items_set)

# Remove pen from unq_items_set set and display updated set
unq_items_set.remove("pen")
print(unq_items_set)

# Check if stapler is present in unq_items_set set and display result
check = "stapler" in unq_items_set
print(check)

# Remove eraser from unq_items_set and display result. Shouldn't give error if not present
unq_items_set.discard("eraser")
print(unq_items_set)

# Assign new_items as ["highlighter", "chart_paper"]. Add all items from new_items to unq_items_set and display updated set
new_items = ["highlighter", "chart_paper"]
unq_items_set.update(new_items)
print(unq_items_set)