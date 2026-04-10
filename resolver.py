class ConflictResolver:
    def __init__(self, total_budget):
        self.total_budget = total_budget

    def resolve(self, users):
        results = []
        total_requested = sum([u["requested_budget"] for u in users])

        # If zero requested, avoid division by zero
        if total_requested <= 0:
            return {"message": "Total requested budget must be greater than zero."}

        # Calculate a basic score based on given metrics and initialize allocation
        for u in users:
            # ROI is heavily weighted, alongside urgency and preference
            u["score"] = (u["roi"] * 2.0) + (u["urgency"] * 1.5) + (u["preference_weight"] * 2.0)
            u["allocated"] = 0.0

        # Iterative Water-filling Algorithm for Fair Budget Allocation
        remaining_budget = self.total_budget
        active_users = [u for u in users if u["requested_budget"] > 0]
        
        while remaining_budget > 0.01 and active_users:
            total_score = sum([u["score"] for u in active_users])
            if total_score == 0:
                break
                
            allocated_this_round = 0.0
            new_active_users = []
            
            for u in active_users:
                # Proportional share of the *remaining* budget
                proportion = u["score"] / total_score
                fair_share = remaining_budget * proportion
                
                # Department only gets up to what they still need
                unmet_request = u["requested_budget"] - u["allocated"]
                allocation = min(unmet_request, fair_share)
                
                u["allocated"] += allocation
                allocated_this_round += allocation
                
                # If they still haven't met their full request, they stay active for the next round
                if u["allocated"] < u["requested_budget"] - 0.01:
                    new_active_users.append(u)
                    
            remaining_budget -= allocated_this_round
            active_users = new_active_users

            # Break if no allocations were made to avoid infinite loop
            if allocated_this_round <= 0:
                break

        # Format results and calculate satisfaction
        for u in users:
            satisfaction = (u["allocated"] / u["requested_budget"]) * 100 if u["requested_budget"] > 0 else 100.0
            results.append({
                "department": u["department"],
                "requested_budget": float(u["requested_budget"]),
                "allocated": round(u["allocated"], 2),
                "score": round(u["score"], 2),
                "satisfaction": round(satisfaction, 2)
            })

        # Calculate an advanced fairness score based on variance of satisfaction
        if results:
            satisfactions = [r["satisfaction"] for r in results]
            avg_sat = sum(satisfactions) / len(satisfactions)
            variance = sum(((x - avg_sat) ** 2) for x in satisfactions) / len(satisfactions)
            std_dev = variance ** 0.5
            # Max fairness is 100. Higher standard deviation means less fairness.
            fairness_score = max(0.0, 100.0 - (std_dev * 1.5))
        else:
            fairness_score = 100.0

        return {
            "results": results,
            "fairness_score": round(fairness_score, 2)
        }
