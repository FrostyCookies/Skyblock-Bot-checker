def calculate_bot_score(profile_data):
    """
    Assign a score (0-100) based on how likely a Skyblock profile is a bot.
    """
    reasons = []
    score = 0
    members = profile_data.get("members", {})

    # Get player (first member is usually the owner)
    player = list(members.values())[0]

    # Example metrics (heuristics):
    playtime = player.get("stats", {}).get("playtime", 0)
    purse = player.get("coin_purse", 0)
    skills = player.get("experience_skill_mining", 0) + player.get("experience_skill_farming", 0)

    # 1. Very low playtime but weirdly high coins
    if playtime < 3600 and purse > 1_000_000:
        score += 30
        reasons.append("Low playtime but very high coins (suspicious farming bot).")

    # 2. No skills but a lot of activity
    if skills < 1000 and purse > 500_000:
        score += 20
        reasons.append("Low skill exp but significant coin purse.")

    # 3. Empty collections (bots don’t grind normally)
    collections = player.get("unlocked_coll_tiers", [])
    if len(collections) < 3:
        score += 25
        reasons.append("Very few collections unlocked.")

    # 4. Pets check (legit players almost always have pets)
    pets = player.get("pets", [])
    if not pets:
        score += 15
        reasons.append("No pets found (unusual for real accounts).")

    # Cap score
    score = min(score, 100)

    return score, reasons
