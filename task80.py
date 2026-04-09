# Initialize votes
votes = []

# Voting process
while True:
    vote = input("Enter your vote (or 'done' to finish): ")
    if vote.lower() == "done":
        break
    votes.append(vote)

# Find unique candidates
candidates = set(votes)

# Count votes for each candidate
vote_count = {candidate: votes.count(candidate) for candidate in candidates}

# Display results
print("\n--- Voting Results ---")
for candidate, count in vote_count.items():
    print(f"{candidate}: {count} vote(s)")

# Find the winner(s)
max_votes = max(vote_count.values())
winners = [c for c, v in vote_count.items() if v == max_votes]

print("\nWinner(s):", winners)