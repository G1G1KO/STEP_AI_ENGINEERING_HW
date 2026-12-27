# Student Score manager

# 1 Create an empty list named scores.
scores = []
 
# 2 Append 45, 88, 92, 60, and 75.
scores.append(45)
scores.append(88)
scores.append(92)
scores.append(60)
scores.append(75)

# 3 Remove 45 with remove().
scores.remove(45)

# 4 Print average, highest, and lowes.
print(f"Average: {sum(scores) / len(scores)}")
print(f"Max: {max(scores)}")
print(f"Min: {min(scores)}")

# 5 Sort scores in ascending order
scores.sort()

# 6 Create passed_scores for scores ≥ 60
passed_scores = [score for score in scores if score >= 60]